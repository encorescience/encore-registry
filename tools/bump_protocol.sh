#!/usr/bin/env bash
# Moves this checkout to another version of encore-protocol: protocol.lock, and the `uses:` lines of the workflows
# that call encore-protocol's attempt.yml and papers.yml, which must name the same version, since a reusable
# workflow's version cannot come from a file (tests/test_protocol_pin.py).
#
#   tools/bump_protocol.sh v0.1.11
#
# encore-protocol's bump-registry.yml runs this when a version is tagged there, and opens the pull request.
set -euo pipefail

version=${1:?usage: tools/bump_protocol.sh vMAJOR.MINOR.PATCH}
[[ "$version" =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "error: $version is not a protocol version (vMAJOR.MINOR.PATCH)" >&2; exit 1; }
root=$(cd "$(dirname "$0")/.." && pwd)
url=${ENCORE_PROTOCOL_URL:-https://github.com/encorescience/encore-protocol.git}

if [ -z "${ENCORE_SKIP_TAG_CHECK:-}" ] && [ -z "$(git ls-remote --tags "$url" "refs/tags/$version")" ]; then
  echo "error: encore-protocol has no tag $version" >&2; exit 1
fi

echo "$version" > "$root/protocol.lock"
for wf in "$root"/.github/workflows/*.yml; do
  if grep -q 'uses: encorescience/encore-protocol/' "$wf"; then
    sed -E -i.bak "s#(uses: encorescience/encore-protocol/\.github/workflows/[a-z-]+\.yml@)[^[:space:]]+#\1$version#" "$wf"
    rm -f "$wf.bak"
  fi
done
echo "protocol: $root moved to $version"
