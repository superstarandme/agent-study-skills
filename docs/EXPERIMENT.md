# 7-Day Learning Experiment

Does agent-study-skills actually help someone learn, or does it just look complete?
This protocol tests that claim in public. Results — good or bad — get published here.

## Design

- **Topic**: ROS 2 Publisher / Subscriber (one concept, one runnable task).
- **Learner**: one student who has not written a ROS 2 node before.
- **Tools**: a coding agent with these skills installed (`ros2-learning-coach`,
  `self-test`, `spaced-review`, `debug-coach`).
- **Control (optional)**: a second learner, same topic, plain agent without skills.

## Schedule

| Day | Session | Measured |
|---|---|---|
| 1 | Baseline test, no notes: explain topics, write a publisher from scratch | Score /10, time, errors |
| 1 | Guided learning with the coach skill, then practice | Time, hints needed |
| 2 | Closed-book re-test: same task, no notes, no agent answers | Score /10, time |
| 7 | Independent task: new variant (e.g. add a subscriber that transforms data) | Score /10, time, debug time |

## Anti-self-deception rules

- Day-2 test uses a parallel task (same concepts, different topic/parameters);
  questions are not leaked in advance. Day 7 is a transfer task, so day-2 vs
  day-7 scores are not a pure forgetting rate.
- Day 2 and day 7 are closed-book: clean ROS 2 workspace, no old code, no
  other AI, screen recording + terminal logs kept. Allowed tools are fixed
  in advance; no hints during tests.
- Protocol and rubric are published before the run. All participants, dropouts,
  and failures are reported. A single learner is labeled a case study, not proof.

## Scoring rubric (10 points, objective)

| Item | Points | Pass condition |
|---|---|---|
| Environment & build | 1 | Builds and starts in a clean workspace |
| Publisher | 2 | Node, topic, message type, content, rate correct |
| Subscriber | 2 | Subscribes, callback runs, result correct |
| End-to-end | 2 | Two nodes communicate, no crash |
| Variant task | 2 | Independently completes the specified change |
| Debug & explain | 1 | Finds the planted fault, explains message flow |

Hard rules: code that does not run earns no function points; no subjective
consolation points; if publisher and subscriber cannot communicate end to
end, the total is capped at 5. Headline metric: **no-AI independent
completion rate**.

## What gets published

Test questions, rubric, session logs (anonymized), scores per day, and an honest
write-up of where the skills failed. If day-7 retention is poor, the skills get
fixed before any new skill is added.

## Status

Protocol ready. First run pending a learner and a Linux + ROS 2 environment.
