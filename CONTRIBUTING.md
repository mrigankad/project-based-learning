# Contributing to Proof of Work

Thank you for your interest in contributing! This repository exists because of people like you who share great learning resources. Proof of Work is a guide (`guide/`), a set of project briefs (`projects/`) and a curated tutorial library (`library/`).

---

## Before You Contribute

- [ ] The tutorial(s) you want to add **do not already exist** in the repository.
- [ ] Your tutorial is **freely accessible** (no paywalls for core content).
- [ ] The link is **working and accessible** at the time of submission.
- [ ] You have placed the tutorial under the **correct domain and difficulty level**.
- [ ] Your tutorial teaches by **building something from scratch**, not just explaining concepts.

---

## How to Add a Project

### 1. Fork & Branch

```bash
# Fork the repo on GitHub, then:
git clone https://github.com/YOUR_USERNAME/proof-of-work.git
cd proof-of-work
git checkout -b add/project-name-domain
```

### 2. Pick the Right Section

Browse `library/README.md` and open the domain file that fits best, for example `library/cybersecurity.md`. If no domain fits, propose a new file in your pull request.

### 3. Add Your Project

Use this exact format for single tutorials:

```markdown
| 🟢 | [Project Name](https://link-to-tutorial.com) | Brief one-line description | Primary Language/Framework |
```

For multi-part series:

```markdown
| 🟡 | [Project Name](https://link-to-part-1.com) | Description |
|    | - [Part 1: Title](https://link-to-part-1.com) |
|    | - [Part 2: Title](https://link-to-part-2.com) |
|    | - [Part 3: Title](https://link-to-part-3.com) |
```

**Difficulty Legend:**
- 🟢 **Beginner** - Little to no prior knowledge required
- 🟡 **Intermediate** - Requires familiarity with the language/technology
- 🔴 **Advanced** - Deep expertise and systems knowledge required

### 4. Update the Table of Contents (if needed)

If you're adding a new domain, create a new file in `library/` and add it to `library/README.md`.

### 5. Check your links

```bash
python scripts/check_links.py
```

### 6. Commit & Push

```bash
git add library/
git commit -m "Add: [Project Name] to [Domain] section"
git push origin add/project-name-domain
```

### 7. Open a Pull Request

- Use a **descriptive title**: `Add: Build a Rust WebAssembly Game to Game Dev section`
- Include a brief description of what the tutorial teaches.
- Confirm you have checked that the link works.

---

## What We're Looking For

### Great Additions

- Tutorials that teach by **building real, functional software**
- **Modern technologies** (AI agents, LLMs, Web3, Rust, Zig, etc.)
- Tutorials with **clear progression** (beginner → advanced)
- **Multi-part series** that dive deep into a topic
- Projects that result in a **portfolio-worthy deliverable**
- Free and open-access resources

### What We Avoid

- Pure theory without hands-on building
- Links to paid courses or gated content
- Low-quality or auto-generated tutorials
- Outdated technologies (unless historically significant)
- Duplicate submissions

---

## Improving Existing Content

You don't have to add new links to contribute! We also appreciate:

- **Fixing broken links** - The web changes; help us keep up.
- **Updating difficulty ratings** - If you think a project is misclassified, let us know.
- **Improving descriptions** - Clearer descriptions help learners choose.
- **Guide and project briefs** - Corrections and sharper advice in `guide/` and `projects/`.
- **Reorganizing** - If a section is getting unwieldy, suggest a better structure.

---

## Code of Conduct

This project adheres to a [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold this code.

**Be kind, be constructive, and remember: we all started as beginners.**

---

## Questions?

If you're unsure about anything, feel free to:

- Open an issue with the `question` label
- Start a discussion in the repository's Discussions tab

**Thank you for helping learners around the world build amazing things!**
