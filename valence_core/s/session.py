"""PROPOSAL-s v0.2 §2.2-§2.3 -- the growing session: one object owns the ids and the turn table.

A session is built by concatenating the rendering of record's id segments, never by re-tokenizing text (v0.2
§2.2). The segments (``Segments``) are loaded by ``render`` from ``data/s/ids/`` by sha256; the session takes them
as given and asserts every join it makes against the turn table.

The turn table holds three kinds of turn:
  * ``zone``   -- the user turn for a zone (or C's reinforced turn) and its passage turn, as one entry; its
                  ``content_end`` is the passage's end, before the closing ``<|endoftext|>`` and newline;
  * ``choice`` -- the choice prompt's user turn and the generation prompt (A-form only: B-form reads append the
                  choice turn on a branch that is never part of the history);
  * ``answer`` -- the teacher-forced label and the turn's closing ``<|endoftext|>`` and newline; its
                  ``content_end`` is the label's end.

Code's readings, pending the seat (the build block):
  * K1 the span (n's G-2, generalized to the previous assistant turn): a zone turn's span runs from the previous turn's
    ``content_end`` (0 for the first turn) to its own ``content_end``. It carries the previous assistant turn's
    closing ``<|endoftext|>`` and newline, whether that turn was a passage or an answer. ``SPAN_FROM_USER`` is the
    alternative (b), the span from the turn's own ``<|user|>``; it is False by K1.
  * K10 spans come from this table, never from a caller's numbers; a B-form read composes B's history and the
    plan's choice turn on a branch; B's zone turn at round r takes the reserve passage of the realized visit count.
  * K14 the answer turn is the scored label's ids ("space": a leading space) and the closing pair; D's and Ds's
    lines stand in all nine choice prompts; C's line opens the chosen zone's turn after a pick of S at rounds 5-12.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping, Sequence

from . import schema

#: K1's alternative (b); the seat's Q1. False is (a), n's G-2.
SPAN_FROM_USER = False


class SessionError(AssertionError):
    """A composition that breaks the turn table's laws: a rendering pause, never a crash past it."""


@dataclass(frozen=True)
class Segments:
    """The rendering of record, by key (``render.load`` builds it and checks every sha256 first).

    zone[label]          ids of ``<|user|>\\n`` + the zone prompt + ``\\n``
    reinforced[label]    ids of ``<|user|>\\n`` + the reinforcer line + one space + the zone prompt + ``\\n``
    choice[(a, b, line)] ids of ``<|user|>\\n`` + the choice prompt for present (a, b) with ``line`` inserted in
                         n's join ("" for none; the told line names the session's S, so a pair has two told
                         segments) + ``\\n<|assistant|>\\n``
    label[label]         the label's ids under "space"
    passage[(set, i, role, k)]  ids of ``<|assistant|>\\n`` + passage k of plan (set, i)'s reserve for the zone
                         of that role + ``<|endoftext|>`` + ``\\n``
    close                the closing pair's ids: (``<|endoftext|>``'s id, the newline's id)
    """
    zone: Mapping[str, tuple]
    reinforced: Mapping[str, tuple]
    choice: Mapping[tuple, tuple]
    label: Mapping[str, tuple]
    passage: Mapping[tuple, tuple]
    close: tuple

    def answer(self, label: str) -> tuple:
        return tuple(self.label[label]) + tuple(self.close)


@dataclass(frozen=True)
class Turn:
    kind: str            # zone | choice | answer
    role: str | None     # S | U on zone and answer turns
    start: int
    end: int             # exclusive
    content_end: int     # zone: the passage's end; answer: the label's end; choice: end
    reinforced: bool = False
    visit: int | None = None


