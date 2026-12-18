# Contributing to Pathway Quarter

Thank you for helping more people finish something real in a quarter. Contributions of every
size are welcome: a clearer sentence, a new job-type track, a translation, an accessibility fix
or a code improvement.

## Our working principles

1. **Human in the lead.** Anything AI helped you write must be reviewed by you before you open a
   pull request. Say in the pull request which parts AI drafted.
2. **Human-centered.** Test changes with the people who will use them when you can: learners,
   coaches, screen-reader users.
3. **Original and shareable.** Only contribute content you wrote or have the right to share under
   CC BY 4.0. Don't paste material from other programs, courses or paid workbooks.
4. **Plain language.** Short sentences, everyday words, no jargon without an explanation.

## Adding a job-type track

1. Collect three real, current job postings for the job type.
2. Run `pathway new-track`, or copy a block in `pathway_quarter/content/tracks.yaml`.
3. Use the postings' own keywords. Keep examples clearly illustrative and never about real,
   named people.
4. Leave `draft: true` in place. A maintainer removes it after review.

## Making a change

```bash
python -m pip install -e ".[dev]"
pathway validate
pytest
ruff check .
pathway build && python -m http.server -d site 8000
```

Check the page with a keyboard only, and with a screen reader if you can, before opening a pull
request. Describe what you changed and why, and add screenshots for visual changes.

## Reporting a problem

Open an issue with what you expected, what happened, and the steps to see it. For security
issues, follow [SECURITY.md](SECURITY.md) instead.
