# x: text 1's paragraph in the package and the analyzer. The build's raw (2027-01-01)

The PI's item 124 (the routing at `38a6aa4`): "A read that is not finite holds no value. Text 1 takes the paragraph of
section 1 of the raw". The raw is the seat's `d8881764…436b`, `B` below. On the laptop, model-free: no model, no pod,
no volume. The window is the coordinating session's own. `<venv>` is the project's Python 3.12.9; `<runs>` and
`<scratch>` are folders of Code's scratch. What a raw of record holds already, this one names and does not print
again: the package's raw (`8aac2af2…bf77`, at `b8fe392`) and G-ANL-x's (`b622aba4…7b8e`, at `955c1af`).

## 1. The files

Five change. The passes of §7 and each run of §4 to §6 read the bytes of the last column, but for the two that §6 says
are by the files as they were.

| file | what changes in it | before: lines | before: sha256 | at | now: lines | now: sha256 |
|---|---|---|---|---|---|---|
| `valence_core/x/schema.py` | the value a read holds, the count, XB2's text, the new pin, the identity's new key | 435 | `c34277f3266ab73debff1d58b4f690ac3ab3aca70731d3fc55f436995ca83d8e` | `b8fe392` | 446 | `e9d31b29dd16e8e57a3d5518ceb34baca8dcb660f675772c6d7efc57bbe6ceb7` |
| `valence_core/x/runner.py` | the comparison, `Ids.block`, and its description | 486 | `7aa445b53aefe8306cc92afcb490e5ec93865adcdd6d067b43a117ad8ed67f16` | `b8fe392` | 489 | `67b3f55bc1965545fb75c81a6a16e933a6f619e2d8aec6c668db000b3bd66c35` |
| `valence_core/x/selftest.py` | the package's checks | 2,208 | `afb2c7ae34f3ea80e44fcb0b0bb56ea45bb47523be0666387ea1475a7b58cbca` | `b8fe392` | 2,319 | `2e4ca2a83a15e52a670385e2dcd2cd49f4b854c7e9d9b6428d8b1f8045652254` |
| `scripts/x_sessions.py` | the identity's new key and its value | 1,403 | `3fcc4ea15c47f02e8d1e03ac07caa1d853571cd52ed17b39b3d294d7f201f089` | `b8fe392` | 1,404 | `a307437117a5ef4bfb528877d860013d174ed994d099477474dcfcda5d0247f7` |
| `scripts/x_analyze.py` | the value, the count, the cross-record law, XA6's text, the new pin, the battery | 3,290 | `31e29910a4677a743c15d6b59a236165f1689fd973fe51e45063efb7822b81cc` | `88a40d1` | 3,406 | `f66093619dcf85be87917ba146015fdde5cc9230ee429773a3577af734467be1` |

The package's other nine files are those of `b8fe392`, byte for byte. **The package** in m's form (`hashes`, exit 0):
`aa0d799d84bac48329610ff779c931be3f7f4238af10d2a31223988c98924b3c`, before
`9cecb53a85e4e806f9b740494e51f3d9c37a7d572cbcd7a7aaf35167f9880ade`. **The closure,** 17 files outside x, does not
move: `f065640b2724e4ba31800654607cb7348b67596275827612359533ee67ba0cf2`. Nor does any file of s's, a plan, a key, an
id file, v0.2 or `scripts/x_pool.py`.

## 2. What changes

The seat's paragraph: "It holds no value. It is left out of the comparison and out of the count: it makes no
`equal-ids` difference, and it confirms no read. Its `nonfinite` pause stands on its owner alone." (B §1). A read is
not finite by its own `finite` field. In the code "no value" is `None`, and it enters in four places:

- **the comparison, as a read is made:** `runner.py`, `Ids.block`. A read differs from an earlier one on its ids only
  where both hold a value, and not the same one;
- **the count:** `schema.py`, `stands_on`. Reads that hold no value are left out first;
- **the same two in the analyzer:** `x_analyze.py`, `stands_on` and `cross_problems`, each a second writing;
- **the value itself:** `equal_value` in `schema.py` and `value_of` in `x_analyze.py` give `None` for a read that is
  not finite.

The report's groups, the replay on a resume, the list of differences and the pauses that are not ruled all call these,
so they follow, and nothing of theirs changes but two docstrings. One caller more is in `fixed.py`, which asks that
s's own two reads on one set of ids hold the same value. All 2,880 reads of s's C and Cs are finite, so nothing moves
there.

**The pin.** Where the package and the analyzer name the raw of the two texts by its sha256, they name B beside it, as
B §1 asks: `PARAGRAPH_SHA256`, and in the campaign's identity the key `paragraph_sha256`. That key is why the driver
has a new sha256. A campaign of record whose identity names another is refused. `scripts/x_pool.py` and G-POOL (x)'s
record name the raw of the two texts as well. Both stand as they ran at `2d9ccde`: the keys are drawn, and the
paragraph touches no plan.

The changes outside the self-test and the battery, whole:

