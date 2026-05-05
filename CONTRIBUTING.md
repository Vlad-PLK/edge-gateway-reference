# Contributing

Thanks for improving this public infrastructure reference.

## Before opening a pull request

Run the local publication checks:

```bash
python3 scripts/check_markdown_links.py
python3 scripts/ci_nginx_lint.py
docker compose config
```

## Contribution rules

- keep examples generic and reusable
- do not commit real customer domains, live IPs, secrets, or certificate material
- prefer one config pattern per example file
- update docs when changing the public operating model
- keep runtime artifacts, logs, and local tool state out of git

## Pull request checklist

- [ ] tracked files are public-safe
- [ ] markdown links pass locally
- [ ] nginx syntax validation passes locally
- [ ] docs explain any new config pattern or guardrail
