# Security policy

## Scope

This repository is a public infrastructure reference. It must not contain live credentials, private customer domains, certificate material, host-local operator notes, or environment-specific secrets.

## Security model for this repo

The repository is public by design, so the repo itself needs a clear release boundary.

Public-safe content:
- generic example hostnames
- reusable Nginx patterns
- deployment rules and operating guidance
- sanitized Compose and routing examples
- CI and release guardrails

Never commit:
- `.env` files
- real certificate or private key material
- live IP inventories unless intentionally public
- customer-specific routing maps
- host-local paths under personal home directories
- runtime logs, archives, or backup bundles

## Reporting a vulnerability

If you find a security issue in the public repository contents, report it privately before public disclosure.

Preferred path:
- open a private GitHub security advisory for this repository

If that is not possible, contact the maintainer directly with:
- affected file or path
- impact summary
- reproduction or explanation
- suggested remediation

## Disclosure expectations

Please give the maintainer reasonable time to verify and remediate the issue before publishing details.

## Maintainer response expectations

When a valid report lands, the maintainer should:
1. confirm scope
2. remove or rotate exposed material if needed
3. patch the repository surface
4. document the fix in the release record if the public surface changed materially

## Repository boundaries

Out of scope for this public repository:
- live production infrastructure state
- customer-specific topology or routing inventories
- private certificates, tokens, or secrets
- local operational notes and scratch artifacts
- internal incident history tied to private systems
