<!-- markdownlint-disable -->

# Hardening Report: cbrgm--mastodon-github-action/v2.2.8

> This file was generated automatically by the hardening agent.

**Policy SHA:** `374911c4be584df24e6da57af2d990570ef0f859`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **cbrgm--mastodon-github-action/v2.2.8** was hardened automatically. 1 finding(s) were identified and resolved across 1 iteration(s).

## Findings Fixed

### unpinned-uses (severity: high)

Docker action runs.image uses a mutable tag instead of a SHA digest: `image: 'docker://ghcr.io/cbrgm/mastodon-github-action:v2'`. Pin it to a digest, for example `docker://ghcr.io/cbrgm/mastodon-github-action@sha256:<digest> # v2`.

Locations:

- `action.yml:50`

## Iteration Notes

### Iteration 1

**Fixes applied:** unpinned-uses

**Notes:**

Pinned runs.image to docker://ghcr.io/cbrgm/mastodon-github-action:v2.2.8@sha256:4ddf2b3311fdacd11e3ae8cecf7e8a7886486b6128c1227bf89f7e3dc0811c2b. The v2 and v2.2.8 tags both resolve to this digest, and v2.2.8 matches upstream_version. I kept the docker:// scheme and left runs.args as they were.