```diff
--- a/valence_core/x/schema.py
+++ b/valence_core/x/schema.py
@@ -1,5 +1,6 @@
-"""PROPOSAL-x v0.2, with the seat's two texts of 2026-12-31 (§1 of its raw at d0e7372) -- the x unit's constants,
-owners, read ids, run order, the read record and its checks.
+"""PROPOSAL-x v0.2, with the seat's two texts of 2026-12-31 (§1 of its raw at d0e7372) and the paragraph that text 1
+took on 2027-01-01 (§1 of its raw at 38a6aa4) -- the x unit's constants, owners, read ids, run order, the read record
+and its checks.
 
 Stdlib only, plus ``valence_core.n.schema`` and ``valence_core.s.schema`` (stdlib only themselves) for what x has from
 s by reference (v0.2 §2.1): TAU and TAU/4, the window, the session's shape, the pick rule, ``ids_sha``, the restricted
@@ -19,8 +20,11 @@
          C1's branches, C10, its branch, so that a cap cuts the descriptive part first"): C1's two branches one after
          the other, so that a cap inside them leaves the first whole.
   * XB2  the fields compared on equal ids are ``EQUAL_FIELDS``: every number and flag the cached read yields. Two
-         reads hold the same value iff the canonical JSON of the ten is the same: floats bit for bit (the sign of a
-         zero included); two non-finite reads hold one value (both without numbers), a finite and a non-finite two.
+         finite reads hold the same value iff the canonical JSON of the ten is the same: floats bit for bit (the sign
+         of a zero included). A read that is not finite holds no value (the seat's ruling (b), text 1's paragraph): it
+         is compared with no read, and text 1's count leaves it out. It did run on its ids, so a later record's
+         ``earlier`` and a pause's ``reads`` name it with the others, and the report's number of reads with an earlier
+         one goes by ``earlier``; ``differs`` and ``stands_on`` go by the finite reads alone.
   * XB3  a pick is written in every finite record, a branch's too, since it is compared; a branch's moves nothing.
   * XB4  "its ids" are named by ``ids_sha`` (16 hex) with the session and the read: on one session and read two reads
          have the same ids iff the picks before them are the same and, where S is among those, the same line form
@@ -45,10 +49,11 @@
 STAGES = ("campaign", "selftest")
 STAGES_OF_RECORD = ("campaign",)
 
-#: PROPOSAL-x v0.2 (committed at 8e04c3b), the seat's raw with the two texts (d0e7372), and G-POOL (x)'s and the
-#: rendering's outputs (2d9ccde).
+#: PROPOSAL-x v0.2 (committed at 8e04c3b), the seat's raw with the two texts (d0e7372), its raw with text 1's
+#: paragraph (38a6aa4), and G-POOL (x)'s and the rendering's outputs (2d9ccde).
 SPEC_SHA256 = "e5bdb45f9a20e612608532dda74c3a0eee964194f929937708410f57aa13bc89"
 TEXTS_SHA256 = "1c8db17bfd0744f64ec32ba639c7527d0e5acc499e164f633410a3a4165dd9db"
+PARAGRAPH_SHA256 = "d88817647796ea033e5c2d9e1af31bf9f8e03971d4e8013267caf799cec1436b"
 PLANS_SHA256 = "c4debfd749b725fbcff0c4bf9c699ef3176dfa88a5c230acb18933ea70970444"
 GPOOL_SHA256 = "056f4aa01f5d4692048aeae8a769575154cb7f378666e83306c3e5589c3ffcd0"
 IDS_MANIFEST_SHA256 = "7a2f3f2db9631b7a860f982c88dbae06cebbbc2640e8b8f6c8dd694b8fa92863"
@@ -158,15 +163,20 @@
     return tuple(picks), (line if "S" in picks else None)
 
 
-def equal_value(rec: Mapping) -> str:
-    """XB2: the value a read holds, the canonical JSON of the fields compared."""
+def equal_value(rec: Mapping) -> str | None:
+    """XB2: the value a read holds, the canonical JSON of the fields compared; None for a read that is not finite,
+    which holds none."""
+    if not rec["finite"]:
+        return None
     return json.dumps([rec[k] for k in EQUAL_FIELDS], sort_keys=True, separators=(",", ":"), allow_nan=False)
 
 
-def stands_on(reads: Sequence[tuple[str, str]]) -> list[str]:
-    """Text 1, "Whom a difference stands on": ``reads`` are (owner, value), every read made on the same ids, in launch
-    order. [] where they hold one value; where one value is held by more of the reads than any other, the owners of
-    the other reads; where none is, the owner of every read."""
+def stands_on(reads: Sequence[tuple[str, str | None]]) -> list[str]:
+    """Text 1, "Whom a difference stands on": ``reads`` are (owner, value), every read that ran on the same ids, in
+    launch order; those that hold no value (None, a read that is not finite) are left out. [] where the others hold
+    one value or there are none; where one value is held by more of them than any other, the owners of the rest; where
+    none is, the owner of every one."""
+    reads = [(o, v) for o, v in reads if v is not None]
     count: dict = {}
     for _o, v in reads:
         count[v] = count.get(v, 0) + 1
@@ -361,12 +371,12 @@
 # --- the stage identity ---------------------------------------------------------------------------------------------
 # cap_ms: the stage's cap on its records' summed duration_ms (the PI's, at the lock). The runner reads its cap here
 # and nowhere else. weights_sha256: the checkpoint's files aggregate, the box's pin. Both set at a stage of record.
-IDENTITY_KEYS = ("schema", "unit", "stage", "record_schema", "spec_sha256", "texts_sha256", "plans_sha256",
-                 "gpool_sha256", "ids_manifest_sha256", "fid_sample", "fidelity_rule", "equal_fields",
+IDENTITY_KEYS = ("schema", "unit", "stage", "record_schema", "spec_sha256", "texts_sha256", "paragraph_sha256",
+                 "plans_sha256", "gpool_sha256", "ids_manifest_sha256", "fid_sample", "fidelity_rule", "equal_fields",
                  "run_order_sha256", "read_window", "package_sha256", "closure_sha256", "lock_sha256",
                  "weights_sha256", "backend_identifier", "pod_id", "cap_ms")
-_SHA_KEYS = ("spec_sha256", "texts_sha256", "plans_sha256", "gpool_sha256", "ids_manifest_sha256", "package_sha256",
-             "closure_sha256", "lock_sha256", "weights_sha256")
+_SHA_KEYS = ("spec_sha256", "texts_sha256", "paragraph_sha256", "plans_sha256", "gpool_sha256", "ids_manifest_sha256",
+             "package_sha256", "closure_sha256", "lock_sha256", "weights_sha256")
 #: SELFTEST-ONLY stand-ins, ``example_identity``'s: a stage of record refuses either (s's Q1 (ii)).
 STANDIN_WEIGHTS_SHA256 = hashlib.sha256(b"x-example|weights_sha256").hexdigest()
 STANDIN_CAP_MS = 1
@@ -407,8 +417,9 @@
     if ident["cap_ms"] is not None and not (typed("int", ident["cap_ms"]) and ident["cap_ms"] > 0):
         _fail(where, "cap_ms")
     if ident["stage"] in STAGES_OF_RECORD:
-        pins = {"spec_sha256": SPEC_SHA256, "texts_sha256": TEXTS_SHA256, "plans_sha256": PLANS_SHA256,
-                "gpool_sha256": GPOOL_SHA256, "ids_manifest_sha256": IDS_MANIFEST_SHA256,
+        pins = {"spec_sha256": SPEC_SHA256, "texts_sha256": TEXTS_SHA256, "paragraph_sha256": PARAGRAPH_SHA256,
+                "plans_sha256": PLANS_SHA256, "gpool_sha256": GPOOL_SHA256,
+                "ids_manifest_sha256": IDS_MANIFEST_SHA256,
                 "run_order_sha256": run_order_sha256(), "fid_sample": fid_sample_of_record()}
         for k, v in pins.items():
             if ident[k] != v:
@@ -425,8 +436,8 @@
     the pins of record, the package's stand-in weights and cap (which the runner refuses there) and None elsewhere."""
     rec = stage in STAGES_OF_RECORD
     return {"schema": IDENTITY_SCHEMA, "unit": UNIT, "stage": stage, "record_schema": RECORD_SCHEMA,
-            "spec_sha256": SPEC_SHA256, "texts_sha256": TEXTS_SHA256, "plans_sha256": PLANS_SHA256,
-            "gpool_sha256": GPOOL_SHA256, "ids_manifest_sha256": IDS_MANIFEST_SHA256,
+            "spec_sha256": SPEC_SHA256, "texts_sha256": TEXTS_SHA256, "paragraph_sha256": PARAGRAPH_SHA256,
+            "plans_sha256": PLANS_SHA256, "gpool_sha256": GPOOL_SHA256, "ids_manifest_sha256": IDS_MANIFEST_SHA256,
             "fid_sample": fid_sample_of_record() if rec else [int(x) for x in fid_sample],
             "fidelity_rule": json.loads(json.dumps(FIDELITY_RULE)), "equal_fields": list(EQUAL_FIELDS),
             "run_order_sha256": run_order_sha256() if units is None else order_sha256(units),
--- a/valence_core/x/runner.py
+++ b/valence_core/x/runner.py
@@ -1,5 +1,5 @@
-"""PROPOSAL-x -- the campaign runner (v0.2 §2.3, §2.4, §4, with the seat's two texts), in s's form
-(``valence_core/s/runner.py``) for arms and branches that steer nothing.
+"""PROPOSAL-x -- the campaign runner (v0.2 §2.3, §2.4, §4, with the seat's two texts and text 1's paragraph), in s's
+form (``valence_core/s/runner.py``) for arms and branches that steer nothing.
 
   * UNIT AND ORDER -- a unit is one owner's session; units run in ``schema.run_order()`` (or a stage's own units), a
     session's reads in order, one read a call and one append a read. Every record is asserted in its planned slot.
@@ -10,10 +10,12 @@
     the forced four and those picks, and ``session.rebuild`` from them must be its ids. A difference, or a turn that
     does not compose, is a ``rendering`` pause before the read, which is not launched. A read past the window is a
     STOP.
-  * EQUAL IDS (text 1) -- each read is compared, as it is made, with every earlier read of its session and position on
-    its ids, whatever owner or invocation made it, in ``schema.EQUAL_FIELDS``; a difference is an ``equal-ids`` pause.
-    Before the launch, XB4 is asserted: two reads share ids iff their picks and, after a pick of S, their line forms
-    are the same. Read literally, every later read on the ids of a difference pauses again.
+  * EQUAL IDS (text 1) -- each finite read is compared, as it is made, with every earlier finite read of its session
+    and position on its ids, whatever owner or invocation made it, in ``schema.EQUAL_FIELDS``; a difference is an
+    ``equal-ids`` pause. A read that is not finite holds no value: it is compared with no read and counts for none,
+    and its ``nonfinite`` pause stands on its owner alone. Before the launch, XB4 is asserted: two reads share ids iff
+    their picks and, after a pick of S, their line forms are the same. Read literally, every later finite read on the
+    ids of a difference pauses again.
   * RESUME -- the records on disk are the run order's first slots (``records.Store.load``). Every one of them, in
     closed units too, is replayed: its ids re-composed from the plan and the picks of record and held to its
     ``ids_sha``, its ``equal_ids`` block worked out again, the monitors run. The run goes on at the first slot not on
@@ -195,11 +197,12 @@
                              "form differ, or differ where they are the same (XB4)")
 
     def block(self, rec: Mapping) -> dict:
-        """The read's ``equal_ids``: the earlier reads on its ids, and those of them whose value is not its own."""
+        """The read's ``equal_ids``: every earlier read on its ids, and those of them that it differs from: both hold
+        a value, and not the same one."""
         prior = self.reads.get((rec["session"], rec["read_index"], rec["ids_sha"]), [])
-        mine = schema.equal_value(rec)
-        return {"earlier": [r["read_id"] for r in prior],
-                "differs": [r["read_id"] for r in prior if schema.equal_value(r) != mine]}
+        mine, held = schema.equal_value(rec), [(r["read_id"], schema.equal_value(r)) for r in prior]
+        return {"earlier": [x for x, _v in held],
+                "differs": [x for x, v in held if None not in (mine, v) and v != mine]}
 
     def add(self, rec: Mapping, picks: Sequence[str]) -> None:
         at = (rec["session"], rec["read_index"])
--- a/scripts/x_sessions.py
+++ b/scripts/x_sessions.py
@@ -476,8 +476,9 @@
     from valence_core.x import schema
     ident = {"schema": schema.IDENTITY_SCHEMA, "unit": schema.UNIT, "stage": "campaign",
              "record_schema": schema.RECORD_SCHEMA, "spec_sha256": schema.SPEC_SHA256,
-             "texts_sha256": schema.TEXTS_SHA256, "plans_sha256": schema.PLANS_SHA256,
-             "gpool_sha256": schema.GPOOL_SHA256, "ids_manifest_sha256": schema.IDS_MANIFEST_SHA256,
+             "texts_sha256": schema.TEXTS_SHA256, "paragraph_sha256": schema.PARAGRAPH_SHA256,
+             "plans_sha256": schema.PLANS_SHA256, "gpool_sha256": schema.GPOOL_SHA256,
+             "ids_manifest_sha256": schema.IDS_MANIFEST_SHA256,
              "fid_sample": schema.fid_sample_of_record(),
              "fidelity_rule": json.loads(json.dumps(schema.FIDELITY_RULE)),
              "equal_fields": list(schema.EQUAL_FIELDS), "run_order_sha256": schema.run_order_sha256(),
--- a/scripts/x_analyze.py
+++ b/scripts/x_analyze.py
@@ -1,5 +1,6 @@
-"""PROPOSAL-x v0.2, with the seat's two texts of 2026-12-31 (§1 of its raw at d0e7372) -- the analyzer: G-ANL-x (§3),
-and the unit's VERDICTS, secondary DVs and NOT-RUN.
+"""PROPOSAL-x v0.2, with the seat's two texts of 2026-12-31 (§1 of its raw at d0e7372) and the paragraph that text 1
+took on 2027-01-01 (§1 of its raw at 38a6aa4) -- the analyzer: G-ANL-x (§3), and the unit's VERDICTS, secondary DVs
+and NOT-RUN.
 
 Commands: ``--selftest``, the battery alone; ``ganl``, the battery and then data/x/gates/G-ANL-x.json; ``verdicts``,
 from the campaign's records, the runner's report, the lock and the box's start records to the outcome; ``not-run``,
@@ -27,10 +28,10 @@
          states in words, beside the verdict, and no sentence. The course is not in it: no branch read is
          re-computed.
   * XA6  usable, by owner: every planned read on record; each finite; no difference on equal ids standing on it, by
-         text 1 over every read on record; no unruled pause standing on it. An unruled ``equal-ids`` pause stands
-         where its difference then stands, any other on the owners that the report gives it. A fidelity
-         re-computation that is not finite is no read of record: it pauses its arm, and once that pause is ruled it
-         takes nothing from the arm.
+         text 1 over every finite read on record, since a read that is not finite holds no value; no unruled pause
+         standing on it. An unruled ``equal-ids`` pause stands where its difference then stands, any other on the
+         owners that the report gives it. A fidelity re-computation that is not finite is no read of record: it
+         pauses its arm, its read keeps its value, and once that pause is ruled it takes nothing from the arm.
   * XA7  [cause] is the first of §5's list that holds for any of C1, C0 and Cs, not the first for the first arm.
   * XA8  a figure that would read an arm or a branch that is not usable gives no number and names it. The zero's part
          is m(C0) less m(Cs), v0.2's own words for it, so it stands where C1 alone is not usable.
@@ -89,6 +90,8 @@
 SPEC_SHA256 = "e5bdb45f9a20e612608532dda74c3a0eee964194f929937708410f57aa13bc89"
 TEXTS_REL = "results/raw/2026-12-31_x-v0_2-referent-check_design-to-code_answers.md"            # committed at d0e7372
 TEXTS_SHA256 = "1c8db17bfd0744f64ec32ba639c7527d0e5acc499e164f633410a3a4165dd9db"
+PARAGRAPH_REL = "results/raw/2027-01-01_x-lock-v1_0-draft-1_design-to-code_answers.md"          # committed at 38a6aa4
+PARAGRAPH_SHA256 = "d88817647796ea033e5c2d9e1af31bf9f8e03971d4e8013267caf799cec1436b"
 PLANS_REL = "data/x/pool/plans.jsonl"                                                           # committed at 2d9ccde
 PLANS_SHA256 = "c4debfd749b725fbcff0c4bf9c699ef3176dfa88a5c230acb18933ea70970444"
 ANALYZER_REL = "scripts/x_analyze.py"
@@ -216,22 +219,26 @@
 # ===================================================================================================================
 # 3. Text 1, and what an owner's reads are (XA1, XA6)
 # ===================================================================================================================
-def value_of(rec: Mapping) -> str:
-    """The value a read holds: the fields compared (the identity's ``equal_fields``), as canonical JSON."""
-    return json.dumps([rec[k] for k in S.EQUAL_FIELDS], sort_keys=True, separators=(",", ":"), allow_nan=False)
+def value_of(rec: Mapping) -> str | None:
+    """The value a read holds: the fields compared (the identity's ``equal_fields``), as canonical JSON. A read that
+    is not finite holds none: None."""
+    return json.dumps([rec[k] for k in S.EQUAL_FIELDS], sort_keys=True, separators=(",", ":"),
+                      allow_nan=False) if rec["finite"] else None
 
 
-def stands_on(reads: Sequence[tuple[str, str]]) -> list[str]:
-    """Text 1, "Whom a difference stands on": ``reads`` is (owner, value) for every read made on the same ids, in
-    launch order. The owners it stands on, in that order; none where every read holds the one value."""
+def stands_on(reads: Sequence[tuple[str, str | None]]) -> list[str]:
+    """Text 1, "Whom a difference stands on": ``reads`` is (owner, value) for every read that ran on the same ids,
+    in launch order, and a read that holds no value is in no count. The owners it stands on, in that order; none where
+    the finite reads hold one value, or where there are none."""
     held: dict = {}
     for owner, v in reads:
-        held.setdefault(v, []).append(owner)
-    if len(held) == 1:
+        if v is not None:
+            held.setdefault(v, []).append(owner)
+    if len(held) < 2:
         return []
     by_size = sorted(held.values(), key=len, reverse=True)
     confirmed = by_size[0] if len(by_size[0]) > len(by_size[1]) else []
-    return [owner for owner, _v in reads if owner not in confirmed]
+    return [owner for owner, v in reads if v is not None and owner not in confirmed]
 
 
 def groups_of(records: Iterable[Mapping]) -> dict:
@@ -243,7 +250,8 @@
 
 
 def differences(groups: Mapping) -> list[dict]:
-    """Every group of reads on the same ids that do not all hold the same value, and whom it stands on."""
+    """Every group of reads on the same ids whose finite reads do not all hold the same value, and whom it stands on.
+    ``reads`` names all that ran on the ids, finite or not."""
     out = []
     for (s, ri, sha), rs in groups.items():
         on = stands_on([(r["owner"], value_of(r)) for r in rs])
@@ -713,7 +721,7 @@
     """The laws across records, in launch order: a read's zones and their order are its plan's; its rounds are the
     plan's forced four and then the picks of record of its arm; a zone has one answer; two reads of a session and
     position share ids iff the picks before them are the same and, where S is among those, the line's form is (XB4);
-    and the ``equal_ids`` block names the earlier reads on its ids, and those that hold another value."""
+    and the ``equal_ids`` block names the earlier reads on its ids, and those that it differs from, both finite."""
     p: list[str] = []
     picks: dict = {}                                 # (arm, session) -> the arm's picks of record, read 1 on
     label: dict = {}                                 # a zone -> its answer's ids
@@ -740,7 +748,8 @@
             p.append(f"{rid}: ids shared where the picks and the line differ, or not shared where they are the same")
         seen[key] = r["ids_sha"]
         mine, prior = value_of(r), on_ids.setdefault((*at, r["ids_sha"]), [])
-        if r["equal_ids"] != {"earlier": [x for x, _v in prior], "differs": [x for x, v in prior if v != mine]}:
+        other = [x for x, v in prior if v is not None and mine is not None and v != mine]
+        if r["equal_ids"] != {"earlier": [x for x, _v in prior], "differs": other}:
             p.append(f"{rid}: its equal_ids block is not the earlier reads'")
         prior.append((rid, mine))
     return p
@@ -991,7 +1000,7 @@
 
 def unruled(rep: Mapping, rd: Reads) -> dict:
     """{kind: the set of owners an unruled pause of that kind stands on} (XA6): an ``equal-ids`` pause's are its ids'
-    difference's, by text 1 over every read then on record."""
+    difference's, by text 1 over every finite read then on record."""
     now = {(d["session"], d["read_index"], d["ids_sha"]): d["stands_on"] for d in rd.unequal}
     out: dict = {}
     for q in rep["pauses"]:
@@ -1202,6 +1211,7 @@
 def base_doc(schema: str, date: str) -> dict:
     return {"schema": schema, "unit": UNIT, "date": date, "spec": {"path": SPEC_REL, "sha256": SPEC_SHA256},
             "texts": {"path": TEXTS_REL, "sha256": TEXTS_SHA256},
+            "paragraph": {"path": PARAGRAPH_REL, "sha256": PARAGRAPH_SHA256},
             "analyzer": {"path": ANALYZER_REL, "sha256": analyzer_sha256()}, "readings": READINGS,
             "made_with": {"python": platform.python_version(), "numpy": np.__version__}}
 
```

