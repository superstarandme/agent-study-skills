# Contributing

Thanks for helping agents teach better. Contributions are welcome: new skills, sharper instructions, and real session examples.

## Adding a skill

1. Create `skills/<skill-name>/SKILL.md`. The folder name and the frontmatter `name` must match (lowercase, hyphens).
2. Write a `description` that says what the skill does **and when to use it** — agents pick skills by description.
3. Keep the body focused: workflow, rules, and what *not* to do. Aim for under 150 lines.
4. Run the validator and tests before opening a PR:

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests
```

5. Add your skill to the table in `README.md`.

## Ground rules

- Skills must be evidence-based or clearly labeled as heuristics. Cite sources for learning-science claims.
- No skill may do the user's homework for them without a learning step (attempt first, feedback after).
- Keep examples short and realistic; anonymize any real session.
