# Deployment guide

This guide shows how to adapt the public reference stack into a private working deployment.

## Scope

Use this setup when you want one Nginx entry point to:
- serve static sites
- reverse proxy containerized web apps
- centralize host-based and path-based routing
- keep deployment edits reviewable in git

## Architecture diagrams

The repo now uses text-first diagrams instead of generated promo images.

See:
- `docs/architecture-ascii.md`

These diagrams are intentionally generic. Keep production-only topology details in private runbooks.

## Prerequisites

- Docker Engine with the Compose plugin
- DNS control for the domains you plan to route
- a TLS certificate strategy that fits your environment
- a host firewall and backup policy

## 1. Prepare the repository

Treat the clean clone as a reference template, not a drop-in production stack.

Start with:
```bash
cp .env.example .env
```

Review before first boot:
- `.env`
- `docker-compose.yml`
- `nginx.conf`
- `conf.d/*.conf`

Replace example values for:
- container names
- network names
- mounted content directories
- certificate locations
- domains and upstream targets

## 2. Define the proxy service

The Compose stack should expose the Nginx container on HTTP and HTTPS and mount:
- the main Nginx config
- a directory of site configs
- static content if needed
- certificate material if TLS terminates in Nginx

Validate the Compose file:

```bash
docker compose config
```

## 3. Add site configs

For each site, create or adapt one dedicated config under `conf.d/`.

Common patterns in this repo:
- static site served from a mounted directory
- reverse proxy to an upstream app container
- split routing where `/api` goes upstream and `/` serves a frontend
- websocket-friendly upstream routes for real-time features

Before reloading, validate syntax after the proxy container exists:

```bash
docker exec nginx-main-proxy nginx -t
```

## 4. Start the stack

Only do this after adapting the example configs and mounts to your environment.

```bash
docker compose up -d
```

After startup, confirm:
- the proxy container is healthy
- the expected ports are bound
- upstream containers are reachable on the expected networks

## 5. Operate safely

Recommended practices:
- keep `.env` private
- keep runtime logs out of git
- use private secrets management outside this repo
- avoid committing certificate material or host-specific notes
- test config changes before reloads
- publish sanitized examples, not production snapshots

## 6. Add a new website

Suggested workflow:
1. Duplicate the closest example config.
2. Replace hostnames and upstream names.
3. Run `docker compose config`.
4. Run `python3 scripts/ci_nginx_lint.py`.
5. Run `docker exec nginx-main-proxy nginx -t`.
6. Reload or redeploy the proxy.
7. Confirm HTTP and HTTPS routing externally.

## Troubleshooting checklist

If a site does not respond correctly:
- inspect `docker compose ps`
- inspect proxy container logs locally
- verify the upstream container is reachable on the expected network
- confirm the `server_name` matches DNS
- re-run `nginx -t` before reload

## Public repo boundary

This repository is for reusable patterns and safe examples.

Keep these elsewhere:
- real domains and customer inventories
- host-specific mount maps
- certificate issuance details tied to live systems
- incident notes and operator scratchpads
