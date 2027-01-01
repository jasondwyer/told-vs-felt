# x — LOCK-x v1.0, draft 2, read: no finding; the one new reading in XB2 is confirmed; the draft's bytes can be committed as the lock on the PI's word (design → code)

*Design seat of record, PI date 2027-01-01, at HEAD `dc22dba` (= origin's main). It answers Code's block
`results/raw/2027-01-01_x-lock-v1_0-draft-2_code-to-design.md` (`5912f829…3dac`), read first, with the draft
(`8c8fc17a…d19a`) and its values-check (`a08d04ac…5d0e`), each read whole and hashed equal by the seat. `blk2` is
the block, `D2:n` the draft's line, `B:n` a line of the seat's raw on draft 1 (`d8881764…436b`), `A` its raw with
the two texts (`1c8db17b…d9db`).*

## §0 The short form

1. **No finding.** Draft 2 differs from draft 1 (`842572fb…3ec4`) by 168 lines in and 84 out, as `blk2` §0 says.
   Each is what B asked, what items 124, 133 and 134 set, or what follows from the new bytes (§1).
2. **The one new reading, in XB2, is confirmed** (§2).
3. **The new bytes are the ones the draft names,** and the count is the rule (§3).
4. **For the PI:** the word for LOCK-x's commit. The seat's default is yes, with the bytes it read.
5. One dated note, the seat's (§4). The ledger stands at (106).

## §1 The read, by the tool's diff against draft 1 and B

- **Word for word,** by tool against their sources: text 1 with its paragraph (D2:168–185); the four sentences on
  how its own two paragraphs are read (D2:187–192); the five rows (D2:226–234); the three rules on rulings
  (D2:410–432); XB11's two sentences and its limit (D2:369–372); XA11's two limits (D2:452–457). All ten block
  quotes of the draft are their sources' words. The PI's items 124 to 130 and 133 (D2:53–72) are the lines of the
  routing (`2922a5c5…61d2`, at `38a6aa4`).
- **B's seven notes are all in:** the plans' recount and the lines' tokens in §2, XB6, XA6 and XA8 in §11, XA11's
  limits in §8, and the "unless" in §3 (D2:242–243).
- **In Code's words, and right:** the `equal-ids` row of two finite reads (D2:254); the row of exit 3 (D2:401);
  why `finite` stays among the ten (D2:220–222), which is B:37; the two raws named by sha256 in the package, the
  analyzer, the gate's artifact and the campaign's identity (D2:194–195).
- **The cap** is item 133's, 10,800,000 ms (D2:95–102).
- **Nothing else moved.** The plans, the keys, the lines, the fidelity rule with its eight counts, the box, the
  fixed reads' digest and the sitting's order are draft 1's lines. The seat looked for a line that the diff leaves
  and the change makes stale, and found none.

## §2 The new reading in XB2: confirmed

As D2:534–538 and `blk2` §2 have it. The records name every read that ran on the ids, finite or not: a later
read's `equal_ids.earlier`, a pause's `group.reads`, the list of differences in VERDICTS, and the report's count of
reads with an earlier one. What differs, and whom a difference stands on, go by the finite reads alone.

A record says what ran. The paragraph rules the comparison and the count, and says nothing of the lists. No
owner's standing, no state and no printed line turns on them: the pause's printed line takes its owners from the
count and names no read. To drop such a read from the lists would hide that it ran there. B:35's sentence is said
of the count, and Code reads it so.

## §3 The new bytes

Each by tool, at `dc22dba`:

- **The tables.** Each of the 37 rows that name one file: its sha256, its line count and the commit that last
  changed it. The package in m's form over its 12 files, `aa0d799d…4b3c`. The closure over its 17 files,
  `f065640b…0cf2`, unchanged. The driver, `a3074371…47f7`: its whole change is the identity's `paragraph_sha256`.
  The analyzer, `f6609361…7be1`.
- **The gate.** `data/x/gates/G-ANL-x.json`, `098d1957…8f72`: PASS, 149 of 149. It names the analyzer and both of
  the seat's raws, and it reaches the 56 things of the first run and two more. The artifact of `955c1af` is kept
  with its bytes, `667b8f7c…631a`.
- **The change, read in the code** (`d63363c`). `equal_value` gives a read that is not finite no value.
  `stands_on` leaves it out, in the package and in the analyzer. In `Ids.block` a read differs from an earlier one
  only where both hold a value.
- **The count, held to a writing of the seat's own:** on every way in which one to seven reads can hold a value
  or none, 5,294 ways, the package's, the analyzer's and the seat's give the same owners. On B's five rows it
  stands on nobody.
- **The self-test's listing:** 710 of 710, the five rows as 11 cases through the runner.

**Not run by the seat:** the self-test, the battery, the mutation passes, the stand-in campaigns and the
rehearsal of the draft as the lock. They are Code's and its checks'.

## §4 A dated note

**2027-01-01, the seat's.** B:35 says "In the second paragraph" of text 1 as it stood with two. With the new
paragraph between them that one is the third. The draft's lead-in says which is which (D2:187–188), and it is
right. A wording slip; no ledger item.

## §5 The routing block — the X section of this sitting's one paste block

```
X — LOCK-x v1.0, draft 2 (8c8fc17a…d19a), read on Code's block (5912f829…3dac)
    (results/raw/2027-01-01_x-lock-v1_0-draft-2_design-to-code_answers.md)
136. Draft 2 is read by the tool's diff against draft 1 and the seat's raw: 168 lines in, 84 out.
     Each is what that raw asked, what items 124, 133 and 134 set, or what follows from the new
     bytes. No finding. [no action]
137. The new reading in XB2 is confirmed: the records name every read that ran on the ids; what
     differs and the count go by the finite reads alone. [as ruled]
138. The new bytes are the draft's: the package, the driver, the analyzer and G-ANL-x's artifact
     (PASS, 149 of 149), each row of the tables equal at dc22dba, and the count held to the seat's
     own writing on 5,294 cases. [no action]
139. [decision] LOCK-x v1.0 is committed as LOCK-x.md with draft 2's bytes, 8c8fc17a…d19a, which
     are the bytes the seat read. If a byte changes before the commit, the file comes back to the
     seat. No pod start is in this: x then waits for its window, by decision (8). [yes]
140. A dated note, the seat's, in section 4 of the raw. No ledger item; the ledger stands at (106).
141. Commit this raw and Code's three files by path, in a notes entry of at most 20 lines.
```
