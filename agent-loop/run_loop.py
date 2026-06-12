#!/usr/bin/env python3
"""
run_loop.py — Agent Loop orchestrator (standalone)

Usage:
    python run_loop.py --step plan   --project my-app
    python run_loop.py --step prompt --project my-app
    python run_loop.py --step review --project my-app
    python run_loop.py --step queue  --project my-app
"""

import argparse
import sys
from pathlib import Path
from datetime import datetime

import anthropic

# ── Config ─────────────────────────────────────────────────────────────────────
ROOT = Path(__file__).parent
WORKSPACES_DIR = ROOT / "workspaces"
MODEL = "claude-sonnet-4-6"
MAX_TOKENS = 4096


# ── Helpers ────────────────────────────────────────────────────────────────────

def workspace_paths(project: str) -> dict:
    ws = WORKSPACES_DIR / project
    if not ws.exists():
        print(f"  [error] Workspace not found: {ws}")
        print(f"  Create one with: cp -r workspaces/_template workspaces/{project}")
        sys.exit(1)
    return {
        "root": ws,
        "task_queue": ws / "queue/TASK_QUEUE.md",
        "completed": ws / "queue/COMPLETED.md",
        "blocked": ws / "queue/BLOCKED.md",
        "latest_prompt": ws / "prompts/LATEST_PROMPT.md",
        "latest_review": ws / "reviews/LATEST_REVIEW.md",
        "project_context": ws / "context/PROJECT_CONTEXT.md",
        "current_state": ws / "context/CURRENT_STATE.md",
        "review_checklist": ws / "reviews/REVIEW_CHECKLIST.md",
    }


def read_file(path: Path) -> str:
    if path.exists():
        return path.read_text(encoding="utf-8")
    print(f"  [warn] File not found: {path}")
    return ""


def write_file(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"  [ok] Written: {path}")


def timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def call_claude(system: str, user: str) -> str:
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env
    response = client.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    return next(b.text for b in response.content if b.type == "text")


# ── Step: Plan ─────────────────────────────────────────────────────────────────

def step_plan(paths: dict) -> None:
    print(f"\n── PLAN ──────────────────────────────────────────────────────────────")
    print(f"Running step: plan  [{timestamp()}]")

    state = read_file(paths["current_state"])
    queue = read_file(paths["task_queue"])
    context = read_file(paths["project_context"])

    if not queue.strip():
        print("  [error] TASK_QUEUE.md is empty. Add tasks first.")
        sys.exit(1)

    system = (
        "You are an agent loop planner for a software project. "
        "Analyze the project context, current state, and task queue, then:\n"
        "1. Confirm whether TASK-001 is the right next task to execute\n"
        "2. Identify any risks or blockers not already noted\n"
        "3. Suggest adjustments to task scope, success criteria, or order if needed\n\n"
        "Be concise. Write 3-5 sentences of analysis followed by a RECOMMENDATION section. "
        "Never reference files or APIs not mentioned in the provided context."
    )

    user = (
        f"## Project Context\n{context}\n\n"
        f"## Current State\n{state}\n\n"
        f"## Task Queue\n{queue}\n\n"
        "Analyze the queue and advise on the next step."
    )

    print("\nCalling Claude to analyze the plan...")
    result = call_claude(system, user)

    print("\n" + "─" * 60)
    print(result)
    print("─" * 60)
    print(f"\nNext: review the advice above, then run:")
    print(f"  python run_loop.py --step prompt --project {paths['root'].name}")


# ── Step: Prompt ───────────────────────────────────────────────────────────────

def step_prompt(paths: dict) -> None:
    print(f"\n── PROMPT ────────────────────────────────────────────────────────────")
    print(f"Running step: prompt  [{timestamp()}]")

    queue = read_file(paths["task_queue"])
    context = read_file(paths["project_context"])
    state = read_file(paths["current_state"])

    if not queue.strip():
        print("  [error] TASK_QUEUE.md is empty. Add a task first.")
        sys.exit(1)

    # Extract the first task block
    lines = queue.split("\n")
    task_lines: list[str] = []
    in_task = False
    for line in lines:
        if line.startswith("### TASK-"):
            if in_task:
                break
            in_task = True
        if in_task:
            task_lines.append(line)
    task_block = "\n".join(task_lines)

    system = (
        "You are a prompt engineer for AI coding agents. "
        "Given a task specification and project context, write a complete, "
        "precise prompt for a coding agent (such as Claude Code) to execute the task.\n\n"
        "The prompt must:\n"
        "- State exactly which files to create or modify\n"
        "- Describe the expected result and how to verify success\n"
        "- Include relevant constraints from the project conventions\n"
        "- Be written in second-person imperative (\"Create...\", \"Modify...\", \"Add...\")\n\n"
        "Output ONLY the prompt text — no preamble, no explanation, no markdown wrapper."
    )

    user = (
        f"## Project Context\n{context}\n\n"
        f"## Current State\n{state}\n\n"
        f"## Task to implement\n{task_block}\n\n"
        "Write the coding agent prompt now."
    )

    print("\nCalling Claude to generate the prompt...")
    prompt_text = call_claude(system, user)

    output = f"# Agent Prompt\n\n_Generated: {timestamp()}_\n\n---\n\n{prompt_text}\n"
    write_file(paths["latest_prompt"], output)

    print("\n" + "─" * 60)
    preview = prompt_text[:500]
    print(preview)
    if len(prompt_text) > 500:
        print(f"... (+{len(prompt_text) - 500} chars — see prompts/LATEST_PROMPT.md)")
    print("─" * 60)
    print(f"\nNext: give prompts/LATEST_PROMPT.md to your coding agent, then:")
    print(f"  python run_loop.py --step review --project {paths['root'].name}")


