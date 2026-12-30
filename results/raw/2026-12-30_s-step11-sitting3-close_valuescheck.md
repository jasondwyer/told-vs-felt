VALUES-CHECK of the close's entry, s step 11, sitting 3 (entry as filled, sha256 4c5a2cc2…fabe, 126 lines). Read-only; nothing written, run on a model or sent.

(1) CHECKED: 304 claims (my own tally, line by line); FINDINGS: 9 (1 wrong, 3 loose, 5 cosmetic).
No figure, sha256, commit, line count, byte count, exit code or quotation in the entry is wrong. All 46 sha256 and commit tokens match a source.

(2) FINDINGS

1. Lines 14-19. WRONG.
   Words: "The pod session's laptop work (...), by sha256, none of it committed: ... launch set v3, filled at the box's commit by its one command (`SHA256SUMS` `3280e253…bc92`), its eight files in the pod session's copy each at its pin".
   Source: launch set v3 is committed. HEAD holds its eight files, its SHA256SUMS and n-build's seal as `results/raw/2026-12-29_s-s11-set-v3_*`, all added at `01c8b14`. I hashed each at HEAD: all at their pins. It is also n-build's set, not the pod session's work. The other five items (seal, table, bundle, both call lists) are in no commit: their blob ids are absent from the repository.
   Replacement (full sha256s as they stand in the entry): "**The pod session's laptop work** (model-free, no window; WORKFLOW v2.0 section 5), by sha256, none of it committed: kit s11 v3's seal `[as it stands]` (40 lines); the sitting's table `[as it stands]` (39 lines, each OK before the start); the bundle `[as it stands]` (2,751,529 bytes); the call list `[as it stands]` (185 lines) and its filled copy `[as it stands]` (187 lines). Launch set v3, n-build's, filled at the box's commit by its one command, is committed at `01c8b14` (`results/raw/2026-12-29_s-s11-set-v3_*`; `SHA256SUMS` `3280e253…bc92`); its eight files in the pod session's copy were each at their pins."

2. Line 17. LOOSE.
   Words: "(39 lines, each OK at the fill)".
   Source: the table was checked at the call list's B2, "The last look before the start, each line OK" (console: 39 OK, exit 0). The restart record, lines 26-27, has "39 lines, each OK by shasum -c before the start".
   Replacement: "(39 lines, each OK before the start)" (already in 1's text).

3. Lines 58-59. LOOSE.
   Words: "28,800 per-call lines, each in the masked form `rel/TAU <blind> ms`, over launch indices 0 to 51,839, each once (the report's 51,840 records)".
   Source: campaign.log's 28,800 lines print 28,800 indices, the last 51,838. 5,760 lines are of one read. 23,040 are of a pair (21,760 shadow+steered, 1,280 check pairs) and print only the first of two indices. Counted that way they cover 0 to 51,839, each once. A reader of the raw alone finds 28,800 indices, not 51,840.
   Replacement: "28,800 per-call lines, each in the masked form `rel/TAU <blind> ms`: 5,760 of one read and 23,040 of a pair, which prints the first of its two indices; together they cover launch indices 0 to 51,839, each once (the report's 51,840 records)".

4. Lines 69-71. LOOSE (an omission).
   Words: "cross-process 0 equal and 0 unequal; 0 standing pauses; 0 set aside".
   Source: the report has binomial_state.evaluations 31 and fires 0, six counters each 0, and pauses empty. Sitting 2's close gave "the binomial monitor's 1 evaluation and 1 fire". Here a stranger cannot tell that the monitor ran, or that no pause was raised and cleared.
   Replacement: "cross-process 0 equal and 0 unequal; the binomial monitor's 31 evaluations and 0 fires; the six counters each 0; no pause raised, 0 standing; 0 set aside".

5. Line 88. COSMETIC.
   Words: "(v2:82, "raws and checkpoints committed before the pod stops", which LOCK-s v1.1 section 8 takes over)".
   Source: the quotation is exact, but "v2:82" is LOCK-s's short form for PROPOSAL-s v0.2, line 82. Elsewhere in this entry "v2" is launch set v2.
   Replacement: "(PROPOSAL-s v0.2, line 82, "raws and checkpoints committed before the pod stops", which LOCK-s v1.1 section 8 takes over)".

6. Lines 42 and 79. COSMETIC.
   Words: "flag 8's screen"; "flag 8's two counts".
   Source: beside "set v2's flag 5" (line 22) this reads as set v2's flag 8, which is G-READ-s's admits and the VERDICTS' three (set v2's note, section 14, item 8). The screen is W3's flag 8 (LOCK-s v1.0 section 7), as sitting 2's entry wrote it.
   Replacement: "the screen of W3's flag 8" (line 42); "W3's flag 8's two counts" (line 79).

7. Line 45. COSMETIC.
   Words: "`hashes` exit 0 in 1 s, equal to the window's".
   Source: these are the wrapper's printed words, kept from set v2. For v3 no window made the file: it is the package's hashes raw at the lock's commit (set v3's note, sections 1 and 2).
   Replacement: "`hashes` exit 0 in 1 s, equal to the set's `chain_hashes_v3.txt`".

