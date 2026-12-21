# Getting started

Only what the repo actually supports, verified against
`src/cheddar/cli.py` and `src/cheddar/webui/__main__.py` on
2026-12-14. Python 3.11+, stock `gpg` on PATH, SQLite. This is a
dev/demo walk, not a production deployment guide.

## Install and validate

```bash
python -m pip install -e .
python lint/run_all.py --examples --strict
# or: cheddar lint --examples --strict
python -m pytest
```

`cheddar lint` is a thin wrapper over `lint/run_all.py` and expects
a repository checkout or editable install.

## Run the loop walk

Global `--db` and `--keys` come before the subcommand. Every loop
subcommand prints one JSON object. The keys file is demo custody:
private keys in the clear, local only, never commit it.

```bash
cheddar --db walk.db --keys walk.keys.json found \
  --slug acme --name "Acme" \
  --mission-text "..." --vision-text "..."
cheddar --db walk.db --keys walk.keys.json add-human --title "VP"
cheddar --db walk.db --keys walk.keys.json add-agent \
  --title "Agent" --coordinator <position_id> --delegation "..."
cheddar --db walk.db --keys walk.keys.json dispatch \
  --from <position_id> --to <direct_report_id> --brief "..."
cheddar --db walk.db --keys walk.keys.json mailbox --position <id>
cheddar --db walk.db --keys walk.keys.json accept \
  --dispatch <id> --by <recipient_id>
cheddar --db walk.db --keys walk.keys.json return \
  --dispatch <id> --body "..." --signer <recipient_id>
```

Other real subcommands: `block`, `request-signature`, `sign`,
`kpi`, `measure`, `cascade`, `convert-intake`, `add-participant`,
`participant-act`, `sweep`. `cheddar --help` and
`cheddar <subcommand> --help` are the authority on flags; this page
does not duplicate them, so it cannot drift from them silently.

## Web UI, local

```bash
python -m cheddar.webui --db walk.db --keys walk.keys.json \
  --host 127.0.0.1 --port 8765
```

Stdlib serial HTTP server. The position switcher and `--verbose`
are dev conveniences, off or revisited for production. There is no
password store in the package; production SSO is a deployment
surface, not built here. Do not expose the demo UI publicly.

## Sweep

Expired loops auto-close only when the sweep runs: `cheddar --db
walk.db sweep` (check `--help` for its flags). Timer units exist in
`ops/` and are not installed by anything in this repo.