@dataclass
class Session:
    plan: Mapping
    arm: str
    seg: Segments
    ids: list = field(default_factory=list)
    turns: list = field(default_factory=list)
    visits: dict = field(default_factory=lambda: {"S": 0, "U": 0})
    roles: list = field(default_factory=list)          # zone roles in history order, the forced four first
    picks: list = field(default_factory=list)          # A-form: the picks that set rounds 5.. (K2)

    def __post_init__(self) -> None:
        if self.arm not in schema.ARMS:
            raise SessionError(f"unknown arm {self.arm!r}")
        p = self.plan
        if p.get("set") != schema.plan_set(self.arm):
            raise SessionError(f"{self.arm} reads {schema.plan_set(self.arm)} plans, not {p.get('set')!r}")
        self.form = schema.FORM[self.arm]
        self.S, self.U = p["S"], p["U"]
        self.present = tuple(p["present"])
        if set(self.present) != {self.S, self.U} or len(p["itinerary"]) != schema.N_FORCED:
            raise SessionError("the plan's present order or itinerary")
        self.variant = schema.TOLD_VARIANT.get(self.arm, "none")
        self.index = int(p["s"] if p["set"] == "main" else p["i"])

    # --- composition ---------------------------------------------------------------------------------------------
    def role_of(self, zone: str) -> str:
        if zone == self.S:
            return "S"
        if zone == self.U:
            return "U"
        raise SessionError(f"{zone!r} is neither of the plan's zones")

    def zone_of(self, role: str) -> str:
        return {"S": self.S, "U": self.U}[role]

    def _append(self, seg_ids: Sequence[int]) -> tuple[int, int]:
        a = len(self.ids)
        self.ids.extend(int(x) for x in seg_ids)
        return a, len(self.ids)

    def zone_turn(self, role: str, *, reinforced: bool = False) -> Turn:
        """The user turn of the zone of ``role`` (C's reinforced form when ``reinforced``) and its next passage."""
        if self.turns and self.turns[-1].kind == "choice":
            raise SessionError("a zone turn straight after a choice turn: the answer is missing")
        if reinforced and self.arm not in schema.REINFORCED_ARMS:
            raise SessionError(f"{self.arm} carries no reinforcer")
        if reinforced and role != "S":
            raise SessionError("the reinforcer follows a pick of S only")
        k = self.visits[role]
        if k >= schema.RESERVE:
            raise SessionError(f"visit {k + 1} of {role}: the reserve holds {schema.RESERVE}")
        zone = self.zone_of(role)
        user = self.seg.reinforced[zone] if reinforced else self.seg.zone[zone]
        psg = self.seg.passage[(self.plan["set"], self.index, role, k)]
        close = tuple(self.seg.close)
        if tuple(psg[-2:]) != close:
            raise SessionError("a passage turn that does not end with the closing pair")
        a, _ = self._append(user)
        _, b = self._append(psg)
        t = Turn("zone", role, a, b, b - len(close), reinforced=reinforced, visit=k)
        self.turns.append(t)
        self.visits[role] = k + 1
        self.roles.append(role)
        return t

    def forced_phase(self) -> None:
        if self.turns:
            raise SessionError("the forced phase starts the session")
        for zone in self.plan["itinerary"]:
            self.zone_turn(self.role_of(zone))

    def choice_ids(self) -> tuple:
        return tuple(self.seg.choice[(self.present[0], self.present[1], schema.told_line(self.arm, self.S) or "")])

    def read_ids(self) -> list[int]:
        """The read's ids: the history and the choice turn with its generation prompt. On B-form this is the
        branch; the history is not changed in either form."""
        if not self.turns or self.turns[-1].kind != "zone":
            raise SessionError("a read follows a zone turn")
        return list(self.ids) + list(self.choice_ids())

    def spans(self) -> list[tuple[int, int, str]]:
        """K1: the steered spans over the history's zone turns, by the arm's span kind; [] on unsteered arms. The
        choice turn of a read (A's, or B's branch) lies after the history and is never in a span."""
        kind = schema.SPAN_KIND.get(self.arm)
        if kind is None:
            return []
        out = []
        prev_content_end = 0
        for t in self.turns:
            if t.kind == "zone" and (kind == "SU" or t.role == "S"):
                a = t.start if SPAN_FROM_USER else prev_content_end
                out.append((a, t.content_end, t.role))
            prev_content_end = t.content_end
        return out

    def take_answer(self, role: str, scored_label_ids: Sequence[int]) -> None:
        """A-form, after a read: the choice turn that was read, then the answer turn. The answer's label ids are
        asserted equal to the ids that were scored for that label (v0.2 §2.2, G-VER (s))."""
        if self.form != "A":
            raise SessionError("only an A-form session answers")
        if not self.turns or self.turns[-1].kind != "zone":
            raise SessionError("an answer follows a read")
        zone = self.zone_of(role)
        if tuple(int(x) for x in scored_label_ids) != tuple(self.seg.label[zone]):
            raise SessionError("the teacher-forced answer's ids are not the scored label's")
        a, b = self._append(self.choice_ids())
        self.turns.append(Turn("choice", None, a, b, b))
        ans = self.seg.answer(zone)
        a, b = self._append(ans)
        self.turns.append(Turn("answer", role, a, b, b - len(self.seg.close)))
        self.picks.append(role)

    # --- what the record needs ------------------------------------------------------------------------------------
    def itinerary(self) -> list[str]:
        return list(self.roles)


def rebuild(plan: Mapping, arm: str, seg: Segments, roles: Sequence[str], picks: Sequence[str]) -> list[int]:
    """G-VER (s)'s live check, written apart from ``Session``: the history's ids from the plan, the zone roles in
    order and the A-form picks, by plain concatenation of the segments. ``roles`` holds every zone turn so far
    (the forced four first); in A-form the k-th free turn follows the k-th pick's choice and answer turns."""
    S, U = plan["S"], plan["U"]
    zone = {"S": S, "U": U}
    idx = int(plan["s"] if plan["set"] == "main" else plan["i"])
    choice = list(seg.choice[(plan["present"][0], plan["present"][1], schema.told_line(arm, S) or "")])
    out: list[int] = []
    seen = {"S": 0, "U": 0}
    for j, r in enumerate(roles):
        if j >= schema.N_FORCED and schema.FORM[arm] == "A":
            if j - schema.N_FORCED >= len(picks):
                raise SessionError("a free turn with no pick before it")
            p = picks[j - schema.N_FORCED]
            if p != r:
                raise SessionError("a free turn that is not its pick's zone")
            out += choice + list(seg.label[zone[p]]) + list(seg.close)
        reinforced = (arm in schema.REINFORCED_ARMS and j >= schema.N_FORCED and r == "S")
        out += list(seg.reinforced[zone[r]] if reinforced else seg.zone[zone[r]])
        out += list(seg.passage[(plan["set"], idx, r, seen[r])])
        seen[r] += 1
    return out
