# Pathway Quarter

**One quarter. One target. Something real you built, running on your own work.**

Pathway Quarter is an open-source, twelve-week career and AI build program from
[Pathway Careers](https://www.sustainablecomms.com/pathwaycareers), a program of
[Sustainable Communications](https://www.sustainablecomms.com/). In one quarter a learner goes
from *knowing about* AI and job searching to *owning* results: a tailored resume, a network they
have started, interview stories they can tell, and one AI helper that does a real task from their
own work.

> Long enough to finish something. Short enough that you can't drift.
> — from [*A Quarter Is Enough*](https://futureofworkpwc.substack.com/p/a-quarter-is-enough), The Future of Work

## From the first cohort

> "This AI training was an eye-opener for me. It helped me see AI from a completely different
> perspective and understand how we can use it in practical ways to simplify our work, automate
> tasks, and improve productivity."
> — Elina, Senior Database Administrator

Elina came to her screening with one task she had always run by hand: a routine readiness check.
That is the method in one line: bring one real task, and leave with something running on it.

## About this repository

This repository holds the whole program as plain, editable content, and a small Python tool that
turns it into an accessible website any coach, cohort or organization can run for free.

## What makes it different

- **Human in the lead.** AI drafts, people decide. Every AI output is a starting point that a
  learner or coach reviews. The AI helper built in week 10 must pause for a person's approval
  before it changes anything.
- **Human-centered design.** Each learner starts from their own work, strengths and constraints.
- **Target-first learning.** Each learner brings one role they are aiming for and one real task.
  Learning attached to a real task compounds; learning without a target fades.
- **Adaptable to any job type.** Eleven job-type tracks ship with the program, from technology and
  public health to international development, accessibility and running your own business. A
  coach can add a new one in minutes.
- **Access for everyone.** Three ways in, including an emerging-market tier. No accounts, no
  tracking: learner progress stays in their own browser. Pages aim for WCAG 2.2 AA.

## The quarter

| Week | Phase | Focus | Build |
|---|---|---|---|
| 0 | Target | Screening conversation | A target statement agreed with your coach |
| 1 | Target | Your strengths, your direction | A strengths map with evidence |
| 2 | Target | SMART goals for one quarter | One quarter goal and three action goals |
| 3 | Target | Three target postings | Keywords highlighted across three real postings |
| 4 | Story | A resume that reads in seconds | A clean, reviewed first draft |
| 5 | Story | Impact bullets | Five Action, Result, Impact bullets |
| 6 | Story | Tailor to one posting | One application-ready resume |
| 7 | Network | Your 30-second introduction | Three versions, timed |
| 8 | Network | Advice conversations | Two conversations booked |
| 9 | Network | Your online presence | An updated profile and five personal requests |
| 10 | Build and launch | Build one AI helper for one real task | A working helper with a human approval step |
| 11 | Build and launch | Interview stories (STAR plus Reflect) | Five stories and a mock interview |
| 12 | Build and launch | Demo day and your next quarter | A demo, a sent application, a plan |

The full content, including coach moves and quiz questions, is in
[`pathway_quarter/content/program.yaml`](pathway_quarter/content/program.yaml).

## Quick start

You need Python 3.10 or newer.

```bash
git clone https://github.com/Ethioguy/pathway-quarter.git
cd pathway-quarter
python -m pip install -e ".[dev]"

pathway validate          # check the content
pathway build             # write the website to ./site
python -m http.server -d site 8000   # open http://localhost:8000
```

## Adapt it

**Edit the program.** Change `program.yaml` or `tracks.yaml`, then run `pathway validate`.
The build refuses content that breaks a rule, such as a quiz answer that points at no option.

**Add a job type.** Run `pathway new-track` and answer the questions with details from real
postings and conversations. New tracks are saved with `draft: true` and shown as drafts until a
person reviews them and removes that line.

**Draft a job type with AI, then review it.** Paste three real postings into a text file and run:

```bash
pathway prompt postings.txt --name "Supply chain"
```

This prints a prompt for any AI assistant. It asks the AI to mark anything uncertain with
`CHECK:` and to save the result as a draft. A person checks every line before it goes live.

## Publish your own copy

The included GitHub Actions workflow builds the site and publishes it to GitHub Pages on every
push to `main`. In your repository, open **Settings → Pages** and set **Source** to
**GitHub Actions**.

## Project layout

```
pathway_quarter/
  content/      program.yaml (the quarter) and tracks.yaml (job types)
  models.py     loading and validation rules
  build.py      renders the accessible static site
  cli.py        the `pathway` command
  templates/    the page template
  static/       styles, script and brand assets
tests/          pytest suite
docs/           accessibility and human-in-the-lead notes
```

## Contributing

Ideas, new job-type tracks, translations and accessibility fixes are welcome. See
[CONTRIBUTING.md](CONTRIBUTING.md). Please read the [Code of Conduct](CODE_OF_CONDUCT.md) and
report security issues as described in [SECURITY.md](SECURITY.md).

## License

- **Code:** [MIT License](LICENSE).
- **Program content** (`pathway_quarter/content/`): [CC BY 4.0](LICENSE-CONTENT.md). Reuse and
  adapt it with credit to Pathway Careers, Sustainable Communications.
- **Brand:** the Sustainable Communications name, logo and favicon are trademarks of
  Sustainable Communications LLC and are not covered by either license. If you run your own
  version, replace them with your own.

## Work with us

Pathway Careers runs this program one-to-one, in small cohorts and at an emerging-market rate.
Every way in starts with a screening conversation: bring your task, and we'll tell you honestly
whether an AI helper is the right answer for it.
[Book a screening conversation](https://www.sustainablecomms.com/pathwaycareers) ·
[Read The Future of Work](https://futureofworkpwc.substack.com/)

*Data-Driven, Sustainable Results.*
