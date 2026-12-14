@AGENTS.md

## For Claude Code

- `AGENTS.md` above is the guide. Follow it.
- A subagent does not see this file. Put the rules it needs in its prompt:
  the "Where does this change go?" checklist, uv only,
  `--no-cov -p no:cacheprovider`, no `git stash`, no push.
- On the owner's machine, a Claude Code hook blocks any shell command that
  contains the words `git stash`, even in a quoted string. Write such text
  with the Write tool.
- Work in a pack also loads `src/packs/CLAUDE.md`.
