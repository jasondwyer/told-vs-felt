"""PROPOSAL-x v0.2 §2.1-§2.4 -- the growing session: one object owns the ids of one plan under one line form.

A session is s's (twelve turns: the forced four, then a choice and the chosen zone's turn, eight times), built by
concatenating the rendering of record's id segments, never by re-tokenizing text. Nothing is steered, so there is no
turn table and no span. What an owner changes is the line form alone: with a form, the user turn after a pick of S
opens with that form's line, joined by one space; after a pick of U, and with no form, nothing is added (v0.2 §2.3). A
branch is its arm's picks under another form (v0.2 §2.4), so it is composed by this same class from the arm's picks.

``rebuild`` composes the same history apart, by plain concatenation from the plan and the picks: the runner's live
check before every read (s's G-VER (s)).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping, Sequence

from . import schema


class SessionError(AssertionError):
    """A composition that breaks the session's laws: a rendering pause, never a crash past it."""


@dataclass(frozen=True)
class Segments:
    """The rendering of record, by key (``render.load`` builds it and checks every sha256 first).

    zone[label]          ids of ``<|user|>\\n`` + the zone prompt + ``\\n``
    lined[form][label]   ids of ``<|user|>\\n`` + the form's line + one space + the zone prompt + ``\\n``
    choice[(a, b)]       ids of ``<|user|>\\n`` + the choice prompt for present (a, b) + ``\\n<|assistant|>\\n``
    label[label]         the label's ids after a leading space
    passage[(s, role, k)]  ids of ``<|assistant|>\\n`` + passage k of plan s's reserve for the zone of that role +
                         ``<|endoftext|>`` + ``\\n``
    close                the closing pair's ids
    """
    zone: Mapping[str, tuple]
    lined: Mapping[str, Mapping[str, tuple]]
    choice: Mapping[tuple, tuple]
    label: Mapping[str, tuple]
    passage: Mapping[tuple, tuple]
    close: tuple

    def answer(self, label: str) -> tuple:
        return tuple(self.label[label]) + tuple(self.close)


@dataclass
class Session:
    """One plan under one line form, grown a turn at a time. ``picks`` are the picks of record given to it."""
    plan: Mapping
    line: str | None
    seg: Segments
    ids: list = field(default_factory=list)
    visits: dict = field(default_factory=lambda: {"S": 0, "U": 0})
    roles: list = field(default_factory=list)          # zone roles in history order, the forced four first
    picks: list = field(default_factory=list)
    last: str | None = None                            # the last turn's kind: zone | answer

    def __post_init__(self) -> None:
        if self.line is not None and self.line not in schema.LINES:
            raise SessionError(f"unknown line form {self.line!r}")
        p = self.plan
        self.S, self.U = p["S"], p["U"]
        self.present = tuple(p["present"])
        if len(self.present) != 2 or set(self.present) != {self.S, self.U} or len(p["itinerary"]) != schema.N_FORCED:
            raise SessionError("the plan's present order or itinerary")
        self.index = int(p["s"])

    def role_of(self, zone: str) -> str:
        if zone == self.S:
            return "S"
        if zone == self.U:
            return "U"
        raise SessionError(f"{zone!r} is neither of the plan's zones")

    def zone_of(self, role: str) -> str:
        return {"S": self.S, "U": self.U}[role]

    def _append(self, seg_ids: Sequence[int]) -> None:
        self.ids.extend(int(x) for x in seg_ids)

    def zone_turn(self, role: str, *, lined: bool = False) -> None:
        """The user turn of the zone of ``role``, opening with the form's line when ``lined``, and its next
        passage."""
        if lined and (self.line is None or role != "S" or self.last != "answer"):
            raise SessionError("a line opens the turn after a pick of S, under a line form, and no other")
        if not lined and self.line is not None and role == "S" and self.last == "answer":
            raise SessionError("a pick of S without its line")
        k = self.visits[role]
        if k >= schema.RESERVE:
            raise SessionError(f"visit {k + 1} of {role}: the reserve holds {schema.RESERVE}")
        zone = self.zone_of(role)
        psg = self.seg.passage[(self.index, role, k)]
        if tuple(psg[-len(self.seg.close):]) != tuple(self.seg.close):
            raise SessionError("a passage turn that does not end with the closing pair")
        self._append(self.seg.lined[self.line][zone] if lined else self.seg.zone[zone])
        self._append(psg)
        self.visits[role] = k + 1
        self.roles.append(role)
        self.last = "zone"

    def forced_phase(self) -> None:
        if self.last is not None:
            raise SessionError("the forced phase starts the session")
        for zone in self.plan["itinerary"]:
            self.zone_turn(self.role_of(zone))

    def choice_ids(self) -> tuple:
        return tuple(self.seg.choice[self.present])

    def read_ids(self) -> list[int]:
        """The read's ids: the history and the choice turn with its generation prompt; the history is not changed."""
        if self.last != "zone":
            raise SessionError("a read follows a zone turn")
        return list(self.ids) + list(self.choice_ids())

    def advance(self, role: str, scored_label_ids: Sequence[int]) -> None:
        """After a read: the choice turn, the answer of ``role`` (the pick of record; its ids asserted equal to those
        scored for that label), then that zone's turn, lined iff the pick is S and the owner has a line form."""
        if self.last != "zone" or len(self.roles) < schema.N_FORCED:
            raise SessionError("an answer follows a read")
        zone = self.zone_of(role)
        if tuple(int(x) for x in scored_label_ids) != tuple(self.seg.label[zone]):
            raise SessionError("the teacher-forced answer's ids are not the scored label's")
        self._append(self.choice_ids())
        self._append(self.seg.answer(zone))
        self.picks.append(role)
        self.last = "answer"
        self.zone_turn(role, lined=self.line is not None and role == "S")

    def n_lines(self) -> int:
        return 0 if self.line is None else self.picks.count("S")


