<!-- AUTO-GENERATED: Guidance for AI coding assistants working on this repository -->
# Copilot / AI agent instructions for SamsungProject

Purpose
- Provide concise, repository-specific guidance so an AI agent can be immediately productive.

Repository snapshot (discoverable)
- This repo currently contains only: `README.md` and `LICENSE` at the repository root.
- There are no obvious language or build manifests (no `package.json`, `pyproject.toml`, `setup.py`, `go.mod`, `Cargo.toml`, etc.) in the repository root.

Top-level guidance (what to do first)
- Do not assume a language or framework. First, run a workspace search for common manifests and CI files (`package.json`, `pyproject.toml`, `requirements.txt`, `Makefile`, `Dockerfile`, `.github/workflows/*.yml`). If none are found, report that the repo is a placeholder and ask the maintainer how they want to proceed.
- Example command a human can run to help you (agent should ask before executing):
  - git status and a file-listing in root. If you need to look programmatically, search for manifest files.

How to behave when making changes
- Keep changes minimal and discoverable: open a draft PR or push to a clearly named branch (follow existing branch naming; current branch is `feature/dasha`).
- Add a concise commit message and include a short summary of intent. If adding new language tooling or scaffolding, create a small README update that explains why.

What is safe to add automatically
- Small documentation files (README updates, CONTRIBUTING, or this file) are safe.
- Scaffolding (project templates, package manifests) must be proposed first — open an issue or ask the repo owner for approval before adding large language-specific scaffolds.

Patterns & examples to follow (based on repository contents)
- Keep root small. This repo currently keeps only top-level metadata files. Match that minimal layout when adding files unless requested otherwise.

When you cannot discover required information
- Stop and ask a short, specific question. Example prompts:
  - "I couldn't find any build or language files. Do you want me to initialize a Node (package.json), Python (pyproject.toml), or other project scaffold?"
  - "Which CI provider and test command should I wire into `.github/workflows`?"

Cross-checks before proposing a PR
- Ensure the change is limited to the intended area (docs, scaffolding, single feature).
- Include a one-line test plan in the PR description (how to run and verify). If adding code, include at least one smoke test file.

Files to reference when summarizing or asking for guidance
- `README.md` — currently the only non-license file; update it when adding project structure.
- `LICENSE` — keep unchanged unless the project owner requests license changes.

If you are an agent invoked by an editor extension
- Be explicit in your commit messages about being an automated change (e.g., "chore: add copilot instructions (automated)").
- Prefer creating a draft PR rather than merging to main.

Feedback loop
- After making a discovery or proposing scaffolding, summarize findings in 3 bullets and ask one clear next question.

End
<!-- End of file -->