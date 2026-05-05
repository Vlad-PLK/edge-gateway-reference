# edge-gateway-reference v1.0.0

First public launch of `edge-gateway-reference`.

## What this release is

This is the first stable public cut of a hardened Nginx reverse-proxy reference stack for multi-site Docker edge operations.

The goal is not to publish a production snapshot.
The goal is to publish a reusable operating pattern with a clean public boundary.

## Highlights

- one documented Nginx edge layer for static sites, frontend apps, and backend/API routing
- versioned routing patterns under `conf.d/`
- environment-variable driven Compose reference with `.env.example`
- reduced container privileges and clearer runtime limits in the public stack
- ASCII architecture diagrams instead of synthetic promo visuals
- explicit `SECURITY.md`, `CONTRIBUTING.md`, `CODEOWNERS`, and Dependabot setup
- GitHub guardrails for sensitive-pattern detection, artifact rejection, markdown sanity, Compose validation, and Nginx linting

## Public hardening work included

- private and environment-specific details removed from the public surface
- certificate example paths normalized to a generic `/etc/edge-gateway/certs/` layout
- `.env` kept private while `.env.example` is tracked
- public launch documentation and LinkedIn handoff kit added

## Verification status

Verified on the release branch before tagging:
- `python3 scripts/check_markdown_links.py`
- `python3 scripts/ci_nginx_lint.py`
- `docker compose config`

## Repository

https://github.com/Vlad-PLK/edge-gateway-reference
