# ICAC 2026 — One project for the entire classroom

**Project:** Autonomous AI Infrastructure Research Agent

**Research question (identical for everyone):** Should a small engineering team run AI inference locally or in the cloud?

In the compiled agent commands, use the short equivalent question `Local or cloud?` from the presenter script. Do not select another research topic or change the source corpus during the timed workshop.

## 1. Use Hola — 10:30–10:45 (slides 12–16)

Work in a disposable extracted copy. Use the same prepared model/provider configuration supplied by the instructor. Do not display credentials.

```sh
ls sources
cat sources/A.txt sources/B.txt sources/C.txt
python3 -m unittest -v
```

Start interactive chat in the extracted workspace:

```sh
hola-coder -i
```

Type `Reply with hello` to verify connectivity. Paste the exact contents of `classroom_prompt.txt` as your next message. Keep the chat open for follow-up prompts. Use a second terminal in the same workspace for checks:

```sh
cat brief.md
python3 -m unittest -v
```

For validation, paste this into the same chat:

Reject nonexistent or missing source IDs. Flag contradictory evidence. Require human review. Add tests.

For the deliberate bug repair, paste this into the same chat after reproducing the failing test:

Fix the failing unknown-source test without weakening tests.

The ZIP already includes a working Python reference checkpoint, so Hola may inspect or improve it rather than generate everything from nothing. Keep an untouched copy of the ZIP. The instructor demonstrates the deliberate bug on practical guide page 3: remove the source-ID guard `or any(i.strip().upper() not in sources for i in ids)` from `research.py`, reproduce `test_unknown`, then repair and rerun. Do not delete tests. If generation stalls, restore the original checkpoint and continue.

## 2. Forward deployment — 10:45–11:25 (slides 17–30)

All groups design the same research department workflow: 20 briefs per week, 90 minutes of manual work per brief, with a proposed 30 minutes of assisted work per brief. These figures are hypothetical, not measured results.

- Input: research question.
- Read-only approved sources: A, B and C.
- Model: compare and synthesize evidence.
- Deterministic code: validate required fields and source IDs.
- Human editor: verify claims and approve any publication outside this lab.
- Output: a draft research brief, never an automatically published report.

## 3. Program the agent — 11:35–13:00 (slides 32–60)

Follow the existing language exercises in order. The final capstone starts at 12:45. Use the existing `research_agent.hl` unchanged as the reference solution.

```sh
holacc check research_agent.hl
holacc agents research_agent.hl
holacc build research_agent.hl -o researcher
./researcher --hola-agents
HOLACC_VERBOSE=1 ./researcher "Local or cloud?"
python3 -m unittest test_research -v
```

If live inference is working, run the integration:

```sh
python3 integrate.py "Local or cloud?"
python3 check_workshop.py
```

If inference fails or is slow, use the labelled fixture:

```sh
python3 integrate.py --fixture
python3 check_workshop.py
```

A fixture is a simulated result, not proof of a successful model invocation. The instructor's machine must have a tested Hola-CC compiler and model configuration. The Hola files have not been independently compiled in the artifact preparation environment.

## Acceptance checklist (identical for everyone)

- The six original Python tests pass.
- In a live run, inspect the trace for reads of A, B and C. The fixture cannot prove this.
- `draft.json` has nonempty `summary`, exactly the three approved source IDs (order does not matter), and `needs_review: true`.
- The summary explains that A favors considering local for stable sensitive workloads, B favors considering cloud for bursts, and C requires evaluation of cost, latency, privacy and workload variability before adoption.
- No invented measurements or universal winner. All sources are fictional.
- A human checks every claim against the documents. Valid IDs alone do not prove claims.

`check_workshop.py` checks only the structure, complete source-ID set and review flag. It does not check whether the model actually read the files, factual support, or whether the draft came from live inference. Wording need not be identical between groups.

## Classroom management (42 participants)

Use 21 pairs, each with its own extracted workspace. One types while the other reviews; switch roles for Hola-CC. Run checkpoints together, and keep the same reference ZIP and command sequence. If the model endpoint cannot support 21 simultaneous requests, run in instructor-directed batches or use the fixture while waiting. Do not share API credentials publicly or change model providers during the timed exercise without instructor direction.

Common blockers: installation or model connectivity → use a working partner's machine or the instructor's reference checkpoint; Python failure → compare with a fresh extraction; compiler failure → compare with the supplied textbook and tested compiler version; invalid model output → inspect the trace and preserve the failed result, then continue using the labelled fixture if necessary.
