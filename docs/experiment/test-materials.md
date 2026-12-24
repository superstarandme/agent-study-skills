# Test Materials (Day 1 / 2 / 7)

Questions are published; exact parameters (topic names, rates, message
content) are chosen at test time and not leaked in advance.

## Day 1 — baseline (before teaching, no feedback)

1. Explain in your own words: node, topic, message type, publisher, subscriber.
2. From scratch, in a clean workspace: create a Python package with a node
   that publishes a string counter to a topic once per second.
3. Build and run it; show the messages with `ros2 topic echo`.

## Day 2 — closed-book parallel task (no notes, no AI)

Same concepts, different surface: publish a different message type to a
differently named topic at a different rate, plus a subscriber node that
prints a transformed value (e.g. doubled number, upper-cased string).
Clean workspace, screen recorded, no hints.

## Day 7 — transfer task (no notes, no AI)

New requirement on top of day-2 concepts, chosen at test time, e.g.:
- Change the publish rate at runtime via a parameter, or
- Add a second topic and merge both streams in the subscriber, or
- Debug a planted fault (wrong topic name / message type mismatch) and
  explain the cause.

## Scoring

Per [EXPERIMENT.md](../EXPERIMENT.md): objective 10-point rubric,
end-to-end communication required to score above 5.
