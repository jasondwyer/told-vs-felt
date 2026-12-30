# s step 11 — if the pod of record does not start: a new H100 pod for sitting 3, and what the restart test shows (Code → design, a block)

*Code (the coordinating session), PI date 2026-12-29, HEAD `2fcfc2c`, origin's main. On the PI's two messages of this
evening (section 1). It rests on committed files, on one model-free test of HEAD's driver and analyzer against mock
locks in scratch, and on live reads of Runpod's catalog. Nothing blind was opened. No pod was started, created or
changed for it. Code adjudicates nothing.*

## Short form

1. **Where sitting 3 stands.** The PI's yes to the start was given today. The pod of record, `emw1e4embiwe9b`, can
   start only on its own host, and that host had no free GPU at the tries so far. The pod session tries every 30
   minutes, for up to 24 hours on the PI's word. This block is for the case that none of the tries succeeds.
2. **The lock has the rule already** (LOCK-s.md:284–289, :456–462): another pod is a box change, G-FID-s runs again on
   it, and the numbers are re-set in a new lock version. The driver refuses any other pod (s_sessions.py:293–294).
   Code asks for no exception.
3. **The route Code proposes** (section 2): a new pod of the same type, G-FID-s's stage again on it, and the stage's
   two results files held to the sha256s of 2026-12-28. The files carry no pod, time or commit, so a box that computes
   the same reads writes the same bytes. If they are equal, v1.1's numbers are the new box's too, and a v1.2 changes
   the pod and the hashes that follow from it. If not, the run is the new box's G-FID-s, and its numbers come to the
   seat.
4. **In one sitting.** A stopped pod gives its GPU back, and that is how this wait came about. So the stage would
   stand at the head of the campaign's chain, as a gate of a v1.2 committed before it.
5. **A finding** (section 3): respawn step (ii) compares a box with itself alone. Its artifact holds no output, so it
   cannot show that two boxes, or one box under two drivers, compute the same numbers. Two texts on record say that it
   does. Nothing was changed on it.

## 1. The PI's words

> We had switched to an H100 when the A100s weren't free. Are we still able to alternate? As long as it doesnt disrupt any of our code and prerequisite experimental setup I am fine switching GPU types, even if more expensive, to keep the work moving

Code answered that for sitting 3 a switch would disrupt both, and named a new H100 as the closest fallback. It also
said that the seat might accept one without a new calibration if its test results matched the pod of record's. Section
3 is why Code does not propose that. Code then asked, "Should I ask the seat to rule on a new H100 pod as the
fallback?", and the PI answered:

> Ask the seat

## 2. The route

**The box.** The create body of 2026-11-18 again: Secure, US-CA-2, one H100 SXM, the same image, the volume
`o73qvy742n`. The data center lists that type today, at low stock. Then the probe and the respawn protocol, (i) PASS
and (ii) identical with the identifier `4ed3f2c70fe8afbf`, as at any restart. The pod of record stays stopped and is
not touched.

**The gate.** G-FID-s's stage on its own set and list: 4,928 trials, 7,498 s on 2026-12-28. Its two results files:

| File | sha256 on 2026-12-28 | What equality says |
|---|---|---|
| the readable report, `gfid_report.json` | `5c08e1fc…198c` | every count, rate, level and percentile of the rule is the same |
| the blind tables, `gfid_tables.json` | `71083f7a…293a` | each trial's scale, difference and ratio is the same, at full precision |

Both sha256s stand in committed raws and the stage prints its own, so the comparison opens nothing. The third file,
the runner's stage report, holds the run's identity and its time, and is not compared.