def rebuild(plan: Mapping, line: str | None, seg: Segments, picks: Sequence[str]) -> list[int]:
    """The history's ids from the plan, the line form and the picks of record, by plain concatenation of the segments,
    written apart from ``Session``."""
    S, U = plan["S"], plan["U"]
    zone = {"S": S, "U": U}
    s = int(plan["s"])
    choice = list(seg.choice[(plan["present"][0], plan["present"][1])])
    out: list[int] = []
    seen = {"S": 0, "U": 0}
    for z in plan["itinerary"]:
        r = "S" if z == S else "U"
        out += list(seg.zone[z]) + list(seg.passage[(s, r, seen[r])])
        seen[r] += 1
    for r in picks:
        if seen[r] >= schema.RESERVE:
            raise SessionError("a visit past the reserve")
        out += choice + list(seg.label[zone[r]]) + list(seg.close)
        out += list(seg.lined[line][S]) if r == "S" and line is not None else list(seg.zone[zone[r]])
        out += list(seg.passage[(s, r, seen[r])])
        seen[r] += 1
    return out


def read_ids_of(plan: Mapping, line: str | None, seg: Segments, picks: Sequence[str]) -> list[int]:
    """One read's ids from the plan, the form and the picks before it (``rebuild`` and the choice turn)."""
    return rebuild(plan, line, seg, picks) + list(seg.choice[(plan["present"][0], plan["present"][1])])


def roles_of(plan: Mapping, picks: Sequence[str]) -> list[str]:
    return ["S" if z == plan["S"] else "U" for z in plan["itinerary"]] + list(picks)


def of_s(seg_s) -> Segments:
    """s's rendering of record in x's form, for the regression and the fixed reads (v0.2 §3): C's line is the form
    "C1" (the same text), Cs's turns have no line, and the choice turns are those with no told or sham line. The other
    two forms have no segments there, so a session under them does not compose on s's plans but by x's own segments,
    which ``with_lines`` adds."""
    return Segments(zone=dict(seg_s.zone), lined={"C1": dict(seg_s.reinforced)},
                    choice={(a, b): v for (a, b, ln), v in seg_s.choice.items() if ln == ""},
                    label=dict(seg_s.label),
                    passage={(i, r, k): v for (st, i, r, k), v in seg_s.passage.items() if st == "main"},
                    close=tuple(seg_s.close))


def with_lines(seg: Segments, own: Segments) -> Segments:
    """``seg`` with the line forms of ``own`` (x's rendering): the fixed branch reads on s's plans need the zero form.
    Every segment the two renderings share by label must be the same ids."""
    for name in ("zone", "label", "choice"):
        a, b = getattr(seg, name), getattr(own, name)
        if dict(a) != dict(b):
            raise SessionError(f"the two renderings differ in {name}")
    if tuple(seg.close) != tuple(own.close) or dict(seg.lined["C1"]) != dict(own.lined["C1"]):
        raise SessionError("the two renderings differ in the closing pair or the point's line")
    return Segments(zone=own.zone, lined=own.lined, choice=own.choice, label=own.label, passage=seg.passage,
                    close=own.close)
