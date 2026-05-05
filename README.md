# edge-gateway-reference

A public, sanitized reverse-proxy reference for agencies and operators who manage many websites behind one Dockerized edge layer.

This repository demonstrates how to structure a reusable Nginx gateway that can:
- serve static sites from a shared volume
- proxy branded frontend applications
- forward API traffic to backend services
- enforce validation and public-release hygiene around the infrastructure itself

## Why this repo matters

Small agencies and multi-project operators often outgrow one-app-per-host setups long before they outgrow the need for speed, consistency, and low operational overhead.

This stack is designed for that middle ground:
- one ingress layer for many properties
- repeatable routing patterns instead of one-off server snowflakes
- validation-before-reload as an operating rule
- public-safe documentation that can be shared without leaking live infrastructure details

## Outcomes

- Consolidates multiple websites behind one Nginx entry point
- Supports static delivery, frontend proxying, and backend/API routing
- Keeps host-based routing versioned and reviewable
- Separates public examples from private environment data
- Provides a strong portfolio/showcase artifact for infrastructure and agency operations work

## Architecture

![High-level edge flow](./docs/assets/edge-flow.svg)

![Container and network flow](./docs/assets/container-network-flow.svg)

```text
Internet
  -> HTTP/HTTPS entry point
     -> Nginx reverse proxy container
        -> static site directories
        -> upstream frontend containers
        -> upstream backend/API containers
```

## What’s in the repository

- `docker-compose.yml`
  Generic Docker Compose reference stack with placeholder-safe ports, mounts, and networks
- `nginx.conf`
  Base Nginx runtime configuration
- `conf.d/default.conf`
  Catch-all/default host behavior
- `conf.d/example-static-hub.conf`
  Example static-site hub with versioned route blocks
- `conf.d/example-frontend-proxy.conf`
  Example branded frontend proxy with gated admin path
- `conf.d/example-frontend-api.conf`
  Example split frontend/API routing pattern
- `conf.d/example-api-app.conf`
  Example app with API and websocket-friendly upstream routes
- `conf.d/example-spa.conf`
  Example single-page app proxy
- `DEPLOYMENT.md`
  Public deployment runbook
- `DEPLOYMENT_RULES.md`
  Naming, routing, and publishing conventions
- `PUBLIC_SANITIZATION_RECEIPT_2026-04-28.md`
  Record of the original public-hardening pass
- `PUBLICATION_GATE_RECEIPTS_2026-05-05.md`
  Final public-release verification receipt for the fresh main branch

## Quickstart

### 1. Prepare your environment

You need:
- Docker Engine with the Compose plugin
- DNS for the domains you intend to route
- A TLS certificate strategy appropriate for your environment
- A host firewall and backup strategy

### 2. Treat the repo as a reference template

Before first boot, review and adapt:
- `docker-compose.yml`
- `nginx.conf`
- `conf.d/*.conf`

Replace placeholder values for:
- domains
- upstream container names
- filesystem mounts
- certificate paths
- Docker network names

### 3. Validate the stack definition

```bash
docker compose config
```

### 4. Start the stack

```bash
docker compose up -d
```

### 5. Validate and reload Nginx

```bash
docker exec nginx-main-proxy nginx -t
docker exec nginx-main-proxy nginx -s reload
```

## Operations model

Treat this repository as a lightweight edge platform rather than a one-time setup.

Standard workflow:
1. Add or update a site config in `conf.d/`
2. Validate Compose and Nginx syntax
3. Reload the proxy only after a clean config check
4. Confirm the expected routing externally
5. Keep runtime artifacts and environment-specific notes out of git

Recommended habits:
- prefer one site per config file when practical
- use consistent slug naming for static paths
- remove stale config instead of layering temporary exceptions forever
- keep public examples sanitized and private runbooks private
- treat validation as part of every change, not an afterthought

## Security posture

This repository is intentionally public-facing, so the security story matters as much as the config.

Built-in posture:
- containerized ingress layer
- `no-new-privileges` enabled on services
- health checks for key containers
- read-only config mounts where appropriate
- public-safe placeholders instead of live infrastructure values
- runtime logs excluded from the public reference surface

Do not publish:
- live infrastructure IPs
- customer domain inventories that should remain private
- certificate material
- local user home paths
- runtime logs
- environment-specific backup or scratch files

See `DEPLOYMENT_RULES.md`, `SECURITY.md`, and `PUBLICATION_GATE_RECEIPTS_2026-05-05.md` for the current release baseline.

## Release highlights

- Multi-site scale: one Dockerized Nginx edge layer coordinating static sites, frontend apps, and backend/API upstreams through one versioned control plane
- Reliability pattern: config-first operations with validation before reload, container health checks, restart policies, and resource limits
- Public hardening: customer-specific routing examples were replaced with generic examples and the verification gate is documented in a dated receipt
- CI guardrails: GitHub Actions rejects sensitive patterns, tracked log/archive artifacts, broken markdown links, and invalid Nginx config
- Agency credibility: the repo explains the operating model, deployment conventions, and public-sharing rules clearly enough to support LinkedIn, proposal, and portfolio use

## Docs index

- [`DEPLOYMENT.md`](./DEPLOYMENT.md) — environment setup and rollout flow
- [`DEPLOYMENT_RULES.md`](./DEPLOYMENT_RULES.md) — naming, publishing, and config conventions
- [`SECURITY.md`](./SECURITY.md) — disclosure policy and public-release boundaries
- [`CONTRIBUTING.md`](./CONTRIBUTING.md) — contribution expectations for public changes
- [`PUBLICATION_GATE_RECEIPTS_2026-05-05.md`](./PUBLICATION_GATE_RECEIPTS_2026-05-05.md) — fresh public verification receipt

## Screenshot placeholders

These visual sections can be reused in a LinkedIn carousel, case study, or portfolio post.

### 1. High-level edge flow
![High-level edge flow](./docs/assets/edge-flow.svg)

Suggested caption:
Single ingress, many properties: one reverse proxy layer coordinating DNS, TLS, static delivery, and upstream application routing.

### 2. Container and network flow
![Container and network flow](./docs/assets/container-network-flow.svg)

Suggested caption:
A reusable topology pattern: one proxy gateway connected only to the networks each upstream service actually needs.

### 3. Social proof framing
Suggested caption:
Operational maturity is not just uptime. It is also the ability to sanitize, document, and present infrastructure clearly enough for public review.

## CI guardrails

This repository includes a GitHub Actions workflow at `.github/workflows/public-guardrails.yml` that blocks unsafe changes.

Current checks:
- sensitive-pattern denylist scan across tracked files
- tracked runtime/log artifact detection
- disposable-container Nginx syntax validation
- markdown link sanity for docs and repository markdown

### Local dry-run

```bash
python3 scripts/check_markdown_links.py
python3 scripts/ci_nginx_lint.py
docker compose config
```