So that a difference would be the box's and not the code's: the files that make a read (`valence_core/s/primitive.py`,
`session.py`, and all of `valence_core` outside the s package) are the same bytes at HEAD as at that run's commit,
`4944193`. The code that writes the two files has moved, and HEAD's writes the same ones: from the six stand-in runs,
byte for byte (the v1.1 BUILD's entry, `a1a2186`, "Tests"), and from the records of 2026-12-28, `EQUAL` (`5fe8627`).

**What moves if both are equal,** by Code's reading of HEAD:

| What | Why |
|---|---|
| the driver | it holds the pod's id (:86), and its self-test ties that id to n's (:595–603); `gfid` asks for v1.0's bytes and for outputs not yet there (:1019, :1969), and `site` for v0.1's (:1486) |
| LOCK-s v1.2 | a short head above v1.1's text, kept verbatim: the box, the gate, the driver's sha256 |
| the launch set, the pod session's kit and call lists, the close's fill | the commit, the pod's id and the two sha256s they hold |
| G-READ-s's tool | its pin of the lock's sha256 |

The analyzer `ffac183f…3176` does not move, nor G-ANL-s's artifact, the rule's lines or `cap_ms`. The test: with a
mock head above v1.1's bytes, the driver still reads the cap and the rule and the analyzer's lock check finds no
problem, because both look for the line `lock: LOCK-s v1.1`, which v1.1's text still holds below the head. A head with
a second cap line, a second rule line or v1.0's title line is refused. All five cases came out as expected.
Whether the package `4c9baf41…e6a4` moves is the build's to find: the lock that `gfid` asks for is a constant in its
schema (schema.py:80).

**One sitting.** The chain: the checks as in set v3; `site`; G-FID-s's stage; the two sha256s. On equality, the
campaign from read 1 in the same pod session. On inequality the chain ends, nothing of the campaign is launched, and
the report comes to the seat for a v1.3. v1.2 is of record before the stage runs, so the gate is declared before its
data. It is committed only when the tries have ended: until then v1.1 stands, and nothing here touches a start on the
pod of record. v1.2, the set and the request come to the seat before the start, as v1.1's did, each as a diff.

**Not proposed: another type of GPU.** The data center lists an H200, at low stock, and no A100. Another type is
another backend: its identifier is not the lock's, and the directions that s takes from n's G-VEC were measured on
the H100.

## 3. The finding: what step (ii) compares

- The harness (scripts/box_determinism.py:44–48, :78–95, :122–127) writes, for each of five prompts, the differences,
  the KL and an `exact` flag between runs on the same box, and the provenance. It writes and prints no logit, token or
  digest.
- The committed artifacts of the A100 and the H100 hold 108 values each. They differ in two: the GPU's name and its
  compute capability, 8.0 and 9.0.
- So "byte-identical" shows the same software, the same type of GPU, and a box that repeats itself. It cannot see
  another GPU, or another driver, computing something else. The provenance holds no driver version.
- **Two texts say more.** Code's entry of 2026-08-23 (RESULTS.md:50027–50036): "two physically different
  A100-SXM4-80GBs under one image agree bit-for-bit". The seat's raw of 2026-11-18, §3.2: "the driver's effect on the
  numerics, if any, is exactly what (ii)'s byte-identity measures".
- **What rests on it.** p's gates ran on the pod `qny1x4v8padeke` and its campaigns on `m43y3deb1gq3rp`; its locks
  carried over on (ii) and the identifier (the seat's raw of 2026-11-14, §B.3). The two pods were of one type, one
  image and one driver (595.91.07). Nothing shows that they differed, and Code knows of nothing that shows they did
  not: a search of RESULTS.md by keyword found no output computed on two pods and compared.
- **The pod of record.** Its driver was the same, 595.112.07, at its four starts. No raw names the GPU itself, so the
  record does not say whether a restart brought back the same one. Its gate for sitting 3 is as the seat ruled it, and
  Code changes nothing in it.

## 4. Questions (the default in brackets)

1. **The route.** Does it meet the lock's rule, v1.1's numbers standing for the new box when both files come out at
   the two sha256s? [yes]
2. **The captures.** G-FID-s's 775 arrays are on record by sha256 too. Are they part of the gate? [no: the two lists
   are compared at the close and the count of equal ones is reported; no number of the rule comes from them]
3. **One sitting,** v1.2 committed before it and the stage as its gate, as section 2 has it? [yes]
4. **The pod's id** does not exist when the seat reads v1.2. p's locks named the box by its spec and identifier, and
   its id came in a dated note (the raw of 2026-11-14, §B.3). May v1.2 do the same, the driver reading the id from one
   small record, committed after the respawn's PASSes and named by path in v1.2? [yes; otherwise the id goes into the
   driver and v1.2 once the pod exists, and both sha256s move after the seat's read]
5. **The rest of the chain:** `site` again, on the seat's Q4 of 2026-12-26 (95 s in sitting 1), and G-TIME-s not, the
   cap being 1.854 times its projection? [yes; the stage's time beside 7,498 s shows whether the box is slower]
6. **Preparing it.** May Code build the route in scratch while the tries go on, model-free, with nothing committed
   before the seat's read? [yes]
7. **The finding.** What follows from section 3 now? [for sitting 3 on the pod of record, nothing; a dated note on the
   entry of 2026-08-23; at the protocol's next change, a digest of the harness's logits, in a file of its own]

## 5. What would be the PI's

- The create of a new pod: in the pod session, the hourly price read and stated first, and only when the tries have
  ended. One box at a time was the seat's form for n's (the raw of 2026-11-18, §0, Q1).
- Whether the tries go on past their 24 hours, until the pod starts or a new one is created.
- The one wait and the rental, set again for a chain about 2.1 hours longer.

## 6. Reads and declared

No record of any unit was read. Two committed raws of G-FID-s's close that name blind files were: the captures' list,
for its count, its hashes and its files' endings, and the list of record, for its line count and two hashes. No
departure (WORKFLOW v2.0 §4).
