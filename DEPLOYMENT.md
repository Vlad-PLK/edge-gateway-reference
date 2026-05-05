# Deployment Guide

This guide explains how to adapt the proxy stack in this repository for a fresh environment.

## Goals

Use this setup when you want one Nginx entry point to:
- serve static sites
- reverse proxy containerized web apps
- centralize host-based routing rules

## Architecture visuals

![High-level edge flow](./docs/assets/edge-flow.svg)

![Container and network flow](./docs/assets/container-network-flow.svg)

These diagrams are intentionally public-safe. Keep any production-only topology details in private runbooks, not in the public repository.

## Prerequisites

- Docker Engine with the Compose plugin
- DNS control for the domains you plan to route
- A certificate strategy appropriate for your environment
- A host firewall and backup strategy that match your operating model

## 1. Prepare the repository

Treat the clean clone as a reference template, not as a ready-to-run stack. Review these files before first boot:
- `docker-compose.yml`
- `nginx.conf`
- `conf.d/*.conf`

Replace or remove example values for:
- container names
- network names
- mounted content directories
- certificate locations
- domains and upstream targets

## 2. Define the proxy service

The Compose file should expose the Nginx container on HTTP/HTTPS and mount:
- the main Nginx config
- a directory of site configs
- static content, if applicable
- certificate material, if you terminate TLS in Nginx

Validate the Compose file:

```bash
docker compose config
```

## 3. Add site configs

For each site, create a dedicated config file under `conf.d/`.

Common patterns in this repo:
- static site served from a mounted directory
- reverse proxy to an upstream app container
- mixed routing where `/api` goes upstream and `/` serves a frontend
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
- upstream containers are reachable on the shared networks

## 5. Operate safely

Recommended practices:
- keep runtime logs out of git
- use environment-specific overrides or private secrets management
- avoid committing certificate material or host-specific mount paths
- test config changes before reloads
- publish sanitized examples, not production snapshots

## 6. Add a new website

Suggested workflow:
1. Duplicate the closest example config.
2. Replace hostnames and upstream names with values for the new site.
3. Validate Nginx syntax.
4. Reload or redeploy the proxy.
5. Confirm HTTP and HTTPS routing externally.

## Troubleshooting checklist

If a site does not respond correctly:
- inspect `docker compose ps`
- inspect proxy container logs locally
- verify the upstream container is reachable on the expected network
- confirm the `server_name` matches DNS
- re-run `nginx -t` before reload

## Public-repo note

If this repository is being shared publicly, keep operational runbooks that contain real domains, host paths, or customer notes in a separate private location.
