<!-- markdownlint-disable -->

# Hardening Report: cbrgm--mastodon-github-action/v2.2.6

> This file was generated automatically by the hardening agent.

**Policy SHA:** `d636be7e43ef829af6e853da6b3c7566db9f72fe`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **cbrgm--mastodon-github-action/v2.2.6** was hardened automatically. 1 finding(s) were identified and resolved across 1 iteration(s).

## Findings Fixed

### unpinned-uses (severity: high)

The Docker action's runs.image points to a mutable tag, not a SHA256 digest: `image: 'docker://ghcr.io/cbrgm/mastodon-github-action:v2'`. Pin it to an @sha256:<digest> reference.

Locations:

- `action.yml:50`

## Iteration Notes

### Iteration 1

**Fixes applied:** unpinned-uses

**Notes:**

Pinned runs.image to docker://ghcr.io/cbrgm/mastodon-github-action:v2@sha256:b985545147479d999ce0d59b799811f9de0065e8f0ba15905a3fe97386380562. The registry returns this same digest for the v2 and v2.2.6 tags. The Docker args are unchanged: the runner passes them as an argv array with no shell, so they can't be injected.