# ── Step: Review ───────────────────────────────────────────────────────────────

def step_review(paths: dict) -> None:
    print(f"\n── REVIEW ────────────────────────────────────────────────────────────")
    print(f"Running step: review  [{timestamp()}]")

    review = read_file(paths["latest_review"])

    if not review.strip():
        print("  [error] reviews/LATEST_REVIEW.md is empty.")
        print("  Paste your coding agent's output there first.")
        sys.exit(1)

    hard_stops = [
        ("AUTH", ["auth", "jwt", "session", "token", "cookie", "password"]),
        ("DATABASE", ["migration", "schema", "drop table", "alter table"]),
        ("DESTRUCTIVE", ["rm -rf", "shutil.rmtree", "delete from", "drop"]),
        ("SECRETS", [".env", "secret", "api_key", "private_key"]),
    ]
    review_lower = review.lower()
    warnings = [
        f"  [!] {cat} patterns detected: {[p for p in pats if p in review_lower]}"
        for cat, pats in hard_stops
        if any(p in review_lower for p in pats)
    ]

    if warnings:
        print("\n⚠️  SAFETY WARNINGS — manual review required:")
        for w in warnings:
            print(w)
    else:
        print("\n  No hard-stop patterns detected in agent output.")

    print("\nNext action (manual):")
    print("  1. Work through reviews/REVIEW_CHECKLIST.md")
    print("  2. Mark the result: PASS / PARTIAL / FAIL")
    print(f"  3. Run: python run_loop.py --step queue --project {paths['root'].name}")


# ── Step: Queue ────────────────────────────────────────────────────────────────

def step_queue(paths: dict) -> None:
    print(f"\n── QUEUE ─────────────────────────────────────────────────────────────")
    print(f"Running step: queue  [{timestamp()}]")

    project = paths["root"].name
    print(f"""
Based on the review result:

  PASS:
    1. Move TASK-001 → queue/COMPLETED.md (add date, task ID, what was done, test result)
    2. Update context/CURRENT_STATE.md
    3. Promote TASK-002 → TASK-001 in TASK_QUEUE.md
    4. Run: python run_loop.py --step plan --project {project}

  PARTIAL:
    1. Copy the correction prompt from LATEST_REVIEW.md → prompts/LATEST_PROMPT.md
    2. Re-run the coding agent with the correction prompt
    3. Paste the new output into reviews/LATEST_REVIEW.md
    4. Run: python run_loop.py --step review --project {project}

  FAIL:
    1. Move TASK-001 → queue/BLOCKED.md with reason
    2. Remove TASK-001 from TASK_QUEUE.md
    3. Run: python run_loop.py --step plan --project {project}
""")


# ── Main ───────────────────────────────────────────────────────────────────────

STEPS = {
    "plan": step_plan,
    "prompt": step_prompt,
    "review": step_review,
    "queue": step_queue,
}


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Agent Loop — standalone agentic coding workflow orchestrator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Steps:
  plan    → Claude analyzes queue and advises on the next task
  prompt  → Claude generates a coding agent prompt for TASK-001
  review  → Safety-scan agent output, guide manual review
  queue   → Instructions to archive task and advance queue

Examples:
  python run_loop.py --step plan   --project my-app
  python run_loop.py --step prompt --project my-app
  python run_loop.py --step review --project my-app
  python run_loop.py --step queue  --project my-app
        """,
    )
    parser.add_argument("--step", choices=list(STEPS.keys()), required=True,
                        help="Which step of the loop to run")
    parser.add_argument("--project", default="default",
                        help="Project name (workspace folder under workspaces/)")
    args = parser.parse_args()

    paths = workspace_paths(args.project)
    STEPS[args.step](paths)


if __name__ == "__main__":
    main()
