---
name: study-router
description: Route a learning request to the right study skill. Use when the user wants to learn, memorize, review, understand an error, or verify a claim, but it is not yet clear which study skill fits.
---

# Study Router

Pick one skill, say which and why in one line, then follow it. Do not blend skills in a single step.

## Workflow

### Routing table

| The user wants to… | Use |
|---|---|
| Check whether they really know something | `self-test` |
| Remember something over weeks | `spaced-review` |
| Turn notes or documents into questions | `note-to-questions` |
| Verify a claim, number, or "fact" | `research-check` |
| Understand an error or why something broke | `debug-coach` |
| Learn ROS 2 / robotics step by step | `ros2-learning-coach` |

## Rules

- If two skills fit, start with the one that produces an attempt by the user (testing, debugging) before the one that produces explanations.
- After finishing one skill's workflow, offer the natural next step (e.g. self-test → spaced review of the misses).
- If none fit, just help — and note what skill would have helped, as a suggestion for the pack.
