# Public Sanitization Receipt — 2026-04-28

## Scope
Repository: `edge-gateway-reference`
Branch: `main`

## Applied changes
1. Sanitized tracked nginx conf + compose files by replacing:
   - private domains -> `*.example.com` placeholders
   - specific public/private IPs -> documentation-safe placeholders
   - host-specific local filesystem paths -> neutral paths
2. Removed tracked runtime artifacts from git index/history going forward:
   - `logs/access.log`
   - `logs/error.log`
   - `conf.d/mysmarttech.conf.bak_20260316_142259`
3. Removed private/legacy tracked conf files from public branch surface:
   - `conf.d/jpa-dashboard.conf`
   - `conf.d/meekapaws.conf`
   - `conf.d/transcendence.conf`
4. Hardened ignore rules:
   - `AGENTS.md`
   - `conf.d/*.ssl.conf`
   - `conf.d/*-ip.conf`

## Commits pushed
- `fa22271` — chore(public-release): sanitize nginx proxy configs and purge tracked runtime artifacts
- `ae0b3f4` — chore(gitignore): block private ops and env-specific nginx files

Push target: `origin/main`

## Verification receipts
### Sensitive string sweep (tracked files)
Checks run against current tracked files:
- private production domains => 0 matches
- legacy domain aliases => 0 matches
- known public/private infra IPs => 0 matches
- host-specific absolute paths => 0 matches

### Runtime log tracking check
- `git ls-files 'logs/*'` => no tracked log files

## Historical note
This receipt documents the initial sanitization pass that preceded the fresh public-history cutover.
On the final public branch, the tracked surface should be re-verified against the current publication gate receipt before publication.

## Required final hardening step
Fresh public publication requires a clean public-history cutover plus a current verification receipt.

## Rollback note
Immediate rollback available with:
- `git revert ae0b3f4`
- `git revert fa22271`
Or reset to pre-change SHA if needed in a private maintenance branch.
