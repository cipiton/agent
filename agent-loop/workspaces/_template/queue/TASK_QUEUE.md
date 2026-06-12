# Task Queue

> Top of the list = next task to run. Only TASK-001 should be in "Next" at any time.

---

## Next

### TASK-001
**Goal:** [One sentence — what this task accomplishes]
**Files:** [Comma-separated list of files to create or modify]
**Tests:** [Test command or observable evidence that confirms success]
**Blocked by:** none
**Risk level:** low | medium | high
**Notes:** [Any context the agent needs that isn't in PROJECT_CONTEXT.md]

---

## Upcoming

### TASK-002
**Goal:**
**Files:**
**Tests:**
**Blocked by:** TASK-001
**Risk level:**
**Notes:**

---

## Goals Not Yet Broken Into Tasks

> These are larger intentions. The Planner will decompose them when the queue runs low.

-

---

## How to add a task

Copy the TASK-NNN block above, increment the ID, fill in all fields.
Risk levels:
- **low** — isolated change, no auth/db/config touch
- **medium** — touches shared utilities or interfaces
- **high** — auth, db schema, config, public API change → requires human approval before running
