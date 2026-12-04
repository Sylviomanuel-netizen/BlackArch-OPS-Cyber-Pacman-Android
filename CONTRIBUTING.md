# Contributing

Contributions should be small, reviewable and tied to a specific upstream Pacman source revision.

## Before proposing a change

- Identify the exact upstream commit and patch context.
- Preserve upstream copyright and GPL notices.
- Keep frontend changes separate from libalpm changes.
- Explain configuration precedence and fallback behavior.
- Include tests for Unicode width, narrow terminals, color on/off, ASCII fallback, non-interactive output and legacy rendering.
- Include signature-policy and recovery regression tests when packaging behavior changes.
- Use disposable laboratory roots; do not run privileged experiments against a live system package manager.

## Review standard

Distinguish operator-reported results from independently reproduced tests. Do not claim upstream acceptance, official affiliation, production readiness or security certification without documented evidence.

Upstream contribution guidance: https://pacman.archlinux.page/submitting-patches.html