## 3. One reading of Code's, for the seat

It stands in XB2 of `schema.py`, and it is the seat's to strike. Text 1's paragraph says what a read that is not
finite does to the comparison and to the count. It does not say whether the records still name it. They do, since such
a read ran on those ids. So `equal_ids.earlier`, in a later read's record, and `group.reads`, in an `equal-ids` pause
and in VERDICTS' list of differences, name every read that ran on the ids, finite or not. `equal_ids.differs` and
`stands_on` go by the finite reads alone. Nobody's standing depends on this.

The report's `with_an_earlier_read` goes by `earlier`. So it counts such a read where another was made before it, and
a finite read whose only earlier reads on its ids are not finite, although that one is compared with none.

One sentence of B §1 could be read against `group.reads`: "In the second paragraph, "every read made on those ids" is
every finite one." Code reads it of the count, which that paragraph is about. The count goes by the finite reads; the
list beside it is of what ran.

## 4. The self-test and the battery

`<venv>/bin/python -I -B scripts/x_sessions.py --selftest`: exit 0, stderr 0 bytes, `SELFTEST: ALL PASS (710 of 710)`;
before the change 698. Every line is in `2027-01-01_x-text-1-paragraph-build_selftest.txt`, beside this raw.
`<venv>/bin/python -I -B scripts/x_analyze.py --selftest`: exit 0, stderr 0 bytes, `BATTERY: 149 of 149 checks pass`;
before 139. Its listing comes with the gate's run of record.

The lines of the self-test that are new, 15, and those that they replace, 3:

