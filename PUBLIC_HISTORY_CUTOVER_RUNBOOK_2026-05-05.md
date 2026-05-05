# Public History Cutover Runbook — 2026-05-05

Goal: replace `origin/main` with the verified single-root public-ready tree after operator confirmation.

## Verified local inputs
- Fresh public-ready repo: local single-root export prepared and recorded in Mission Control deliverables.
- Backup bundle: private local rollback bundle recorded in Mission Control deliverables/activity.
- Remote repo: `https://github.com/Vlad-PLK/edge-gateway-reference`
- Current remote visibility: private

## Local verification already passed
- tracked sensitive scan: pass
- markdown links: pass
- `python3 scripts/ci_nginx_lint.py`: pass
- `bash scripts/ci_nginx_lint.sh`: pass
- `PUBLIC_BIND_IP=<your-public-bind-ip> docker compose config`: pass
- fresh repo root count: 1

## Destructive cutover command sequence
Run from the fresh local public-ready repo export recorded in Mission Control deliverables:

```bash
git remote add origin git@github.com:Vlad-PLK/edge-gateway-reference.git  # if needed
# OR ensure existing origin points to the target repo

git push --force origin main:main
```

## Immediate post-push verification
```bash
git ls-remote origin main
gh api repos/Vlad-PLK/edge-gateway-reference --jq '{visibility:.visibility, private:.private, default_branch:.default_branch, html_url:.html_url}'
```

## Rollback
- Restore from local bundle if needed:
```bash
git clone <private-backup-bundle-path> rollback-clone
```
- Or push the preserved historical branch/ref from the original repository if intentionally reverting.

## Session note
The destructive remote force-push was not executed inside this Hermès session because the terminal runtime blocked the confirmation-gated remote rewrite step.
