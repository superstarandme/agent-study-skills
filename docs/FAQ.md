# FAQ

**Which agents does this work with?**
Any agent that reads `SKILL.md` files with YAML frontmatter: Claude Code, Codex, Cursor, Gemini CLI, and similar. The skills are plain Markdown instructions, no runtime dependency.

**How do I install just one skill?**
Copy that skill's folder into your agent's skills directory, e.g. `cp -r skills/self-test ~/.claude/skills/`. Or use the skills.sh installer and pick interactively: `npx skills@latest add superstarandme/agent-study-skills`.

**Will this do my homework for me?**
No — that is the point. Every skill makes you attempt first (answer, debug, recall), then gives feedback. If you are on a deadline and ask for the direct answer, `debug-coach` will give it but still explain the cause.

**Where does the learning science come from?**
Self-testing and spaced practice are the two techniques with the strongest evidence in Dunlosky et al. (2013), *Psychological Science in the Public Interest*. Intervals (2/7/30 days) are a starting heuristic from Cepeda et al. (2006), not a law — adjust by your recall results.

**Can I use these for non-coding subjects?**
Yes. Only `ros2-learning-coach` is topic-specific; the rest work for languages, exams, math, or anything you need to remember and verify.

**How do I contribute a skill?**
See [CONTRIBUTING.md](../CONTRIBUTING.md). Short version: one folder, one `SKILL.md`, run the validator, add a README row.

**Does it actually work? Where is the evidence?**
Honest answer: not proven yet. We are running a public 7-day ROS 2 learning
experiment with closed-book tests and an objective rubric — see
[EXPERIMENT.md](EXPERIMENT.md). Results, including failures, will be
published there. Want to be a test learner? See [PILOT.md](PILOT.md).

**Where is my learning progress stored?**
In `.agent-study/progress.json` in your workspace (schema in
`schemas/progress.schema.json`). It is personal data: add `.agent-study/`
to your `.gitignore`. No cloud, no account.
