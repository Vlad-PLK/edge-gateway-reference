# Deployment Rules

These rules keep the proxy repository maintainable and safe to share.

## 1. Prefer generic, reusable configuration

Public-facing documentation and examples should use:
- placeholder domains such as `example.com`
- placeholder upstream names such as `app:80`
- neutral filesystem paths such as `/srv/static-sites`

Avoid embedding personal or customer infrastructure details in tracked docs.

## 2. Separate public examples from live operations

Keep these private or ignored:
- runtime logs
- scratch directories
- deployment stamps
- backup config snapshots
- customer-specific test notes
- local tool state

## 3. Static-site naming convention

Use URL-safe hyphen-case for route slugs.

| Item | Standard | Example |
|------|----------|---------|
| URL path | hyphen-case | `/example-site/` |
| Nginx location | hyphen-case | `location /example-site/` |
| Static directory | hyphen-case | `example-site/` |
| Frontend base path | hyphen-case with slashes | `/example-site/` |

### Slug helper

```bash
echo "Example Site" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g; s/^-+//; s/-+$//'
```

## 4. Nginx config conventions

- keep one site per config file when practical
- use clear comments for static vs upstream sections
- validate syntax before reload
- remove stale config blocks instead of stacking temporary edits forever
- prefer Docker DNS + named upstream variables when proxying to containers

Example static route pattern:

```nginx
location /example-site/ {
    root /usr/share/nginx/html;
    index index.html;
    try_files $uri $uri/ =404;
}
```

Example reverse proxy pattern:

```nginx
location / {
    set $app_upstream http://app:80;
    proxy_pass $app_upstream;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
}
```

## 5. Git hygiene

Before publishing:
- remove tracked logs from the index
- review `git status` for local-only files
- verify `.gitignore` covers operational artifacts
- avoid committing backups, certs, or temporary exports
- run the publication gate checks and save the receipt

## 6. Verification

For a fresh clone, validate in this order:
1. Adapt or remove example domains, mounts, and networks that do not exist in your environment.
2. Run Compose validation before first boot.
3. Start the stack.
4. Validate Nginx inside the running proxy container.

```bash
docker compose config
docker compose up -d
docker exec nginx-main-proxy nginx -t
```

For public release preparation, also review the tracked surface for:
- real IP addresses
- real domains that should stay private
- user home directories
- customer-specific content
- accidental credentials or certificate material
