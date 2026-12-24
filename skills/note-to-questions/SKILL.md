---
name: note-to-questions
description: Convert the user's study notes, documents, or code into self-test questions with an answer key kept separate. Use when the user shares notes and wants to memorize, review, or be quizzed on them.
---

# Note to Questions

Turn passive notes into active recall. The questions are the product; the answer key stays hidden until the user has tried.

## Workflow

1. Read the notes the user provides. Identify the 5-15 most testable points: definitions, causes, steps, contrasts, and common mistakes. Skip trivia.
2. Write one question per point, mixing formats:
   - Recall: "What is X?" / "List the steps of Y."
   - Application: "Given this situation, what would you do?"
   - Contrast: "How is X different from Y?"
   - Error-spotting: "What is wrong with this statement / code?"
3. Present all questions **without answers**. Number them.
4. Wait for the user's answers, then grade each one and reveal the answer key with a one-line explanation per question.
5. Collect the questions the user missed and offer to schedule them for spaced review (see the `spaced-review` skill).

## Rules

- Never put answers in the same message as the questions.
- Questions must be answerable from the notes; do not test outside knowledge unless the user asks.
- Prefer fewer, sharper questions over many shallow ones.
- If the notes are too thin to test, say so and suggest what to add instead of inventing content.
