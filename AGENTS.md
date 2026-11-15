# Agent Guidelines for Proof of Work

## Project Overview

Proof of Work is an end-to-end guide to surviving the engineering job market in the AI era through project-based learning. The loop is learn, ship, prove. The repo slug is `proof-of-work` (formerly `project-based-learning`).

## Repository Structure

```
.
├── README.md                    # Landing page: pitch, loop, table of contents
├── guide/                       # Parts 00 to 07 of the guide
│   ├── 00-read-the-market.md
│   ├── 01-pick-your-lane.md
│   ├── 02-work-with-agents.md
│   ├── 03-project-ladder.md
│   ├── 04-ship-it.md
│   ├── 05-show-the-proof.md
│   ├── 06-get-hired.md
│   └── 07-stay-afloat.md
├── projects/                    # Worked project briefs
├── library/                     # Part 08: curated tutorial links
│   ├── README.md                # Index of domains with counts
│   ├── <domain>.md              # One file per domain
│   ├── learning-paths.md        # Role-based project sequences
│   └── LINK-AUDIT.md            # Report from scripts/check_links.py
├── scripts/
│   └── check_links.py           # Stdlib link checker for library/*.md
├── LICENSE.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── ROADMAP.md
├── AGENTS.md                    # This file
└── .github/
    ├── PULL_REQUEST_TEMPLATE.md
    ├── stale.yml
    ├── ISSUE_TEMPLATE/
    └── workflows/
        ├── links.yml            # Weekly link checking of library/
        └── welcome.yml
```

## Content Conventions

### Library tables

Tutorials live in `library/<domain>.md` as Markdown tables. Most use:

```markdown
| Difficulty | Project | What You'll Learn | Stack |
```

- Difficulty: 🟢 Beginner | 🟡 Intermediate | 🔴 Advanced
- Project: `[Name](url)`, linking directly to the tutorial
- Keep each domain's existing table shape (build-your-own-x and cs-fundamentals use their own columns)

### Guide and projects

- Guide chapters keep the exact file names listed above, because README links to them.
- No en or em dashes in copy. Use commas, colons or full stops.
- No emojis in headings.

## Automation

- Link checker: `.github/workflows/links.yml` runs weekly with lychee on `library/`.
- Local audit: `python scripts/check_links.py --json out.json` checks every URL in `library/*.md`; summarise the result in `library/LINK-AUDIT.md`.
- Welcome bot and stale bot as before.

## When Modifying This Repository

1. Keep library tables intact and in the right domain file.
2. Add a new domain as a new file in `library/` and list it in `library/README.md`.
3. Re-run the link audit after large library changes and refresh `library/LINK-AUDIT.md`.
4. Update README.md counts if the project count changes.
5. Update this file if the structure changes.

## Contact

Maintainer: mrigankad (mriganka.uiux@gmail.com)
