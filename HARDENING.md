<!-- markdownlint-disable -->

# Hardening Report: cbrgm--mastodon-github-action/v2.2.7

> This file was generated automatically by the hardening agent.

**Policy SHA:** `374911c4be584df24e6da57af2d990570ef0f859`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **cbrgm--mastodon-github-action/v2.2.7** was hardened automatically. 1 finding(s) were identified and resolved across 1 iteration(s).

## Findings Fixed

### unpinned-uses (severity: high)

Docker action runs.image uses a mutable tag instead of a SHA digest: `image: 'docker://ghcr.io/cbrgm/mastodon-github-action:v2'`. Pin it to an @sha256:<digest> reference.

Locations:

- `action.yml:50`

## Iteration Notes

### Iteration 1

**Fixes applied:** unpinned-uses

**Notes:**

Pinned runs.image to docker://ghcr.io/cbrgm/mastodon-github-action:v2.2.7@sha256:cb3b5f8dce8d6fd52e7b1e2c4c7f381dd63f543fb686a1b98ead9e8d70c82b33 (same digest as the v2 tag; matches upstream_version). docker:// scheme preserved; args left unchanged.

