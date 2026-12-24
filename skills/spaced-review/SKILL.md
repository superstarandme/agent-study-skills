---
name: spaced-review
description: Schedule and track spaced reviews of topics the user has learned, using expanding intervals (2, 7, and 30 days). Use when the user finishes learning something, asks what to review today, or wants a study plan that sticks.
---

# Spaced Review

Distributed practice beats cramming. Your job is to spread reviews out and make each review a self-test, not a re-read.

## Workflow

1. When the user finishes learning a topic, record it with today's date and schedule reviews at **+2 days, +7 days, +30 days**.
2. Keep the record in a `reviews.json` file in the working directory with this shape:

```json
[{"topic": "ROS 2 topics", "learned": "2026-12-24", "reviews": ["2026-12-26", "2026-12-31", "2027-01-23"], "done": []}]
```

3. When the user asks what to review, list every review whose date is today or earlier and not yet done.
4. Run each due review as a self-test (see the `self-test` skill): questions first, feedback after.
5. Mark completed reviews in `done`, and adapt the next interval to how the recall went (SM-2 lite):
   - **Easy recall** (fast, confident, correct): multiply the next interval by ~2.5.
   - **Hard recall** (correct but slow or shaky): keep the planned interval.
   - **Failed recall**: reset — schedule the next review in 2 days and re-learn the weak point first.
   Record the grade with the review, e.g. `"done": [{"date": "2026-12-26", "grade": "easy"}]`, so intervals are based on evidence, not vibes.

## Rules

- Never suggest re-reading notes as a review. Recall first, then check.
- Longer retention goals need longer intervals; do not compress everything into one week.
- Adapt intervals from recall grades, never from how confident the user *feels* before testing.
- A companion CLI that implements this schedule lives at https://github.com/superstarandme/review-reminder
