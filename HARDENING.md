<!-- markdownlint-disable -->

# Hardening Report: cbrgm--mastodon-github-action/v2.2.5

> This file was generated automatically by the hardening agent.

**Policy SHA:** `374911c4be584df24e6da57af2d990570ef0f859`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **cbrgm--mastodon-github-action/v2.2.5** was hardened automatically. 1 finding(s) were identified and resolved across 1 iteration(s).

## Findings Fixed

### unpinned-uses (severity: high)

The Docker action's runs.image points to a mutable tag instead of a SHA256 digest: `image: 'docker://ghcr.io/cbrgm/mastodon-github-action:v2'`. Whoever controls the registry tag can change the image the action runs. Pin it to a digest, e.g. `docker://ghcr.io/cbrgm/mastodon-github-action@sha256:<digest> # v2`.

Locations:

- `action.yml:50`

## Iteration Notes

### Iteration 1

**Fixes applied:** unpinned-uses

**Notes:**

Pinned runs.image to a digest, keeping the docker:// scheme and the tag written inline: docker://ghcr.io/cbrgm/mastodon-github-action:v2.2.5@sha256:5aa317495e11e249852bdc76b9a529df74fc3d0e58ad6984b63fb719af4417bd. Upstream points at the moving v2 tag. I used the v2.2.5 image tag instead, because it is the release this mirror was built from and the digest came from looking it up in the registry. The current v2 digest is sha256:cb3b5f8d…, which is different. Docker args are unchanged.

