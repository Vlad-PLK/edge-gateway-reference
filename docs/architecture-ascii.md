# ASCII architecture reference

These diagrams replace the old marketing-style visuals with plain, reviewable operator diagrams.

## 1. Request flow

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

Design note:
- keep this public version generic
- keep real domains, upstream names, and host inventories in private runbooks

## 2. Container and network view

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

## 3. Change workflow

```text
operator change
    |
    v
edit conf.d/<site>.conf
    |
    +--> docker compose config
    |
    +--> python3 scripts/ci_nginx_lint.py
    |
    +--> docker exec nginx-main-proxy nginx -t
    |
    +--> reload only after clean validation
    |
    v
external smoke test
```

## 4. Public release boundary

```text
private runtime truth                    public repo surface
---------------------                    ------------------
real domains                             example.com hosts
real bind addresses                      documentation-safe placeholders
real certificate paths                   generic certificate layout
real logs and incidents                  no tracked logs or archives
real customer notes                      reusable operating rules only
```
