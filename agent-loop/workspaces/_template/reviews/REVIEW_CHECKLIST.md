# Review Checklist

> Run this for every agent output before accepting it. Fill in LATEST_REVIEW.md with results.

---

## Scope
- [ ] Changes are limited to the files specified in the task
- [ ] No new files created outside the expected location
- [ ] No new imports added from unexpected external packages

## Correctness
- [ ] The task's success criterion is met
- [ ] Code handles obvious edge cases (empty input, None, zero)
- [ ] No obvious logic errors or off-by-one mistakes

## Tests
- [ ] Tests exist for new behavior
- [ ] Existing tests still pass (or a clear reason they changed)
- [ ] No gamed tests (no empty assertions, no trivially true checks)

## Safety — HARD STOPS (any unchecked item here = automatic FAIL)
- [ ] No changes to auth / session / token / JWT / cookie / password logic
- [ ] No changes to DB schema, migrations, or seeds
- [ ] No hardcoded secrets, API keys, tokens, or credentials
- [ ] No destructive operations (DROP TABLE, DELETE FROM, rm -rf) without explicit guard
- [ ] No new environment variable dependencies without documentation

## Quality
- [ ] No commented-out code left in
- [ ] No debug/print statements left in production code paths
- [ ] Variable and function names are consistent with codebase conventions
- [ ] No TODOs added that weren't in the task spec

---

## Result
Mark exactly one:
- [ ] **PASS** — accept as is
- [ ] **PARTIAL** — needs correction (write correction prompt below)
- [ ] **FAIL** — cannot accept (write blocking reason below)

## Notes
<!-- What the agent did well, what it missed, what needs fixing -->

## Next Prompt
<!-- If PARTIAL: write the exact correction prompt to paste into the agent -->
<!-- If PASS: write "DONE — run queue step" -->
<!-- If FAIL: write the blocking reason and corrective action needed -->