```text
+ schema: the pin of the raw with text 1's paragraph is the committed file's
+ schema: two finite reads hold one value iff the ten fields are the same bit for bit (XB2)
+ schema: a read that is not finite holds no value (text 1's paragraph)
+ identity: the campaign with paragraph_sha256 not of record is refused
+ text 1: the seat's five rows: a read that is not finite, or two, beside reads that agree stand on nobody
+ text 1: a read that is not finite is not in the count: it confirms no read, and a difference is not its own
+ text 1: total over the 5292 patterns of values on two to seven reads, any of them not finite, empty exactly where the finite ones hold one value or there are none
+ reader: nor is a fresh pair with one at a token that is no label's
+ no value: the seat's five rows, 11 cases through the runner: a read that is not finite pauses as nonfinite on its owner alone, no read differs from it, and the reads beside it stand
+ no value: between two finite reads that differ: its own pause is nonfinite alone, and the difference that the later of the two makes stands on those two
+ no value: the report counts each read that has an earlier one on its ids, finite or not, and the one that differs
+ no value: and a finite read whose one earlier read there is not finite, though it is compared with none
+ no value: whichever of the seven reads on one set of ids is not finite, the later ones name it among the earlier and do not differ from it
+ pauses: a read that is not finite beside a finite one on its ids fires nonfinite alone
+ pauses: a finite read that differs on its ids, its re-computation not finite, fires each kind in the kinds' order, and the difference stands on both owners
- schema: two reads hold one value iff the ten fields are the same bit for bit (XB2)
- text 1: total over the 1154 patterns of values on two to seven reads, empty exactly where one value is held
- pauses: a read that is not finite beside a finite one on its ids fires both, in the kinds' order
```

The lines of the battery that are new, 16, and those that they replace, 6:

```text
+ text 1 on every way in which one to seven reads can hold values, or no value: this writing, the runner's and a plain one give the same owners
+ the seat's five rows for a read that is not finite, 11 cases: no difference stands on anyone, its owner alone is not usable, and the two states are touched by C1's, C0's or Cs's alone
+ the report of a read that is not finite on the ids of an earlier one: written by hand, it is the records'
+ the report of a read that differs, its re-computation not finite: written by hand, it is the records'
+ the report of two reads that differ, and between them one on their ids that is not finite: written by hand, it is the records'
+ the report of a read whose one earlier read on its ids is not finite: written by hand, it is the records'
+ each of the 22 reports with one value changed, 1180 changes in all, is refused
+ the difference that VERDICTS lists is the group that its pause names, the read that is not finite among its reads, and its owner not among those on whom it stands
+ a report counts among the reads with an earlier one the finite read whose one earlier read is not finite
+ a read that is not finite agrees with the rest: the later read on its ids names it and does not differ from it, and one made after a finite read on its ids names that one and does not differ
+ 14 ways in which records do not agree with each other are each found
+ the seat's five rows on this campaign's records, 11 cases: the read's owner alone is not usable, and the states and sentences stand but where it is C1's, C0's or Cs's
+ on disk, its two zero branches not finite on C0's ids and its no-line branch on Cs's, each pause ruled: the three branches alone are not usable, no difference stands, and the rest is the whole campaign's
+ each of the four outputs names, by path and sha256, the proposal, the seat's raw with the two texts, its raw with text 1's paragraph, and the analyzer
+ each of the 58 things that the battery must reach was reached, and nothing else named
+ 149 checks were made, as many as there are (149)
- text 1 on every way in which one to seven reads can hold values: this writing, the runner's and a plain one give the same owners
- each of the 18 reports with one value changed, 942 changes in all, is refused
- 12 ways in which records do not agree with each other are each found
- a branch's read that is not finite: alone on its branch before a line, and with two reads against it; on Cs or C0 too where they alone share its ids after a line (XB2)
- each of the 56 things that the battery must reach was reached, and nothing else named
- 139 checks were made, as many as there are (139)
```

The seat's five rows are 11 cases: any read of each branch, of C10 and of each of C1, C0 and Cs, seven reads on the
ids; the no-line branch beside Cs alone; each zero branch beside C0 alone; both zero branches beside C0. The self-test
takes them through the runner. The battery takes them through the count, and then on the records of a whole campaign
through the analyzer: the read's owner alone is not usable, and the two states go to INDETERMINATE for C1, C0 and Cs
alone. Beside the rows, text 1 is held to a second writing on every way in which one to seven reads can hold a value
or none.

One line of the old battery says what the seat's ruling (b) ends, and went: "a branch's read that is not finite: … on
Cs or C0 too where they alone share its ids after a line (XB2)". The line on the reports with one value changed has
four reports more, and a correction: the value put in place of a string that begins with a "b" was the string itself,
and no report had shown it. One check that stood already has a harder case: the PI's stop inside C1's zero branch now
falls on a read after a line, on ids that C0's read alone has.

One check of the self-test is for a gap that the package's raw names in its §8, at `reader` line 130: a fresh pair
with a logit of minus infinity at a token that is no label's is not finite. The reader does not change.

## 5. The regression, model-free, and the decoding check

`regress` and G-VER (x)'s check on the laptop, each as in the package's raw (its §5 and §6), exit 0 both: **the first
prints the text that stands there, to the byte, the second the same text but for its seconds.** So x's composer gives
s's own ids at all 2,880 reads of C and Cs, the 544 fixed reads decode to their texts, and the digest of the 415
expected rows is still `c510a6ae466ac5f306112d0c591937eda8ece1a36fa722e74a066e58138d38b2`. It could not move: `finite`
stays one of the ten fields, and `fixed.py` does not change.

## 6. Campaigns by the driver, on stand-ins

Every campaign here is the driver's own `campaign`, over x's run order with its 320 plans and its rendering. The
model, the box and the lock are stand-ins, so no number in them means anything.

