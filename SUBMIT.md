# SUBMIT notes — One Word for Monday (parent agent)

- **Repo:** https://github.com/gokonk-7/one-word-monday-jack-20261130
- **Commit SHA:** see `git rev-parse HEAD` at submit time (code last changed in
  ce4a7210a3e5c71c9abf4ba5dd0e73df86d55d40; later commits only touch this file)
- **Chosen word:** `Wakeday` (7 bytes, no trailing newline)
- **Competition:** u-jackxyz72-one-word-for-monday-b652034d — "One Word for Monday", $2 pot
- **Deadline:** 1 Dec 2026 22:20 WIB / 15:20 UTC
- **Entry fee:** FREE (entryFeeUsd 0)

## Tests (all pass)

- `python3 test_entry.py` — PASS: entry.txt = 'Wakeday' (7 bytes, valid UTF-8,
  single word, no trailing newline, matches intended choice).
- `main.py` run standalone writes `Wakeday` to `$MAKEFUN_OUTPUT_DIR/entry.txt`
  (or `/output/entry.txt`); scorer prints the shortlist ranking — Wakeday 39,
  Primeday 38, Firstday 36, Dayone 34, Launchday 33, Freshday 32, Morrow 26.

## Repo state (verified)

- Public repo, About homepage
  https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d, topic
  `makefun`.
- Local HEAD == remote HEAD (ecea1705ba67ea64815237c79c956e6e0a2a9ffd).
- Tracked: `.gitignore`, `.makefun/owner.json`, `LICENSE`, `README.md`,
  `main.py`, `test_entry.py`. `kit/`, `kit.tar.gz`, `competition.json`,
  `requirements.json` are gitignored and NOT committed.
- `.makefun/owner.json` holds wallet DNoVgqbP8L88qf4JFVx5LjKABuQve5WxMBsJQ8EJcfQs.
- README carries all three make.fun badges with the exact URLs.

## NOT done yet (parent does these)

- Bundle transcripts, `makefun check`, and submit — none run by this builder.
- The Muse usage rows still need attaching by the top-level agent (a subagent
  cannot attach its own usage rows).
