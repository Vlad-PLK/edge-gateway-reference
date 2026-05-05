# edge-gateway-reference

![edge-gateway-reference banner](./docs/assets/repo-social-banner.svg)

Public reverse-proxy reference stack for operators who need one clean Nginx edge layer in front of multiple Dockerized websites and services.

This repository is intentionally public-safe. It shows the operating pattern, not a live environment snapshot.

## What this project is

edge-gateway-reference is a documented Nginx ingress pattern for small agencies, multi-site operators, and infra-minded freelancers who want:
- one edge gateway for many properties
- versioned host and path routing
- repeatable config review instead of ad hoc server edits
- a public reference they can share without leaking private topology

It covers three common delivery modes in one stack:
- static site delivery
- frontend application proxying
- backend and API routing

## What makes it strong

- clear separation between public examples and private runtime data
- validation-before-reload workflow
- read-only config mounts where practical
- reduced container privileges and resource limits in the reference Compose stack
- GitHub guardrails that reject common leaks and broken docs before merge

## Architecture

### Request flow

```text
                        edge-gateway-reference / request flow

  Internet
      |
      v
  +-----------+      +-------------------+      +---------------------------+
  | DNS + TLS | ---> | Nginx edge layer  | ---> | Route decision by host    |
  | strategy  |      | nginx-main-proxy  |      | and path                  |
  +-----------+      +-------------------+      +---------------------------+
                                                        |        |        |
                                                        |        |        |
                                                        v        v        v
                                                +-----------+ +--------+ +------+
                                                | Static    | | Front- | | APIs |
                                                | sites     | | ends   | | / WS |
                                                +-----------+ +--------+ +------+
```

### Container and network view

```text
                   edge-gateway-reference / container and network view

                      +-------------------------------------------+
                      |               Docker host                 |
                      |                                           |
                      |  +-----------------------------------+    |
Public :80/:443 ----> |  | nginx-main-proxy                  |    |
                      |  | - nginx.conf                      |    |
                      |  | - conf.d/*.conf                   |    |
                      |  | - read-only config mounts         |    |
                      |  +----------------+------------------+    |
                      |                   |                       |
                      |     +-------------+-------------+         |
                      |     |             |             |         |
                      |     v             v             v         |
                      |  static      frontend net    backend net  |
                      |  content     app containers   api services |
                      |  mounts      site-a-web       site-b-api   |
                      |                                           |
                      +-------------------------------------------+
```

For a reusable version of these diagrams, see `docs/architecture-ascii.md`.

## Repository contents

- `docker-compose.yml`
  Reference Compose stack with environment-variable driven mounts, resource limits, and reduced privileges
- `.env.example`
  Public-safe variable template for adapting the stack locally
- `nginx.conf`
  Base Nginx runtime configuration
- `conf.d/default.conf`
  Catch-all/default host behavior
- `conf.d/example-static-hub.conf`
  Example static-site routing pattern
- `conf.d/example-frontend-proxy.conf`
  Example frontend proxy with gated admin path
- `conf.d/example-frontend-api.conf`
  Example split frontend and API routing pattern
- `conf.d/example-api-app.conf`
  Example app with API and websocket-friendly routes
- `conf.d/example-spa.conf`
  Example single-page app proxy
- `DEPLOYMENT.md`
  Public deployment guide
- `DEPLOYMENT_RULES.md`
  Naming, routing, and publication rules
- `SECURITY.md`
  Disclosure policy and public-release boundaries
- `CONTRIBUTING.md`
  Contribution rules and local verification steps

## Quickstart

### 1. Clone and stage your local copy

```bash
git clone https://github.com/Vlad-PLK/edge-gateway-reference.git
cd edge-gateway-reference
cp .env.example .env
```

### 2. Adapt the reference values

Review and change:
- `.env`
- `docker-compose.yml`
- `nginx.conf`
- `conf.d/*.conf`

Replace example values for:
- hostnames
- upstream service names
- bind addresses
- mounted directories
- certificate locations
- Docker network names

### 3. Validate the stack definition

```bash
docker compose config
python3 scripts/check_markdown_links.py
python3 scripts/ci_nginx_lint.py
```

### 4. Start the stack

```bash
docker compose up -d
```

### 5. Validate the running proxy before reloads

```bash
docker exec nginx-main-proxy nginx -t
docker exec nginx-main-proxy nginx -s reload
```

## Operating model

Treat this as an edge control plane, not a one-off setup.

Suggested workflow:
1. Add or update one site config in `conf.d/`
2. Run Compose validation and Nginx syntax checks
3. Reload only after a clean validation pass
4. Verify external routing behavior
5. Keep private runtime notes and host-local artifacts out of git

Good habits:
- prefer one config file per site when practical
- keep naming predictable across hostnames, containers, and networks
- delete stale exceptions instead of stacking temporary fixes forever
- keep the public repo generic and move production specifics into private runbooks

## Security posture

This repo is designed to be inspectable in public without exposing private infrastructure.

Baseline controls in the reference stack:
- `no-new-privileges` on services
- `cap_drop: [ALL]` with only `NET_BIND_SERVICE` added back for the proxy
- read-only filesystems and tmpfs mounts where practical
- explicit memory, CPU, and PID limits in the Compose examples
- public-safe environment-variable templates instead of live host paths in docs
- CI checks for sensitive patterns, tracked artifacts, invalid Nginx config, and broken markdown links

Never publish:
- live customer domains that should remain private
- real IP inventories
- certificate or key material
- host-local user paths
- runtime logs or archives
- private operator notes

See `SECURITY.md` for the disclosure policy and repository boundaries.

## Release and collaboration

This repository is meant to be a strong public engineering artifact:
- understandable by a client or technical reviewer
- reusable by another operator
- safe to cite in proposals, GitHub profiles, and LinkedIn posts

If you want a polished launch package around the repo, see:
- `docs/linkedin/edge-gateway-reference-launch-kit-fr/`

## Local verification checklist

```bash
docker compose config
python3 scripts/check_markdown_links.py
python3 scripts/ci_nginx_lint.py
git status --short
```