8. Lines 6-9. COSMETIC.
   Words: "the four numbers, ... as the grant quotes them: ...; the rental 38 h, with its clause; the stop, message 5's, once this commit has landed."
   Source: five things follow "the four numbers". The stop is not one of the four (the PI's routing, item 4: "The auto-stop stands"; LOCK-s v1.1 section 8 calls it the fifth).
   Replacement: "...; the rental 38 h, with its clause. The stop is message 5's, once this commit has landed."

9. Line 74. COSMETIC.
   Words: "ended at check 175 (31,515 s), the PID gone", under "counted from the launch".
   Source: the end-wait script counts from the wait's own start, which was 11 s after the launch's recorded time.
   Replacement: "ended at check 175 (31,515 s from the wait's start), the PID gone".

Observations, not findings:
- The entry holds no sentence on this check, not even a stand-in, and its raws list has no values-check raw. Both closes before it (`7311dbc`, `86779db`) had both.
- Lines 3-4 give the PI's start word without its date, 2026-12-29 (start record, section 1).
- Set v2's note is cited several times and never by path: `results/raw/2026-12-20_s-s11-set-v2_chain_note_v2.md`.
- "The address and port 0" was counted, for the chain's out file, campaign.log and the report, on reduced forms that leave out the numbers the campaign's own writers print (the request, 5c point 3, let stand by the seat).
- The pod session's own table dates 13 of the 16 raws' names 2026-12-30; raws.tsv and the entry have 2026-12-29. The bytes are the same and its stop check goes by blob id, so nothing turns on it.

(3) CHECKED AND RIGHT
- Lines 1-9: the start record, section 1; the grant's text; message 5 word for word at LOCK-s.md lines 1154-1155 at the box's commit; v1.1 section 8's take-over; the routing raw's item 4; 122,400 s = 34.0 h.
- Lines 10-13, by git: the four full ids are commits; `035726d` is LOCK-s v1.1's commit and the bundle's MAIN; 8 commits from `4944193`; HEAD is `a898db6`. The 83-line admits block stands byte for byte in HEAD's .gitignore (the file has gained 91 lines since, none lost), and .gitattributes is `14973bf`'s blob.
- Lines 14-21: every sha256, line count and byte count recomputed; launch set v3 8 of 8 OK in the frozen set, in the pod session's copy and at HEAD.
- Lines 22-23: the seat's raw of 2026-12-21 (c68aca90…a698), flag 5 "accepted"; set v3's note, section 6; set v2's note, section 13.
- Lines 24-31: the restart record and its consoles. The model manifest at HEAD: 7+7+7+8+22 = 51 files over 5 entries, n's 22 at 36f05404…0fdb. The artifact at HEAD is 1dd9199f…d3c1; the identifier is the driver's constant; ledger (90) in RESULTS.md and v1.1 section 8; no second attempt of any step.
- Lines 32-41: the chain record, sections 1-6, against each step's own output; calls 9-15 in the call list; the driver's blob and sha256 recomputed at `035726d`.
- Lines 42-50: the out file's 29 lines, one by one; chain.end; chain_v3.exit; manifest 44 OK; self-test 721 PASS lines and its last line.
- Lines 51-60: campaign.log, 10 head lines + 28,800 + the END line = 28,811; every head value; the masked form on all 28,800, none off it. Their milliseconds sum to 14,982,337, the report's figure.
- Lines 61-71: the report's sha256 recomputed; schema, end_state, records, invocations, the ten arms (sum 51,840, all complete), checks (2,560 = 2 x 1,280 check pairs), cross_process, standing, set_aside and cap, by jq; 52.0 %.
- Lines 72-85: the chain record, sections 7-9; the consoles of calls 16 and 18-23; the after-run's output; the wait's file (175 checks, none unanswered); the counts' file.
- Lines 86-99: the placement script's sha256; the chain record, section 12; the restart record, section 8; both lists' sha256s.
- Lines 100-117: 16 of 16 raws at raws.tsv's sha256, with name, short form and line count right; the 12 READ files at the box's sha256s; none of the 16 names at HEAD yet, none ignored.
- Lines 118-125: the chain record, section 13; WORKFLOW v2.0 section 4's first kind; the start and restart records' "none"; PROPOSAL-s v0.2 section 8, steps 12 and 13; LOCK-s v1.1 section 13.

(4) NOT CHECKABLE
- Lines 2, 61 and 86-90, the placement and the commit: that the 60 files are placed and held by the commit, under bash 5, with no array staged and .gitignore and .gitattributes unchanged. The commit does not exist yet and the paths are closed.
- Lines 63-64, the report's identity block (`s-identity-v4`, lock, package, closure, pod): that field is outside the brief's list. What I could read agrees: campaign.log's head lines, LOCK-s v1.1 section 2, schema.py at the box's commit, and identity.json's digest, once in the list of record.
- The 60 and 775 names against the set's own: this rests on the join's EQUAL. I checked both lists' form, count, C order and uniqueness, and the two digests; comparing names would have named closed paths.
- The arrays' 775 of 775 on the laptop, "nothing removed" and "not read, listed or touched": the pod session's records and consoles alone.
- Departures: I can see only what the pod session's records declare, not the coordinating session's own.

One thing to declare on my side: one jq command printed the names of the report's 14 top-level fields, `identity` among them. No value outside the brief's list was printed. No closed path was listed, opened, hashed or named in a command.
