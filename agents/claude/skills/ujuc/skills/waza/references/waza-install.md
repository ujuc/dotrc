# waza Installation Guide

When waza is missing, only the evaluation is skipped; the caller's work continues.

## Install or update

`<dotrc>/scripts/install.sh --agents` (`<dotrc>` as in SKILL.md's How to invoke) runs this when `waza` is not on PATH:

```bash
curl -fsSL https://raw.githubusercontent.com/microsoft/waza/main/install.sh | bash
```

It installs to `/usr/local/bin` when writable, otherwise `$HOME/bin`; both are
on the dotrc `zshrc` path. Use 0.38.6 or later (`waza --version`); the BYOK
provider path needs at least 0.35.

With no release binary for the platform: `git clone https://github.com/microsoft/waza.git`,
then `make install` in it (Go 1.21+, npm), and put the `bin` directory under the path `go env GOPATH` prints on PATH.

## Launcher prerequisites

Installing the binary does not create `~/.claude/data/waza-workspace/`.
waza needs a `.waza.yaml` with relative `skills/` and `evals/` paths and matching
symlinks. The launcher only checks that the file exists, then runs waza from a
mirror outside `$HOME` (see the Contract in `SKILL.md`), so the workspace itself
can stay under `~/.claude/data/`.
Create it from the schema in the current
[upstream README](https://github.com/microsoft/waza/blob/main/README.md). The
format changes quickly, so dotrc does not generate it.

## Troubleshooting

**`waza: command not found` only inside an agent's Bash tool**: non-interactive
shells skip `~/.zshrc`. Put `export PATH="$HOME/bin:$PATH"` in `~/.zshenv`
(bash: `~/.bashrc`). The launcher also searches `$HOME/bin`, `/usr/local/bin`,
`/opt/homebrew/bin`, and GOPATH/bin.

## Uninstall

Run `command -v waza`, then remove what it printed, writing the absolute path:

```bash
rm -f <path printed by command -v waza>
```

The two data directories hold every baseline JSON, the judge log and the
hand-written `.waza.yaml`. Both are gitignored, so removing them cannot be
undone: ask the user first, and keep them unless the answer is yes
(`<home>` from `printenv HOME`):

```bash
rm -rf <home>/.claude/data/waza-workspace <home>/.claude/data/waza
```

`<dotrc>/scripts/install.sh --agents` installs waza again when it is missing
from PATH. The launcher's mirror, `${TMPDIR:-/tmp}/waza-run-<uid>`, holds only
copies and can be removed at any time.
