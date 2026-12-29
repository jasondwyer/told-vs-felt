# s step 12 — G-READ-s's tool: readings found while building, addition 1 (Code → design)

*n-build (Code), PI date 2026-12-29, HEAD `01c8b14`. An addition to the block placed untracked as
`results/raw/2026-12-29_s-gread-tool-readings_code-to-design.md` (`84de6a9d…7755`), whose §6 has it: "A reading
found while building comes as a short addition to this block, before the commit." It edits nothing there and
numbers on from its R14. Built in scratch on stand-ins, model-free; nothing of the campaign, of v1.0's archive or of
G-FID-s opened or hashed, and nothing read from the box. Listed, by name alone: two `git ls-files`, neither over a
blind path, printed names of committed raws, among them ten of v1.0's campaign close (2026-12-24) and Code's blocks
on G-FID-s; none of those was opened. Each reading is the tool as it stands, its default in brackets, the seat's to
strike; Code adjudicates nothing.*

## Readings

- **R15. Rows held to their records** (R4, R5) [before any fit, every capture record's row of A's and R_A's is held
  to its record's `sha16` in each of its direction's 31 arrays, the rows of an arm or a direction with no AUC (R2)
  among them; finiteness is held on the rows the contrasts use alone]. R5 names the rows a contrast uses and R4 the
  left-out pairs' rows; an arm or a direction under two sessions is the remainder. A row off its record there
  refuses the run, as the runner's reader refuses any record's (records.py:355).
- **R16. Each array read twice** (R5) [opened whole before any fit: its sha256 against the captures' list, then
  float32, (capacity, 5,120) and C order, and R15's rows; then mapped again at its fits, its form held again and
  each row the contrast uses copied out and held again to its `sha16`. An array absent or a row changed at that
  second read stops the run with nothing written, by R19's words]. C order is the tool's own: records.py's `_open`
  holds the dtype and the shape.
- **R17. What stands for a name** (R11) [a store file prints as its line on the list of record ("[the list of
  record's line 9]"), an array as its line on the captures' list ("[the captures' list's line 194]"), in the tool's
  own lines and in the refusals of `load_campaign` and of the analyzer, whose texts begin with a file's name; any
  other name of a store file's form as "[a store file]", the store folder's quoted name as "[the store]", an
  absolute path as "[a path]"; the warnings line that GR11 prints after the end line takes the same replacements].
  The self-test asserts it on eleven of `load_campaign`'s fourteen name-bearing refusals; the three it leaves are
  `units.jsonl`'s other three, the same name through the same replacement. A line number names its file only through
  the committed list.
- **R18. A record named in a refusal** (R14) [a schema error over a record prints as the analyzer's `_err_where`
  gives it, the text before the error's first ": ", which `check_record` builds as "record <read_id>": the read by
  arm, direction, session, read and kind ("SchemaError at record A|valence|0|1|shadow"), with no field and no
  value]. Or "SchemaError at a record": a change in one place.
- **R19. REFUSED and FAILED** (R7, R9, R12) [REFUSED for a refusal of the tool's or the analyzer's until the primary
  fits begin, the repeat check's fits included (R9: "else a refusal"); FAILED for a refusal after that, and for any
  other error at any point, printed by its type alone (a schema error by its field path, a file-system error by its
  strerror). The module table is held again after the repeat check (REFUSED) and before the write (FAILED). Exit 1
  either way, no artifact]. G-READ-n split by kind alone: a refusal REFUSED wherever it came, any other error FAILED.
- **R20. Links, and `S3_STAGE`** (R5) [each of the two lists and each store file is refused when it is a link, and
  the store when a link leads to its folder, as the staging folder and the arrays are. "As set v3's placement takes
  it" is read as the placement's own check: `S3_STAGE` set, absolute and its own physical path (no link in it, no
  trailing slash, no `.` or `..`); a link on the way from it to the arrays' folder is refused].
- **R21. What the tool removes** (R6, R7) [only a file it made, on a failure: the temporary before its rename, or
  the artifact when the folder's fsync or the read-back fails, so that no artifact is left; a file at either path
  that it did not make stays as it was. G-READ-n's form (GR9)]. Noted for the PI's hold on deletions, which stands
  today; if it stands at the window, the other form leaves the file and names it in the FAILED line.
