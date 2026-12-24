#!/bin/sh
# Install a tagged version of the shared agent workflows into a project.
#
#   sh install.sh <tag> [project-dir] [--copy]
# Use --copy for checkouts without working directory symlinks.
set -eu

tag="${1:?usage: install.sh <tag> [project-dir] [--copy]}"
dest="${2:-.}"
mode="${3:-}"
if [ "$dest" = "--copy" ] && [ "$#" -eq 2 ]; then
    dest=.
    mode=--copy
fi
if [ "$#" -gt 3 ] || { [ -n "$mode" ] && [ "$mode" != "--copy" ]; }; then
    echo 'usage: install.sh <tag> [project-dir] [--copy]' >&2
    exit 2
fi
repo="${AGENT_WORKFLOWS_REPO:-https://github.com/deepconcern/agent-workflows.git}"

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git -c advice.detachedHead=false clone --quiet --depth 1 --branch "$tag" "$repo" "$tmp/src"
src="$tmp/src"

python3 "$src/scripts/install.py" "$dest" "$tag" "$mode"
