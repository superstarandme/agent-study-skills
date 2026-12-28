# Changelog

## Unreleased

- Add `personal-profile` skill: portable privacy-tiered profile for cross-AI context (interview → tier → paste-ready context block).

- Adaptive review intervals (SM-2 lite) in `spaced-review`: easy recall stretches the next interval ~2.5x, failed recall reschedules in 2 days.
- 7-day ROS 2 learning experiment: protocol with anti-self-deception rules and objective rubric (`docs/EXPERIMENT.md`), day 1/2/7 test materials, pilot recruitment (`docs/PILOT.md`).
- Execution contract (`shared/execution-contract.md`) and learning-record schema (`schemas/progress.schema.json`); validator enforces Workflow/Rules sections in every skill.
- README flagship positioning: ROS 2 practical coach — learn it, then prove you can do it without AI.

- Added `study-router` skill, `.claude-plugin/plugin.json` manifest, failure-modes framing and `npx skills` install in README.
- Validator now checks README and plugin manifest list exactly the skills on disk (anti-drift); tests grew to 6.
- Added `docs/FAQ.md` and a debug-coach example session.

- Added `debug-coach` skill: hypothesis-driven debugging coaching instead of silent fixes.
- Added one-command install scripts (`install.sh` / `install.ps1`), README badges, and issue templates.

- Added `note-to-questions` skill: convert study notes into self-test questions with a hidden answer key.
- Added `examples/` with sample sessions, `CONTRIBUTING.md`, and this changelog.

## 0.1.0 — 2026-12-24

- First release: `self-test`, `spaced-review`, `research-check`, and `ros2-learning-coach` skills.
- Skill validator script, unit tests, and GitHub Actions validation on every push.
