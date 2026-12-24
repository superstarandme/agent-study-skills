# Execution Contract

Every skill in this pack follows the same contract, so behavior is observable
instead of claimed. A skill run is only "done" when its evidence exists.

## Shape

1. **Trigger** — when this skill applies (in the frontmatter description).
2. **Workflow** — numbered steps, in order. Do not skip the attempt step.
3. **Constraints** — never reveal answers before an attempt; never mark
   unattempted work correct; never claim mastery without evidence; never
   claim a command succeeded without running it.
4. **Completion evidence** — the artifacts a run must leave: the question,
   the learner's attempt, the evaluation, and the next review date.
5. **Failure handling** — if a step cannot run (no environment, no source,
   no record), say so plainly and stop; do not improvise a success story.

## Learning record

Progress lives in `.agent-study/progress.json` in the learner's workspace
(schema: `schemas/progress.schema.json`), never only in chat memory.
Read it at session start, surface due reviews, update it after every graded
attempt. Add `.agent-study/` to `.gitignore` — it is personal data.
No reminder tool means no promised reminders: due items surface next session.
