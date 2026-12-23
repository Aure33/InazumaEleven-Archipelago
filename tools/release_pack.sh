#!/usr/bin/env bash
# Replace the PopTracker pack of a published stable release with the one that shows the room minimaps (issue #158).
# CI has no ROM, so it publishes grey boxes. The minimaps come from the English ROM and never go into Git.
#   tools/release_pack.sh vX.Y.Z [--dry-run]     (ROM: IE1_ROM_EN, default: the research copy, see paths.py)
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

tag=${1:?usage: tools/release_pack.sh vX.Y.Z [--dry-run]}
archipelago=${ARCHIPELAGO:-$HOME/Coding/ArchipelagoRom/Archipelago}
rom=${IE1_ROM_EN:-$(cd research/scripts && python3 -c "import paths; print(paths.ROM_EN)")}

# The pack is made from the world's data: they must be those of the release.
if ! git diff --quiet "$tag" -- 'worlds/inazuma_eleven/*.py' worlds/inazuma_eleven/archipelago.json \
    tools/poptracker_pins.json; then
  echo "The world here is not the one of $tag: check out $tag first." >&2
  exit 1
fi

research/.venv/bin/python research/scripts/minimap.py render build/tracker_assets/minimaps "$rom"
"$archipelago/.venv/bin/python" tools/build_poptracker.py --require-minimaps
mkdir -p build/release
cp build/poptracker/inazuma_eleven.zip build/release/inazuma_eleven_poptracker.zip
if [[ "${2:-}" == "--dry-run" ]]; then
  echo "Not published: build/release/inazuma_eleven_poptracker.zip"
  exit 0
fi
gh release upload "$tag" build/release/inazuma_eleven_poptracker.zip --clobber
echo "Pack of $tag replaced."
