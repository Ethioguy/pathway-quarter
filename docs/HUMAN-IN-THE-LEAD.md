# Human in the lead

Pathway Quarter treats AI as an assistant that drafts and checks, never as the decision-maker.
These rules apply to the program, to the AI helpers learners build, and to this repository.

## In the program

1. **Start from a person's real work.** Every learner names one role and one real task at the
   screening conversation. The coach says honestly when AI is not the right answer.
2. **AI drafts, people decide.** Resume lines, introductions and stories that AI helps write are
   starting points. The learner checks every claim is true before using it.
3. **Every helper has an approval step.** The week 10 helper gathers inputs, checks them against
   the learner's rules, reports what it found, and pauses for a person to approve before
   anything changes.
4. **Protect people's data.** Learners keep personal, health and confidential information out of
   AI tools their employer hasn't approved.
5. **Only the learner confirms progress.** The website marks a week done only when the learner
   ticks the box themselves.

## In this repository

- New job-type tracks are saved as drafts and shown as drafts until a person reviews them.
- The `pathway prompt` command asks AI tools to mark uncertain lines with `CHECK:` so a reviewer
  can find them.
- Contributors say which parts of a pull request AI helped draft.

## The pattern for a first AI helper

| Step | What it does | Who decides |
|---|---|---|
| Gather | Collects the inputs the task needs | The helper |
| Check | Compares them with the learner's own rules | The helper |
| Report | Summarises what it found and what it suggests | The helper |
| Approve | Applies changes only after a yes | A person |
