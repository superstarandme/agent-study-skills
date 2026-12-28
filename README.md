# Agent Study Skills

[![validate](https://github.com/superstarandme/agent-study-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/superstarandme/agent-study-skills/actions/workflows/validate.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Teach your coding agent how to help you actually learn — then prove you can do it without AI.**

Flagship scenario: learning ROS 2. Other tools teach you to write a publisher; these skills make you rewrite it closed-book and pass a real communication test. See the [7-day learning experiment](docs/EXPERIMENT.md).

[中文说明](#中文说明)

Most agent skills help agents write code faster. These skills help agents make *you* smarter: self-testing, spaced review, and research verification, based on learning-science evidence instead of vibes.

## Skills

| Skill | What it does |
|---|---|
| [`self-test`](skills/self-test/SKILL.md) | Turn any topic into retrieval-practice questions, grade answers, and give feedback |
| [`spaced-review`](skills/spaced-review/SKILL.md) | Schedule reviews at expanding intervals (2 / 7 / 30 days) and track what is due |
| [`research-check`](skills/research-check/SKILL.md) | Verify claims against primary sources; separate facts, inferences, and unknowns |
| [`ros2-learning-coach`](skills/ros2-learning-coach/SKILL.md) | Learn ROS 2 by doing: one concept, one command, one self-test at a time |
| [`note-to-questions`](skills/note-to-questions/SKILL.md) | Convert study notes into self-test questions with a hidden answer key |
| [`debug-coach`](skills/debug-coach/SKILL.md) | Coach debugging step by step: hypothesis, smallest check, cause — not silent fixes |
| [`study-router`](skills/study-router/SKILL.md) | Not sure which skill fits? Routes your learning request to the right one |
| [`personal-profile`](skills/personal-profile/SKILL.md) | Portable, privacy-tiered personal profile: paste once, any AI picks up your goals and red lines |

## The failure modes this fixes

1. **The agent does it, you learn nothing.** Answers arrive finished; a week later you cannot reproduce them. → `self-test`, `debug-coach`
2. **You study once and forget.** Cramming feels productive and decays fast. → `spaced-review`, `note-to-questions`
3. **Confident wrong answers.** The agent states a version, number, or "fact" that is stale or invented. → `research-check`
4. **No path through a big topic.** Tutorials assume knowledge you do not have yet. → `ros2-learning-coach`, `study-router`

## Quick install

```bash
npx skills@latest add superstarandme/agent-study-skills   # skills.sh installer
# or clone and run the install script:
git clone https://github.com/superstarandme/agent-study-skills.git
cd agent-study-skills
./install.sh            # macOS / Linux, installs to ~/.claude/skills
# .\install.ps1         # Windows PowerShell
```

Pass a target directory to install elsewhere: `./install.sh path/to/skills`.

## Examples

Realistic sample sessions live in [`examples/`](examples/): a [self-test session](examples/self-test-session.md) and a [note-to-questions session](examples/note-to-questions-session.md), and a [debug-coach session](examples/debug-coach-session.md).

Questions? See the [FAQ](docs/FAQ.md). Want to add a skill? See [CONTRIBUTING.md](CONTRIBUTING.md). Release history is in [CHANGELOG.md](CHANGELOG.md).

## Why these skills?

A large review of learning techniques (Dunlosky et al., 2013) found that **practice testing** and **distributed practice** have the strongest evidence, while re-reading and highlighting are weak. These skills encode exactly those two methods, plus source verification, into reusable agent instructions.

Works with any agent that reads `SKILL.md` files (Claude Code, Codex, Cursor, Gemini CLI, and others). To install a single skill, copy just its folder: `cp -r skills/self-test ~/.claude/skills/`.

## Validate

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

## 中文说明

**让你的 coding agent 教你真正学会，而不是只给你答案。**

大多数 agent 技能包帮 agent 写代码更快。这套技能帮 agent 让**你**变聪明：自测、间隔复习、研究查证，基于学习科学证据，而不是感觉。

八个技能：`self-test` 自测出题与批改、`spaced-review` 间隔复习排期、`research-check` 一手来源查证、`ros2-learning-coach` ROS 2 陪练学习、`note-to-questions` 把笔记变成自测题、`debug-coach` 陪练调试找根因、`study-router` 帮你选对技能、`personal-profile` 跨 AI 个人档案（分级隐私，一粘即接）。

安装：`npx skills@latest add superstarandme/agent-study-skills` 一条命令搞定；或克隆后运行 `./install.sh`（Windows 用 `.\install.ps1`）。兼容所有读取 `SKILL.md` 的 agent（Claude Code、Codex、Cursor、Gemini CLI 等）。

## License

MIT
