# Publication Gate Receipt — 2026-05-05

## Goal
Prepare the repository for immediate public publication as a sanitized infrastructure case study.

## Public-surface actions
1. Replaced customer-specific tracked vhost files with generic example configs.
2. Rewrote `docker-compose.yml` to a placeholder-safe reference topology.
3. Updated README and deployment docs to describe the repo as a reusable public template.
4. Added `SECURITY.md` and `CONTRIBUTING.md` for public governance.
5. Preserved release guardrails with tracked-file scanning, markdown checks, and disposable-container Nginx linting.
6. Exported a fresh single-root local public repo snapshot for direct publication.

## Verification checklist
- [x] `git status` clean on intended public branch
- [x] sensitive-pattern sweep on tracked files returns zero matches
- [x] `docker compose config` passes with a documentation-safe `PUBLIC_BIND_IP` override
- [x] `python3 scripts/check_markdown_links.py` passes
- [x] `python3 scripts/ci_nginx_lint.py` passes
- [x] `bash scripts/ci_nginx_lint.sh` passes
- [x] public history cutover completed with a single fresh root commit in the fresh local repo

## Verification evidence
- Fresh repo snapshot: exported locally for publication and attached in Mission Control deliverables.
- Branch: `main`
- Root commit count: `1`
- HEAD commit: read live with `git rev-parse HEAD` at publication time; Mission Control activity stores the verified session SHA.
- Repo status at verification: clean
- Current remote repo visibility: private (`https://github.com/Vlad-PLK/edge-gateway-reference`)

## Included public files
See `PUBLIC_SURFACE_INCLUDED_FILES_2026-05-05.txt`.

## Rollback note
- Original repo history was preserved locally before cutover work in a private rollback bundle recorded in Mission Control deliverables/activity.
- A direct force-push to `origin/main` was not executed in this session because the tool runtime blocked the destructive remote step pending fresh confirmation.
