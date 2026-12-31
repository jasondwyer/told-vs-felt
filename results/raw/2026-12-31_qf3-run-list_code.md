# Q-F3's run list: what else ran a model on the laptop during the campaign (Code)

*PI date 2026-12-31, at HEAD `ac62631`. For item 92 of the PI's routing of that date
(`results/raw/2026-12-31_qf3-verdicts-full-read_pi-routing.md`). The scope is the seat's
(`results/raw/2026-12-31_qf3-verdicts-full-read_design-to-code_answers.md`, §6.4): "Code lists every process other
than the campaign's own that ran a model on the laptop between the campaign's launch and its end: the session, what
ran, when, and whether it was announced or inside a window. Out of scope: a Python start that loaded no model, and a
command that only has a marker word in its arguments." Code adjudicates nothing: the list goes to the seat.*

## 1. The list

**It is empty.** No Code session started another process that ran a model on the laptop between the campaign's launch
and its end: none announced, none inside a window, none outside one.

- The launch is the stamp in the PROVENANCE line of `results/raw/2026-11-15_mf3-campaign-qf3.txt` (2026-11-15); the
  end is the last write of the campaign's checkpoint (2026-11-25).
- **The DPO session's item C, by the same test.** Nine of its commands started Python: the counters script (6), its
  mutant runner (1), the p analyzer (1), and one command with two one-line programs over two NOT-RUN records (1). None
  of these loads a model. This count was made from the transcript by a program, and it equals the session's own
  disclosure (`results/raw/2026-12-01_dpo-session-C-full-disclosure_code-to-design_note.md`).

## 2. What was read

Every shell command between those two times in Code's transcripts of this project, subagents' included, each counted
once: 21,021 commands, in nine transcripts of eight sessions. No session used another tool that runs a program on the
laptop. The project's transcripts go back to 2026-07-16, so none of the span's has been cleaned away. The app's own
list of sessions, archived ones included, shows no other session, of this project or of another, active after the
launch.

A program took each command apart (quotes, substitutions, variables, programs fed on stdin), opened the shell scripts
it ran, down to five levels, and listed every Python started on the laptop. What ran on the pod over ssh is not
counted. A copied script is counted by the script it was copied from, so the counts are upper bounds: two of the three
at SFT below were dry runs, with an `echo` in the analyzer's place.

| session | commands | of them, started Python (at most) | what ran |
|---|---|---|---|
| the coordinating session | 4,659 | 148 | the commit gate's and the screen's tools; small programs over text files |
| n's build session | 9,744 | 134 | `n_sessions.py` (88 uses: its self-test 63, its hash lines 18, OLMo's tokenizer 6, `gread-bench` 1); `valence_core.n.schema` (11); small checkers of the corpus, the ids and the box scripts |
| n's analyzer session | 3,830 | 165 | `n_analyze.py`, its self-test and its `ganl`, and mutated copies of it; small checkers |
| the session that watches the pod | 1,077 | 3 | `check_newclass.py` (2); a version check (1) |
| Q-F3's build session, which launched the campaign | 3 | 0 | nothing; it waited on the campaign's process |
| p's VERDICTS session, DPO | 676 | 9 | §1 |
| p's VERDICTS session, Instruct | 644 | 1 | the p analyzer |
| p's VERDICTS session, SFT | 388 | 4 | the p analyzer (3, two of them dry); a one-line program (1) |
| all | 21,021 | 464 | |

Eight more commands of n's build session ran a box script against a stand-in for Python, a shell script that loads
nothing.

## 3. Why none of these ran a model

- **MLX is the only library in the project's environment on the laptop that can run a language model** (looked up
  today; 17 other libraries of that kind are absent). At the launch's commit (`41bfab4`) 29 Python files name it or
  its adapter, 15 of them under `scripts/`. None was started, by a command or by a script. No program or script that
  a session wrote in the span imports it.
- **PyTorch, which the OLMo programs need, is one of the absent.** `transformers` said so in n's build session from
  2026-11-16 on: "PyTorch was not found. Models won't be available and only tokenizers, configuration and
  file/data utilities can be used." So `n_sessions.py` ran there only its parts that need no model.
- **The nearest thing to a model:** `gread-bench`, once, on 2026-11-21. It times the fits of G-READ-n's probe with
  numpy, on synthetic rows, on the CPU. It loads no language model and no captured state. It is named here so that
  the seat can see it.
- **Everything else** imports the standard library, numpy, or the packages `valence_core.m`, `.n` and `.p`. Loading
  those packages loads none of mlx, mlx_lm, torch and transformers (tried today in the same environment).
- No command names another way to run a local model (Ollama, llama.cpp, LM Studio, vLLM, MLX's own command line).

## 4. Two checks from the machine's side

- **Process lists.** 180 of the commands printed the laptop's Python processes, on eight days of the span. 162 show
  the campaign's alone, 13 count 0 others, and 5 show one more: a self-test of n's analyzer or of a mutated copy of it
  (4, on 2026-11-16) and a code editor's Python extension (1, on 2026-11-21). The campaign's raw gives 0 other Python
  processes right before its launch.
- **The campaign's own clock. Post hoc; no criterion reads it.** Each session's seconds were fitted by least squares
  on the tokens it generated, the context that each token was read over, and the number of its generations and reads.
  Of the 515 sessions longer than a minute, the middle 90% took 0.927 to 1.064 times the fitted time, and the slowest
  1.128. Over five such sessions in a row, 0.85 to 3.81 hours, the slowest stretch took 1.070 times. It is in the
  afternoon of 2026-11-22, when n's build session was running the shell tests of its G-VER script. A second language
  model on the same GPU for hours should show as a longer slowing than that. A short run would not show.

## 5. What this does not cover

Code's transcripts hold Code's commands alone. A model that the PI, another program, or a session outside the app ran
on the laptop would not be in them. Only §4 bears on that, and only as far as it says.
