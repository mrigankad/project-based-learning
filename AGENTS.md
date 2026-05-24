# Agent Guidelines for Project-Based Learning

## Project Overview

This repository is a curated encyclopedia of project-based tutorials spanning 20+ technology domains. It is designed to help learners build real applications from scratch rather than studying concepts in isolation.

## Repository Structure

```
.
├── README.md                    # Main content — 20+ domains, learning paths, 500+ projects
├── LICENSE.md                   # MIT License
├── CONTRIBUTING.md              # Contribution guidelines and format specs
├── CODE_OF_CONDUCT.md           # Community standards
├── SECURITY.md                  # Vulnerability reporting policy
├── AGENTS.md                    # This file
├── .gitignore                   # Ignore patterns
└── .github/
    ├── PULL_REQUEST_TEMPLATE.md
    ├── stale.yml                # Stale issue bot config
    ├── ISSUE_TEMPLATE/
    │   ├── Bug_report.md
    │   ├── Feature_request.md
    │   └── new_domain.md
    └── workflows/
        ├── links.yml            # Weekly link checking
        └── welcome.yml          # First-time contributor greetings
```

## Content Conventions

### README Format

All projects are listed in Markdown tables with these columns:

```markdown
| Difficulty | Project | What You'll Learn | Stack |
```

- **Difficulty:** 🟢 Beginner | 🟡 Intermediate | 🔴 Advanced
- **Project:** `[Name](url)` — must link directly to the tutorial
- **What You'll Learn:** One-line description of skills/knowledge gained
- **Stack:** Primary languages, frameworks, or tools

### Domains

Content is organized by domain, not just programming language. Current domains:
- Programming Languages
- AI / Machine Learning
- Web Development
- Mobile Development
- DevOps / Cloud / SRE
- Cybersecurity
- Blockchain / Web3
- Data Science / Analytics
- Game Development
- AR / VR / Spatial Computing
- IoT / Embedded / Robotics
- Database Systems
- Networking / Systems
- System Design / Architecture
- Quality Assurance / Testing
- UI/UX Design
- Technical Writing
- Competitive Programming

## Automation

- **Link Checker:** Runs weekly via GitHub Actions (`lychee`). Creates issues for broken links.
- **Welcome Bot:** Greets first-time issue openers and PR authors.
- **Stale Bot:** Marks issues as stale after 60 days of inactivity.

## When Modifying This Repository

1. Preserve the table format in README.md
2. Ensure links are accessible (no paywalls for core content)
3. Update the Table of Contents if adding a new domain
4. Run a markdown linter if available
5. Update AGENTS.md if the structure or conventions change

## Contact

Maintainer: mrigankad (mriganka.uiux@gmail.com)
