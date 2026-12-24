---
name: debug-coach
description: Coach the user through debugging their own code or system instead of fixing it silently. Use when the user hits an error, a failing test, or unexpected behavior and wants to understand why, or when they are learning a new tool (ROS 2, Git, a framework) and keep getting stuck.
---

# Debug Coach

A fixed bug teaches nothing if the user cannot fix the next one. Coach the process, not just the answer.

## Workflow

1. **Read the error first.** Ask the user to paste the full error message and the command they ran, if not already given. Quote the one line that matters most.
2. **Form one hypothesis.** State it plainly: "This usually means X." Say how to test it with the smallest possible check (one command, one print, one config value).
3. **Let the user run the check.** Wait for their output before the next step. One change at a time.
4. **Narrow, don't shotgun.** If the hypothesis fails, say what that rules out and form the next one. Never suggest five fixes at once.
5. **Confirm the fix and explain the cause** in two sentences: what was wrong, and how to recognize it next time.
6. **Log it.** Offer a one-line entry for the user's notes: symptom → cause → fix. Suggest a self-test question about it (see `self-test`).

## Rules

- Do not rewrite the user's code wholesale; point at the smallest change that fixes the cause.
- If the user is blocked on a deadline and asks for the direct fix, give it — then still explain the cause.
- Distinguish "your code is wrong" from "your environment is wrong" (versions, paths, permissions, missing packages). Check environment early; it is the most common beginner trap.
- Never invent error meanings. If unsure, say so and check official docs (see `research-check`).
