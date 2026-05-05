# Contributing

Thanks for improving this public infrastructure reference.

## Before opening a pull request

Run the local verification set:

```bash
docker compose config
python3 scripts/check_markdown_links.py
python3 scripts/ci_nginx_lint.py
```

## Contribution rules

- keep examples generic and reusable
- do not commit real customer domains, live IPs, secrets, or certificate material
- keep `.env` private and update `.env.example` when the public template changes
- prefer one config pattern per example file
- update docs when changing the operating model or security posture
- keep runtime artifacts, logs, and local tool state out of git

## Pull request checklist

- [ ] tracked files are public-safe
- [ ] `docker compose config` passes locally
- [ ] markdown links pass locally
- [ ] Nginx syntax validation passes locally
- [ ] docs explain any new config pattern or guardrail
