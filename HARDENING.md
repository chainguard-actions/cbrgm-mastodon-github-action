<!-- markdownlint-disable -->

# Hardening Report: cbrgm--mastodon-github-action/v2.2.7

> This file was generated automatically by the hardening agent.

**Policy SHA:** `d636be7e43ef829af6e853da6b3c7566db9f72fe`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **cbrgm--mastodon-github-action/v2.2.7** was hardened automatically. 1 finding(s) were identified and resolved across 1 iteration(s).

## Findings Fixed

### unpinned-uses (severity: high)

The Docker action's runs.image points to a mutable tag instead of a SHA256 digest: `image: 'docker://ghcr.io/cbrgm/mastodon-github-action:v2'`. Whoever controls the tag can repoint it to a different image. Pin it to a digest, e.g. `docker://ghcr.io/cbrgm/mastodon-github-action@sha256:<digest> # v2`.

Locations:

- `action.yml:49`

## Iteration Notes

### Iteration 1

**Fixes applied:** unpinned-uses

**Notes:**

Pinned runs.image to docker://ghcr.io/cbrgm/mastodon-github-action:v2.2.7@sha256:cb3b5f8d... (digest resolved via registry lookup; tag v2.2.7 matches the upstream release, docker:// scheme preserved). Docker args left unchanged.

