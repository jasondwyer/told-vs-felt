# s — G-ANL-s: the commit order, block v3 §4 item 3 against its §3 (code → design)

*n-build, 2026-12-03, for the PI with the seat's packet, on the coordinating session's note of the same day ("If
you think a split is better, write down the reason and I'll put it to the PI"). Nothing is built toward either
form and nothing is committed; nothing runs until the seat's answers are routed.*

## The point

Block v3 (`results/raw/2026-12-02_s-ganl_code-to-design_prebuild.md`, `cf6c90a0…953d`, placed for the seat) says
two things that cannot both hold for the analyzer as built:

- §3, outputs (its line 285): "Each output is write-once and of record only from the committed analyzer" (n's
  form).
- §4 item 3: "The commit, in G-POOL (s)'s form (`d561d42` committed `scripts/s_pool.py` with its outputs): the
  analyzer placed at its pinned sha256 and its run of record writing `data/s/gates/G-ANL-s.json`, both committed in
  one window".

The draft (b2, `0990e3e8…728e`) follows §3. `ganl` with no `--out` refuses before its battery unless the analyzer
and its ten bound files are committed at HEAD with identical working-tree bytes (b2:2321–2329; `committed_problems`
at b2:2222–2236 refuses a path with any `git status --porcelain` line, so a staged analyzer too, or with a blob id
not HEAD's), and it checks again after the battery (b2:2350). So the run of record cannot be made until the
analyzer is committed, and the two cannot land in one commit.

G-POOL (s)'s single commit was possible because `s_pool.py` checks no commit state: it makes no git call, and asserts
the spec's and the set's sha256s. §4 item 3 cites a form whose script does not carry §3's rule. The citation is my
error, made when I wrote the block.

## The two ways out

(i) n's form, as G-ANL-n landed. n's analyzer has the same rule (`committed_problems` and the
    'canonical-uncommitted' refusal), and it was committed first (`b6ea27f`: the analyzer, its review, self-test and
    values-check raws, RESULTS.md). Its canonical run's artifact followed in its own commit (`1641948`: the
    artifact, its out raw, the values-check, RESULTS.md, .gitignore). For s, both commits and the run between them
    can go in one window on the coordinating session's notes commit: commit A, the analyzer at its pinned sha256
    with its entry and raws; then the canonical run; then commit B, the artifact with its run's raw, its
    values-check and its entry. §3 stands as written. §4 item 3 would read "two commits in one window".
(ii) G-POOL's form: one commit. The analyzer would have to accept a run of record while itself uncommitted (the
    bound files still checked committed; its own sha256 recorded in the artifact, and bound later by LOCK-s). That
    changes §3's reading and the analyzer: a new sha256, and its battery and mutation pass run again in a window.

Code's recommendation: (i). It needs no change to the analyzer or to §3, and it is the form already used by the n
analyzer this one follows.