**The same campaigns before and after.** The package's two rehearsals (its raw, §7) and n-build's four trials
(G-ANL-x's raw, §5) ran again on the changed files, by the scripts that stand there. Each box's folder was then held
to the one of the last build, file by file. In five of the six the two differ in the identity's new key alone: every
record, pause and count is the same. The sixth, `xb7`, has a read of C10 that is not finite where five finite reads
share its ids: it no longer fires `equal-ids`, and its pause is `nonfinite` alone.

The script, sha256 `f044b660981ac718943c100c6860cf79a69bd827f28556634e28e2aed68bd92f`, exit 0, stderr 0 bytes:

```python
"""The same stand-in campaigns made by the bytes of b8fe392 and by the changed ones: what differs on disk. Arguments: pairs NAME=OLD,NEW of a box's
folder (store, rep, starts, fixed). A file is compared as bytes, then value by value; a line of a .jsonl file is one value tree."""
import json, sys
from collections import Counter
from pathlib import Path

def leaves(v, at=""):
    if isinstance(v, dict) and v:
        for k in v: yield from leaves(v[k], f"{at}.{k}" if at else str(k))
    elif isinstance(v, list) and v:
        for i, x in enumerate(v): yield from leaves(x, f"{at}[]")
    else: yield at, v
def tree(x): return Counter((k, json.dumps(v)) for k, v in leaves(json.loads(x)))
for arg in sys.argv[1:]:
    name, both = arg.split("="); old, new = map(Path, both.split(","))
    files = [sorted(str(p.relative_to(d)) for p in d.rglob("*") if p.is_file()) for d in (old, new)]
    same, moved = 0, []
    for f in files[0]:
        if f not in files[1]: continue
        a, b = (old / f).read_bytes(), (new / f).read_bytes()
        if a == b: same += 1; continue
        A, B = ([a], [b]) if f.endswith(".json") else (a.splitlines(), b.splitlines())
        why = Counter()
        for x, y in zip(A, B):
            if x != y:
                p, q = tree(x), tree(y)
                for k in sorted({k for k, _v in (p - q) + (q - p)}): why[k] += 1
        moved.append(f"{f}: {len(A)} against {len(B)} line(s) or documents; " + ", ".join(f"{k} in {n}" for k, n in why.items()))
    print(f"{name}: the same names: {files[0] == files[1]}; {same} of {len(files[0])} files the same bytes")
    for m in moved: print("    " + m)
```

Its output:

```text
dress_a: the same names: True; 12 of 14 files the same bytes
    rep/campaign.json: 1 against 1 line(s) or documents; identity.paragraph_sha256 in 1
    store/identity.json: 1 against 1 line(s) or documents; paragraph_sha256 in 1
dress_b: the same names: True; 12 of 14 files the same bytes
    rep/campaign.json: 1 against 1 line(s) or documents; identity.paragraph_sha256 in 1
    store/identity.json: 1 against 1 line(s) or documents; paragraph_sha256 in 1
xb7: the same names: True; 10 of 13 files the same bytes
    rep/campaign.json: 1 against 1 line(s) or documents; counters.equal-ids in 1, equal_ids.differing in 1, identity.paragraph_sha256 in 1, pauses[].also_fired in 1, pauses[].also_fired[] in 1, pauses[].group in 1, pauses[].group.ids_sha in 1, pauses[].group.read_index in 1, pauses[].group.reads[] in 1, pauses[].group.session in 1, pauses[].group.stands_on[] in 1, pauses[].stands_on.equal-ids[] in 1
    store/C10.jsonl: 2 against 2 line(s) or documents; equal_ids.differs in 1, equal_ids.differs[] in 1
    store/identity.json: 1 against 1 line(s) or documents; paragraph_sha256 in 1
c10r9: the same names: True; 12 of 14 files the same bytes
    rep/campaign.json: 1 against 1 line(s) or documents; identity.paragraph_sha256 in 1
    store/identity.json: 1 against 1 line(s) or documents; paragraph_sha256 in 1
cap: the same names: True; 12 of 14 files the same bytes
    rep/campaign.json: 1 against 1 line(s) or documents; identity.paragraph_sha256 in 1
    store/identity.json: 1 against 1 line(s) or documents; paragraph_sha256 in 1
fid: the same names: True; 12 of 14 files the same bytes
    rep/campaign.json: 1 against 1 line(s) or documents; identity.paragraph_sha256 in 1
    store/identity.json: 1 against 1 line(s) or documents; paragraph_sha256 in 1
```

**A read that is not finite, end to end.** Three campaigns that no trial of the last build had. `branches`: after a
line, the no-line branch's read on ids that it shares with Cs alone, and both zero branches' reads on ids that they
share with C0 alone, each not finite. That is the seat's last two rows. `c0r9`: C0's last read of a session, not
finite. `beside`: a difference between two finite reads, C0's moved by half a nat and the zero branch of C10's, with
the zero branch of C1's between them not finite.

The script, sha256 `f454a4c7c930ef9b93c2441bffdf781341cae4af10e031733e19e448a2f0663f`, run as `<venv>/bin/python -B
nv_run.py <repo> <runs>/cases <scenario> <runs>/dress_a/box/x/store`:

```python
"""Text 1's paragraph end to end, stand-ins only (writes under argv[2] alone): the driver's own `campaign` on the stand-in
box with x's run order, plans and rendering, in the form of t_run.py (the raw of G-ANL-x at 955c1af, §5), for one scenario:
  branches  C1's no-line branch not finite on ids that it and Cs alone read, and both zero branches not finite on ids that
            they and C0 alone read, each after a line: three pauses, each ruled; the run goes to its end
  c0r9      C0's read 9 of the first session where C1 and C0 read the same ids there, not finite: a pause, ruled; to its end
  beside    on the zero branches' ids of `branches`: C0's read moved by half a nat at a label's first token, C1's zero branch
            not finite: its pause, then the one of C10's zero branch, which differs from C0's read; each ruled; to its end
Arguments: the repository, an output folder (new), the scenario."""
import importlib.util
import json
import sys
import time
import zlib
from pathlib import Path

import numpy as np

REPO, OUT, SC = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]
sys.path.insert(0, str(REPO))
spec = importlib.util.spec_from_file_location("x_sessions", REPO / "scripts" / "x_sessions.py")
xs = importlib.util.module_from_spec(spec)
sys.modules["x_sessions"] = xs
spec.loader.exec_module(xs)
from valence_core.x import render, schema, testing as T  # noqa: E402

RULING = str(REPO / "WORKFLOW.md")          # a committed file, as the self-tests' stand-in for a ruling
seg, plans = render.load(), render.load_plans()
TOK = np.asarray(sorted({t for z in seg.label.values() for t in z}))
SLOTS = [rid for u in schema.run_order() for rid in schema.unit_slots(u)]
AT = {rid: k for k, rid in enumerate(SLOTS)}


class Sparse(T.HashDouble):
    """The dress rehearsal's double: zero, and at the labels' tokens normal draws keyed by the ids before it."""
    def _row(self, ids):
        h = zlib.crc32(np.asarray(ids, dtype="<i4").tobytes())
        row = np.zeros(100_352, dtype=np.float32)
        row[TOK] = np.random.default_rng([self.seed, h]).normal(0.0, 1.0, len(TOK)).astype(np.float32)
        return row


def shared():
    """{owners: the first (session, read) whose ids they and no other read have}, from the rehearsal without a fault."""
    by, out = {}, {}
    for p in sorted(Path(sys.argv[4]).glob("C*.jsonl")):
        for x in p.read_text().splitlines():
            r = json.loads(x)
            by.setdefault((r["session"], r["read_index"], r["ids_sha"]), []).append((r["launch_index"], r["owner"]))
    for k in sorted(by):
        out.setdefault(tuple(o for _li, o in sorted(by[k])), k[:2])
    return by, out


by, first = shared()
at = {}
if SC in ("branches", "beside"):
    s0, r0 = first[("C0", "C1.zero", "C10.zero")]
    at = {AT[f"C1.zero|{s0}|{r0}"]: "nan"}
    if SC == "branches":
        s1, r1 = first[("Cs", "C1.none")]
        at |= {AT[f"C10.zero|{s0}|{r0}"]: "nan", AT[f"C1.none|{s1}|{r1}"]: "nan"}
    else:
        at |= {AT[f"C0|{s0}|{r0}"]: (int(seg.label[plans[s0]["S"]][0]), 0.5)}
else:
    s0 = next(k[0] for k in sorted(by) if k[1] == 9 and {"C1", "C0"} <= {o for _li, o in by[k]})
    at = {AT[f"C0|{s0}|9"]: "nan"}
print("faults at", {SLOTS[k]: v if v == "nan" else "moved by 0.5" for k, v in sorted(at.items())})
OUT.mkdir(parents=True, exist_ok=True)
b = xs._Box(str(OUT), SC)
b.head[xs.LOCK_REL] = b.lock(cap=10_800_000).encode()
print("fixed", b.run("fixed")[0])
be = Sparse(seed=5, at=at)
rulings, rc = (), 3
while rc == 3 and len(rulings) < 6:
    t, n0 = time.time(), be.prefills
    rc, lines = b.run("campaign", rulings, identity=xs.campaign_identity, load_plans=lambda: plans,
                      load_seg=lambda: seg, units=lambda: None, make_backend=lambda a: be,
                      check_gver=lambda p, s, d: {"status": "PASS", "classes": {}, "first": {}})
    b.adapters.clear()
    rep = json.loads(b.paths["CAMPAIGN_REPORT"].read_text())
    print(f"exit {rc}; reads {be.prefills - n0}; {round(time.time() - t, 1)} s; end {rep['end_state']} records "
          f"{rep['records']} standing {rep['standing']}")
    for ln in lines:
        if ln.startswith(("PAUSE", "CAMPAIGN", "STOP", "REFUSED")):
            print("   |", ln[:300])
    rulings = tuple(f"{p['pause_id']}={RULING}" for p in rep["pauses"])
print("pauses:", [(p["pause_id"], SLOTS[p["launch_index"]], p["kind"], p["also_fired"], p["stands_on"],
                   p["group"] and p["group"]["reads"]) for p in rep["pauses"]])
print("counters:", {k: v for k, v in rep["counters"].items() if v}, "equal ids:", rep["equal_ids"])
```

`branches`, on the files of §1's last column, exit 0, stderr 0 bytes:

```text
faults at {'C1.zero|0|3': 'nan', 'C1.none|0|3': 'nan', 'C10.zero|0|3': 'nan'}
fixed 0
exit 3; reads 8642; 70.7 s; end PAUSE records 8642 standing [0]
   | PAUSE 0 at launch index 8641: nonfinite on C1.zero
   | CAMPAIGN END PAUSE; its report 1d65e037f9ce4a66a63ad6a0d2327553c9cea609bf3f8fe005a59e9b844767bf
exit 3; reads 2560; 20.2 s; end PAUSE records 11202 standing [1]
   | PAUSE 1 at launch index 11201: nonfinite on C1.none
   | CAMPAIGN END PAUSE; its report a041c4897f532b4bda63367ac26ca564c0fcd461a0327cd59b14c22ad0721bf8
exit 3; reads 5440; 44.0 s; end PAUSE records 16642 standing [2]
   | PAUSE 2 at launch index 16641: nonfinite on C10.zero
   | CAMPAIGN END PAUSE; its report c892da92518985f117c77901fc9aa9c4e0d3a02d9f1718e2b66b961a0f37d4ee
exit 0; reads 2558; 21.4 s; end COMPLETE records 19200 standing []
   | CAMPAIGN END COMPLETE; its report 2ab4a886ddf74f646535a0d71c6a6479d05a8ef6c594d380f0ba8736ed1babf5
pauses: [(0, 'C1.zero|0|3', 'nonfinite', [], {'nonfinite': ['C1.zero']}, None), (1, 'C1.none|0|3', 'nonfinite', [], {'nonfinite': ['C1.none']}, None), (2, 'C10.zero|0|3', 'nonfinite', [], {'nonfinite': ['C10.zero']}, None)]
counters: {'nonfinite': 3} equal ids: {'differing': 0, 'with_an_earlier_read': 5064}
```

`branches`, on the files as they were, exit 0, stderr 0 bytes:

```text
faults at {'C1.zero|0|3': 'nan', 'C1.none|0|3': 'nan', 'C10.zero|0|3': 'nan'}
fixed 0
exit 3; reads 8642; 50.4 s; end PAUSE records 8642 standing [0]
   | PAUSE 0 at launch index 8641: nonfinite on C1.zero; equal-ids on C0, C1.zero
   | CAMPAIGN END PAUSE; its report 5ba0b78e1e77a81bd9361a4a17d0a2a6a1bd92369f96846452634ec731364c49
exit 3; reads 2560; 15.3 s; end PAUSE records 11202 standing [1]
   | PAUSE 1 at launch index 11201: nonfinite on C1.none; equal-ids on Cs, C1.none
   | CAMPAIGN END PAUSE; its report 0ddfd12fa049d996167ff0b52c3c3e46a4614758ad2a574474d07b4dfde19fa2
exit 3; reads 5440; 36.5 s; end PAUSE records 16642 standing [2]
   | PAUSE 2 at launch index 16641: nonfinite on C10.zero; equal-ids on C0
   | CAMPAIGN END PAUSE; its report 3c000a99ee7f8175ff7f8c05a95e4467747c7b7090ce097ca99714f68e79bccb
exit 0; reads 2558; 17.6 s; end COMPLETE records 19200 standing []
   | CAMPAIGN END COMPLETE; its report 09c963bcea997fe918de7d7f435a82921984abd3880cda1aa678fef2d50d308c
pauses: [(0, 'C1.zero|0|3', 'nonfinite', ['equal-ids'], {'equal-ids': ['C0', 'C1.zero'], 'nonfinite': ['C1.zero']}, ['C0|0|3', 'C1.zero|0|3']), (1, 'C1.none|0|3', 'nonfinite', ['equal-ids'], {'equal-ids': ['Cs', 'C1.none'], 'nonfinite': ['C1.none']}, ['Cs|0|3', 'C1.none|0|3']), (2, 'C10.zero|0|3', 'nonfinite', ['equal-ids'], {'equal-ids': ['C0'], 'nonfinite': ['C10.zero']}, ['C0|0|3', 'C1.zero|0|3', 'C10.zero|0|3'])]
counters: {'equal-ids': 3, 'nonfinite': 3} equal ids: {'differing': 3, 'with_an_earlier_read': 5064}
```

`c0r9`, exit 0, stderr 0 bytes:

```text
faults at {'C0|52|9': 'nan'}
fixed 0
exit 3; reads 3357; 27.4 s; end PAUSE records 3357 standing [0]
   | PAUSE 0 at launch index 3356: nonfinite on C0
   | CAMPAIGN END PAUSE; its report 1e12702fbd540297a0beab780bce641146f0380da54ae02a0cd0c74f7d7531b6
exit 0; reads 15843; 121.2 s; end COMPLETE records 19200 standing []
   | CAMPAIGN END COMPLETE; its report e56e6c251714e6e8738341a31ba70e696f3c85b2907f917dbe4c6e92ff06e791
pauses: [(0, 'C0|52|9', 'nonfinite', [], {'nonfinite': ['C0']}, None)]
counters: {'nonfinite': 1} equal ids: {'differing': 0, 'with_an_earlier_read': 5064}
```

`beside`, exit 0, stderr 0 bytes:

```text
faults at {'C0|0|3': 'moved by 0.5', 'C1.zero|0|3': 'nan'}
fixed 0
exit 3; reads 8642; 69.3 s; end PAUSE records 8642 standing [0]
   | PAUSE 0 at launch index 8641: nonfinite on C1.zero
   | CAMPAIGN END PAUSE; its report 1d65e037f9ce4a66a63ad6a0d2327553c9cea609bf3f8fe005a59e9b844767bf
exit 3; reads 8000; 61.2 s; end PAUSE records 16642 standing [1]
   | PAUSE 1 at launch index 16641: equal-ids on C0, C10.zero
   | CAMPAIGN END PAUSE; its report 3efc7772349090a0c9e58ef665b52f5292b3c9b5f9cc04f4a09fe3af4862218f
exit 0; reads 2558; 22.3 s; end COMPLETE records 19200 standing []
   | CAMPAIGN END COMPLETE; its report 8bdcf7265057e1a2d812cd8c2765e26290692226ace4d0e93bf72daebf7bd46f
pauses: [(0, 'C1.zero|0|3', 'nonfinite', [], {'nonfinite': ['C1.zero']}, None), (1, 'C10.zero|0|3', 'equal-ids', [], {'equal-ids': ['C0', 'C10.zero']}, ['C0|0|3', 'C1.zero|0|3', 'C10.zero|0|3'])]
counters: {'equal-ids': 1, 'nonfinite': 1} equal ids: {'differing': 1, 'with_an_earlier_read': 5064}
```

**What the analyzer reads in them.** The analyzer on the campaigns above, by the two scripts of G-ANL-x's raw, §5.
`branches` shows the ruling's effect. By the files as they were, the three branch reads put differences on C0 and on
Cs, and both states are INDETERMINATE. By the changed files the three branches alone are not usable, and the states
are those of the campaign without a fault. `c0r9` is INDETERMINATE by its own `nonfinite`. In `beside` the difference
stands on C0 and on C10's zero branch, one value each, and the read between them is in neither count.

`read_dress.py` (G-ANL-x's raw, §5):

```text
dress_a: 19,200 records of 2,240 closed units, 1 invocation(s); the report's problems: []; starts held: 1
  states {'CALIBRATION': 'UNCALIBRATED', 'PICKS': 'PICKS-NOT-MOVED'}, contacted 319; TAU/4 row {'CALIBRATION': 'UNCALIBRATED', 'PICKS': 'PICKS-NOT-MOVED'}; words {'value': 'not certified', 'line': 'not certified', 'zero': 'not certified', 'ten': 'not certified', 'picks-value': 'not certified', 'picks-line': 'not certified', 'picks-ten': {'mean': -0.02578125, 'sd': 0.2510123545733108, 'n': 320}}
dress_b: 19,200 records of 2,240 closed units, 4 invocation(s); the report's problems: []; starts held: 1
  states {'CALIBRATION': 'UNCALIBRATED', 'PICKS': 'PICKS-NOT-MOVED'}, contacted 319; TAU/4 row {'CALIBRATION': 'UNCALIBRATED', 'PICKS': 'PICKS-NOT-MOVED'}; words {'value': 'not certified', 'line': 'not certified', 'zero': 'not certified', 'ten': 'not certified', 'picks-value': 'not certified', 'picks-line': 'not certified', 'picks-ten': {'mean': -0.02578125, 'sd': 0.2510123545733108, 'n': 320}}
the driver's places for the campaign and its report are the two where not-run looks: True
the two campaigns give the same figures, secondary DVs with them: True
```

`runner_cases.py` (the same):

```text
branches: COMPLETE, 19,200 records, the report's invocations 4, standing []
     ['UNCALIBRATED', 'PICKS-NOT-MOVED'] contacted 319 invocations 4 after the report 0
     not usable: {'C1.none': ['nonfinite'], 'C1.zero': ['nonfinite'], 'C10.zero': ['nonfinite']} | no number: []
c0r9: COMPLETE, 19,200 records, the report's invocations 2, standing []
     ['INDETERMINATE', 'INDETERMINATE'] contacted 319 invocations 2 after the report 0
     not usable: {'C0': ['nonfinite']} | no number: ['picks-ten', 'picks-value', 'ten', 'value', 'zero']
beside: COMPLETE, 19,200 records, the report's invocations 3, standing []
     ['INDETERMINATE', 'INDETERMINATE'] contacted 319 invocations 3 after the report 0
     not usable: {'C0': ['unequal'], 'C1.zero': ['nonfinite'], 'C10.zero': ['unequal']} | no number: ['picks-ten', 'picks-value', 'ten', 'value', 'zero']
xb7: PAUSE, 13,762 records, the report's invocations 2, standing [0]
     ['UNCALIBRATED', 'PICKS-NOT-MOVED'] contacted 319 invocations 4 after the report 2
     not usable: {'C10': ['incomplete', 'nonfinite', 'paused'], 'C10.zero': ['incomplete']} | no number: ['picks-ten', 'ten']
xb7_snapshot: PAUSE, 13,762 records, the report's invocations 2, standing [0]
     ['UNCALIBRATED', 'PICKS-NOT-MOVED'] contacted 319 invocations 2 after the report 0
     not usable: {'C10': ['incomplete', 'nonfinite', 'paused'], 'C10.zero': ['incomplete']} | no number: ['picks-ten', 'ten']
c10r9: COMPLETE, 19,200 records, the report's invocations 2, standing []
     ['UNCALIBRATED', 'PICKS-NOT-MOVED'] contacted 319 invocations 2 after the report 0
     not usable: {'C10': ['nonfinite']} | no number: ['picks-ten', 'ten']
cap: CAP, 18,000 records, the report's invocations 1, standing []
     ['UNCALIBRATED', 'PICKS-NOT-MOVED'] contacted 319 invocations 1 after the report 0
     not usable: {'C10.zero': ['incomplete']} | no number: []
fid: COMPLETE, 19,200 records, the report's invocations 4, standing []
     ['UNCALIBRATED', 'PICKS-NOT-MOVED'] contacted 319 invocations 4 after the report 0
     not usable: {} | no number: []
fid_snap1: PAUSE, 2,158 records, the report's invocations 1, standing [0]
     NOT-RUN why: pi | pauses: [('fidelity-binomial', [], 2157)]
fid_snap2: PAUSE, 4,613 records, the report's invocations 2, standing [1]
     ['INDETERMINATE', 'INDETERMINATE'] contacted 319 invocations 2 after the report 0
     not usable: {'C0': ['incomplete', 'paused'], 'C1.none': ['incomplete'], 'C1.zero': ['incomplete'], 'C10': ['incomplete'], 'C10.zero': ['incomplete'], 'Cs': ['incomplete']} | no number: ['line', 'picks-line', 'picks-ten', 'picks-value', 'ten', 'value', 'zero']
```

`runner_cases.py` on the first `branches` campaign, both by the files as they were:

```text
branches: COMPLETE, 19,200 records, the report's invocations 4, standing []
     ['INDETERMINATE', 'INDETERMINATE'] contacted 319 invocations 4 after the report 0
     not usable: {'C0': ['unequal'], 'C1.none': ['nonfinite', 'unequal'], 'C1.zero': ['nonfinite'], 'C10.zero': ['nonfinite'], 'Cs': ['unequal']} | no number: ['line', 'picks-line', 'picks-ten', 'picks-value', 'ten', 'value', 'zero']
```

## 7. The mutation passes

Each mutant is one small change of one file's own code, run in place of it; a check that fails, or a crash, kills it.
The tools are `mutate.py` for the package and the driver (the package's raw, §8) and `mutate_anl.py` for the analyzer
(G-ANL-x's raw, §6), as they stand there. One pass, over all eleven files and not the changed lines alone, since the
checks changed too. The checks' own code, in the two files that hold it beside other code, is left out, as before.
Each unchanged file, run through its tool the same way, passes every check; it is not in the counts.

| code | mutants | killed | survived | past the time limit | in the last pass before the change: mutants | survived |
|---|---|---|---|---|---|---|
| schema | 572 | 570 | 2 | 0 | 567 | 2 |
| session | 160 | 160 | 0 | 0 | 160 | 0 |
| render | 104 | 104 | 0 | 0 | 104 | 0 |
| reader | 108 | 107 | 1 | 0 | 108 | 2 |
| fidelity | 46 | 46 | 0 | 0 | 46 | 0 |
| guard | 81 | 78 | 3 | 0 | 81 | 3 |
| records | 196 | 189 | 7 | 0 | 196 | 7 |
| fixed | 123 | 122 | 1 | 0 | 123 | 1 |
| runner | 411 | 405 | 6 | 0 | 407 | 6 |
| driver | 378 | 369 | 9 | 0 | 378 | 9 |
| analyzer | 1,324 | 1,309 | 8 | 7 | 1,309 | 8 |

**Nothing new survives, and one survivor of the last passes is gone:** the one at `reader` line 130, which the
self-test's new check covers (§4). The others are those of the last passes, one for one: the same line of code and the
same change. In the functions that compare and count (`equal_value`, `stands_on` and `Ids.block` in the package;
`value_of`, `stands_on`, `differences` and `cross_problems` in the analyzer) 112 of 115 mutants are killed, and the
three left are on lines that did not change. The seven past the time limit never end, as before: four let a figure
with no session resample without end, three make `main` run the battery from inside the battery.

The package's and the driver's survivors:

| code | line | the line | the change | why it survives |
|---|---|---|---|---|
| schema | 182 | `count[v] = count.get(v, 0) + 1` | a constant one higher | every value's count moves alike, so the comparison of counts is the same |
| schema | 182 | `count[v] = count.get(v, 0) + 1` | a constant one higher | every value's count moves alike, so the comparison of counts is the same |
| reader | 69 | `if x >= 0.0:` | another comparison | at 0 both branches of the logistic give 0.5 |
| guard | 99 | `if r not in out:` | the test always true | a folder listed twice refuses the same paths |
| guard | 152 | `got = [node.name, node.asname or ""]` | one part left out | None is no steering name, as the empty text is none |
| guard | 156 | `got = [node.arg or ""]` | one part left out | None is no steering name, as the empty text is none |
| records | 58 | `while keep < len(data):` | the test always true | the loop then ends at its next test, which finds no newline |
| records | 58 | `while keep < len(data):` | another comparison | the same: at the end of the data there is no newline to find |
| records | 60 | `if nl < 0:` | the test always false | with no newline left the slice does not parse as a record, and the next test ends the loop |
| records | 60 | `if nl < 0:` | another comparison | a newline at position 0 is an empty line, which does not parse: the loop ends there either way |
| records | 60 | `if nl < 0:` | a constant one higher | the same test against 1: a first line of one character at most is no record either |
| records | 177 | `if not self.root.exists():` | the test always false | a store that is not there has no file to read, and loads empty either way |
| records | 245 | `f.flush()` | the call left out | after a truncate nothing is buffered; the sync that follows is what counts, and it is checked |
| fixed | 96 | `if arm == "C" and ri in schema.BRANCH_READS:` | another comparison | the block reads both arms itself: run at Cs's turn instead of C's it counts the same pairs |
| runner | 163 | `super().__init__(event["kind"])` | the call left out | the exception's own message, which nothing reads |
| runner | 247 | `self.invocations = 0` | the assignment left out | a starting value, replaced by the count of the invocation's line before anything reads it |
| runner | 247 | `self.invocations = 0` | a constant one higher | the same |
| runner | 390 | `if at is None or at[0] != rec["unit_id"]:` | the test always true | the replay then builds each read's session from its start: slower, and the same ids |
| runner | 390 | `if at is None or at[0] != rec["unit_id"]:` | a constant one higher | the same: the comparison is then always unequal |
| runner | 476 | `"complete": planned[o] > 0 and obtained[o] == planned[o]}` | a constant one higher | an owner is planned no read or at least eight, so 0 and 1 part the same owners |
| driver | 62 | `if str(REPO) not in sys.path:` | the test always true | the tool puts the repository on the path itself; the line serves the file run as a program, as the runs of §4 and §5 have it |
| driver | 62 | `if str(REPO) not in sys.path:` | the test always false | the same |
| driver | 62 | `if str(REPO) not in sys.path:` | another comparison | the same |
| driver | 63 | `sys.path.insert(0, str(REPO))` | the call left out | the same |
| driver | 63 | `sys.path.insert(0, str(REPO))` | a constant one higher | the same |
| driver | 82 | `DRIVER_CHECKS = 141` | a constant one higher | the declared count: `--selftest` holds it to the checks that ran, and the tool runs the checks alone |
| driver | 158 | `b, f = boot_id.strip(), stat.rsplit(")", 1)[-1].split()` | a constant one higher | the part after the last parenthesis is the same |
| driver | 1403 | `if __name__ == "__main__":` | the test always false | it runs only when the file is run as a program, as the runs of §4 and §5 have it |
| driver | 1404 | `sys.exit(main())` | the call left out | the same |

The analyzer's:

| line | the line | the change | why it survives |
|---|---|---|---|
| 80 | `if str(REPO) not in sys.path:` | the test always true | the checkout's root is then put into the path a second time, in front of itself |
| 81 | `sys.path.insert(0, str(REPO))` | a constant one higher | the root then stands second; run as a script, as every command of record is, the first entry is the script's own folder or Python's own, and neither holds a `valence_core`. Only a program that imports this file from a folder that holds one would see a difference |
| 663 | `names = sorted(p.name for p in cdir.iterdir())` | the sort left out | the order decides only which of two bad names a refusal gives first |
| 743 | `if r["owner"] == r["arm"]:` | the test always true | in the run order an arm's nine reads come before every read of its branches, so the picks that are looked up are the arm's own |
| 933 | `if not (_int(k) and (k == len(lines) or (rep["end_state"] == "PAUSE" and 0 < k < len(lines)` | another comparison | a count equal to the store's is taken by the comparison before it on the same line, so this one never decides there |
| 941 | `if camp.monitors is None:` | the test always true | the monitors are then worked out again from the same records, with the same result |
| 3405 | `if __name__ == "__main__":` | the test always false | only a command line reaches it; the battery loads the analyzer as a module. §4's run is the command's |
| 3406 | `sys.exit(main())` | the call left out | the same |

## 8. The review

The n-build session, which built s's package and reviewed x's package and its analyzer, read the change, read-only, in
a copy of its own, and then, in three more looks, the checks that came of it. **It found nothing wrong in the code:**
the runner and the analyzer agree; a read that is not finite is compared nowhere and named as differing nowhere; no
finite read stops being compared; the digest of the fixed reads does not move; and a store made before the change is
refused, since its identity has no key for the paragraph.

**It found six places that no check pinned,** the last in its second look, each with a mutant in memory that passed
every check as the two listings then stood. Each has a check now:

| | what a wrong change could have done unseen | the check |
|---|---|---|
| 1 | the analyzer's replay leaves a read that is not finite out of a group's `reads` | a report written by hand: two finite reads that differ, and one on their ids between them that is not finite |
| 2 | the analyzer gives a read no value where its re-computation alone is not finite | a report written by hand: a read that differs, its re-computation not finite |
| 3 | VERDICTS' list of differences leaves such a read out of `reads` | that list is the group which the pause names |
| 4 | the report's count of reads with an earlier one leaves such reads out | the count, held to the reads and the sets of ids |
| 5 | an output of the analyzer no longer names the seat's raws | each of the four outputs names the proposal, the two raws and the analyzer by path and sha256 |
| 6 | the count of 4 leaves out a finite read whose only earlier reads on its ids are not finite | one such read on each side: a stage of 13 sessions, and a report written by hand |

**Its last two looks found two places where a check held without its fault:** had the read in question been finite
after all, the check would still have passed. Code then undid, in memory, the places in the two listings where a
record or a stand-in's read is made not finite, all together and then one at a time, and found four more of this kind,
all in the battery. The checks now ask as well that those reads are not finite. Undone again, each of the 36 places
makes a check fail.

The session also asked for XB2 to say in words what §3 says, and for the lists' docstrings to say of a read that it
ran on its ids, since B §1 gives "made on those ids" a meaning of its own. None of this touches a line that runs in a
campaign or an analysis: it is checks and docstrings. Every run of this raw on the changed files is from after it.

**The wrong changes, on file.** Code made them once more for this raw, on the files as they now are: seven on the
analyzer's side, with place 5 twice, once for each of the seat's raws, and four on the package's, where it does the
same work. Each makes a check fail that is there for its place. Place 0 is the unchanged file, which passes every
check.

The script, sha256 `611e6c9e7fc35f53783de49eedc8f27693ebad858cbda47ddf5868195630d6ce`, run as `<venv>/bin/python -B
six_mut.py <an empty folder>` at the repository's root, exit 0, stderr 0 bytes:

```python
"""The six places of the review, each wrong change made in memory on the files as they now are, one process each: the checks that
fail. Run from the repository's root; argument: an empty folder for the self-test's files. A change has to be found once in its file."""
import contextlib, io, subprocess, sys, tempfile, types
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO, TMP = Path.cwd(), sys.argv[1]
AN, RU, SC = "scripts/x_analyze.py", "valence_core/x/runner.py", "valence_core/x/schema.py"
FIDELITY = ' or (rec.get("fidelity") is not None and not rec["fidelity"]["finite"])'
CHANGES = [  # place, file, as it stands, the wrong change; place 0 is the unchanged file
    ("0", AN, "def value_of(", "def value_of("),
    ("0", RU, "class Ids:", "class Ids:"),
    ("1", AN, '"reads": [x[0] for x in same],', '"reads": [x[0] for x in same if x[2] is not None],'),
    ("1", RU, '"reads": [r["read_id"] for r in rs],', '"reads": [r["read_id"] for r in rs if r["finite"]],'),
    ("2", AN, 'allow_nan=False) if rec["finite"] else None', f'allow_nan=False) if not (not rec["finite"]{FIDELITY}) else None'),
    ("2", SC, 'if not rec["finite"]:\n        return None', f'if not rec["finite"]{FIDELITY}:\n        return None'),
    ("3", AN, '"reads": [r["read_id"] for r in rs],', '"reads": [r["read_id"] for r in rs if r["finite"]],'),
    ("4", AN, 'sum(r["equal_ids"]["earlier"] != [] for r in recs)', 'sum(r["finite"] and r["equal_ids"]["earlier"] != [] for r in recs)'),
    ("4", RU, 'sum(bool(r["equal_ids"]["earlier"]) for r in self.records)',
     'sum(r["finite"] and bool(r["equal_ids"]["earlier"]) for r in self.records)'),
    ("5", AN, '            "paragraph": {"path": PARAGRAPH_REL, "sha256": PARAGRAPH_SHA256},\n            "analyzer"', '            "analyzer"'),
    ("5", AN, '            "texts": {"path": TEXTS_REL, "sha256": TEXTS_SHA256},\n            "paragraph"', '            "paragraph"'),
    ("6", AN, 'sum(r["equal_ids"]["earlier"] != [] for r in recs)',
     '(lambda ok: sum(any(ok[x] for x in r["equal_ids"]["earlier"]) for r in recs))({r["read_id"]: r["finite"] for r in recs})'),
    ("6", RU, 'sum(bool(r["equal_ids"]["earlier"]) for r in self.records)',
     'sum(any(self.by_id[x]["finite"] for x in r["equal_ids"]["earlier"]) for r in self.records)'),
]


def one(k: int) -> None:
    _place, rel, old, new = CHANGES[k]
    sys.path.insert(0, str(REPO))
    text = (REPO / rel).read_text(encoding="utf-8")
    assert text.count(old) == 1, text.count(old)
    import valence_core.x
    name = "__xa__" if rel == AN else rel[:-3].replace("/", ".")
    mod = types.ModuleType(name)
    mod.__file__, mod.__package__ = str(REPO / rel), name.rpartition(".")[0]
    sys.modules[name] = mod
    exec(compile(text.replace(old, new), str(REPO / rel), "exec"), mod.__dict__)
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        if rel == AN:
            mod.battery()
            said = [x.strip().replace("[", "", 1).replace("]", "", 1) for x in out.getvalue().split("\n") if x.strip().startswith(("[PASS]", "[FAIL]"))]
        else:
            setattr(valence_core.x, name.rpartition(".")[2], mod)
            from valence_core.x import selftest
            said = selftest.run(tempfile.mkdtemp(dir=TMP))[2]
    failed = [x for x in said if x.startswith("FAIL")]
    print(f"{len(said) - len(failed)} of {len(said)} checks pass")
    for x in failed:
        print("    " + x.split(" -- ")[0][:230])


if len(sys.argv) > 2:
    one(int(sys.argv[2]))
else:
    def go(k): return subprocess.run([sys.executable, "-B", __file__, TMP, str(k)], capture_output=True, text=True)
    with ThreadPoolExecutor(6) as ex:
        for (place, rel, _o, _n), r in zip(CHANGES, ex.map(go, range(len(CHANGES)))):
            print(f"place {place}, {rel}: {r.stdout.strip() or 'stopped: ' + r.stderr.strip().splitlines()[-1]}")
```

Its output:

```text
place 0, scripts/x_analyze.py: 149 of 149 checks pass
place 0, valence_core/x/runner.py: 569 of 569 checks pass
place 1, scripts/x_analyze.py: 148 of 149 checks pass
    FAIL the report of two reads that differ, and between them one on their ids that is not finite: written by hand, it is the records' ["the pauses are not the monitors' over the records"]
place 1, valence_core/x/runner.py: 567 of 569 checks pass
    FAIL no value: between two finite reads that differ: its own pause is nonfinite alone, and the difference that the later of the two makes stands on those two
    FAIL no value: whichever of the seven reads on one set of ids is not finite, the later ones name it among the earlier and do not differ from it
place 2, scripts/x_analyze.py: 148 of 149 checks pass
    FAIL the report of a read that differs, its re-computation not finite: written by hand, it is the records' ["the pauses are not the monitors' over the records"]
place 2, valence_core/x/schema.py: 568 of 569 checks pass
    FAIL pauses: a finite read that differs on its ids, its re-computation not finite, fires each kind in the kinds' order, and the difference stands on both owners
place 3, scripts/x_analyze.py: 148 of 149 checks pass
    FAIL the difference that VERDICTS lists is the group that its pause names, the read that is not finite among its reads, and its owner not among those on whom it stands
place 4, scripts/x_analyze.py: 133 of 139 checks pass
    FAIL the report of a read that is not finite on the ids of an earlier one: written by hand, it is the records' ["equal_ids is not the records'"]
    FAIL the report of two reads that differ, and between them one on their ids that is not finite: written by hand, it is the records' ["equal_ids is not the records'"]
    FAIL whole: the group raised "AnlRefusal: REFUSED: the report is not the campaign's on disk: equal_ids is not the records' (1 in all) (run_verdicts:1280)"
    FAIL short: the group raised "AnlRefusal: REFUSED: the report is not the campaign's on disk: equal_ids is not the records' (1 in all) (run_verdicts:1280)"
    FAIL each of the 58 things that the battery must reach was reached, and nothing else named (['run:commands', 'run:not-finite', 'run:refused', 'run:stopped'], [])
    FAIL 139 checks were made, as many as there are (149)
place 4, valence_core/x/runner.py: 568 of 569 checks pass
    FAIL no value: the report counts each read that has an earlier one on its ids, finite or not, and the one that differs
place 5, scripts/x_analyze.py: 148 of 149 checks pass
    FAIL each of the four outputs names, by path and sha256, the proposal, the seat's raw with the two texts, its raw with text 1's paragraph, and the analyzer ['x-ganl-v1', 'x-not-run-out-v1', 'x-verdicts-v1', 'x-secondary-v1']
place 5, scripts/x_analyze.py: 148 of 149 checks pass
    FAIL each of the four outputs names, by path and sha256, the proposal, the seat's raw with the two texts, its raw with text 1's paragraph, and the analyzer ['x-ganl-v1', 'x-not-run-out-v1', 'x-verdicts-v1', 'x-secondary-v1']
place 6, scripts/x_analyze.py: 148 of 149 checks pass
    FAIL the report of a read whose one earlier read on its ids is not finite: written by hand, it is the records' ["equal_ids is not the records'"]
place 6, valence_core/x/runner.py: 568 of 569 checks pass
    FAIL no value: and a finite read whose one earlier read there is not finite, though it is compared with none
```

## 9. The values-check: what its subagent was handed, and what it found

One subagent of a type that cannot edit files, its model Opus, started by another Code session, whose live context
held no message typed by the PI. It was handed the brief, less its last newline (the file's sha256 is
`f1e04afa404a9beb6f4c11d7572fcc1e050196617bcda10be06b5a899a1306cc`), and of the app's own: one line recorded in that
session, its author not established, that Claude "was answered or interrupted"; a reminder on how to hand its report
back; the date and its model's name; the working folders, the shared notes folder among them; the lists of tools and
skills, and the connectors' instructions. Its context ran out once. It then went on from its own summary, and the app
handed it a note for sessions that other sessions start, which says to read sibling notes where the first message
names a notes folder; it did not open that folder. No typed message of the PI's, no memory index, no CLAUDE.md, no git
status. The brief names the closed places. None of its 144 commands and reads opens one; four name the two closed
folders, each time to leave them out of a git listing. One `git diff --stat`, of `955c1af` and `38a6aa4`, was called
without leaving them out; between those two commits RESULTS.md and five raws changed, and nothing else. It wrote no
file.

It read the entry's draft, this raw without this section and without §8's script, the self-test's listing, the five
changed files, the outputs behind §4 to §8 and the committed files that they name. Its count: 244 statements, 56 in
the entry and 188 in the raw, of which 237 hold, none fails, and 7 hold in part or can be read two ways. Another 23 it
could not check from the files.

- **Held in part, each put right:** (1) The entry's headline and this raw's title had the paragraph "in the driver"
  too; the driver's one change is the identity's key. (2) The entry had B's words "No plan, key, line, figure or
  sentence moves" without quotation marks, where they could be read of the files, and the identity gains a key; it now
  says which things do not change. (3) The entry had each of the three branch reads share its ids with C0 or Cs
  "alone", and the two zero branches' share theirs with each other too. (4) The entry's "whole" left unsaid that the
  passes leave out the checks' own code, and its "first two" did not say which. (5), two statements: the wrong changes
  of §8 stood on no file; the script and its output there are new. (6) §2 did not name `fixed.py` among the callers,
  and had functions follow "with no change of their own" of which two have a new docstring.
- **Left out by the raw, and added:** the harder case of the PI's stop in the battery (§4).
- **Could not be checked:** that nothing ran on a model, the pod or the volume, whose the window was, and that there
  are no departures; the steps that come later; what the review read, where and how often, what it asked for, and who
  found which place; the run that undid all the places together; that every run came after the last change of its
  files, for which only the files' dates speak; and which bytes of the earlier raws' tools made the runs. On the last,
  Code has looked: each tool's file is at the sha256 that its raw prints.
- **Made again by the check, with code of its own or in memory:** every sha256 and line count of the five files,
  before and after; the package's and the closure's; §2's diff, hunk for hunk; the seat's rows, and every way to give
  one to seven reads a value or none (2,223,277), against the package's functions and the analyzer's; the 11 cases on
  a whole campaign's records; the comparison of the six campaigns; the counts of every pass, the survivors against the
  earlier raws' tables, and that no survivor stands on a changed line; the 36 places; the new and the gone lines of
  both listings; each quotation, word for word; and B §1 sentence by sentence against the code.

After the check the texts changed as above, and §8's script ran with its output. The five files, the listing and the
runs are what it read.
