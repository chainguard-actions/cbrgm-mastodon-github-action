<!-- markdownlint-disable -->

# Hardening Report: cbrgm--mastodon-github-action/v2.2.6

> This file was generated automatically by the hardening agent.

**Policy SHA:** `374911c4be584df24e6da57af2d990570ef0f859`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **cbrgm--mastodon-github-action/v2.2.6** was hardened automatically. 1 finding(s) were identified and resolved across 1 iteration(s).

## Findings Fixed

### unpinned-uses (severity: high)

The Docker action's runs.image points to a mutable tag instead of a SHA digest: `image: 'docker://ghcr.io/cbrgm/mastodon-github-action:v2'`. Anyone who can push to that tag can change the code the action runs, and that code receives the Mastodon access token. Pin it to a digest, e.g. `docker://ghcr.io/cbrgm/mastodon-github-action@sha256:<digest> # v2`.

Locations:

- `action.yml:50`

## Iteration Notes

### Iteration 1

**Fixes applied:** unpinned-uses

**Notes:**

Pinned runs.image in action.yml to docker://ghcr.io/cbrgm/mastodon-github-action:v2.2.6@sha256:b985545147479d999ce0d59b799811f9de0065e8f0ba15905a3fe97386380562. I kept the docker:// scheme and the tag. I used the v2.2.6 tag, which matches upstream_version, instead of the floating v2 tag. v2 currently points to a different digest, which is probably a newer release. I left the args unchanged, since Docker args are passed as an argv array and can't be injected.

