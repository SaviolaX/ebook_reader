# Instructions for contributors and AI agents

- Read `PROJECT_CONTEXT.md` for design decisions, known quirks, verification
  status, and the roadmap. `README.md` is the user-facing documentation.
- Ask when requirements are unclear. Do not guess a book's markup: ask the
  owner for the relevant HTML when investigating a book-specific problem.
- Do not claim untested behavior works. Say what was tested and what still
  needs real-book or Windows verification. Qt tests can run with
  `QT_QPA_PLATFORM=offscreen`.
- Update `README.md` when user-facing features change, and update
  `PROJECT_CONTEXT.md` when decisions, verification status, or roadmap tasks
  change. Avoid duplicating feature lists.
- The owner chooses release numbers; use `bash release.sh <version>` rather
  than manually editing versions. Do not create a release without a request.
- When providing commands for the owner to run, use Git Bash on Windows.
  For new files use `cat > file << 'EOF'`; for edits use Python patch scripts
  (`uv run python - << 'EOF'`) that assert every pattern matches exactly once
  and write nothing if any pattern is missing.
- Provide a `git commit` command after changes unless the user asks you to
  commit them directly.
- Ask before changing the h3/h4 heading size order or removing the EBR_FRESH
  testing switch.
