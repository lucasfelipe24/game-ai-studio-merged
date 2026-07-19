#!/usr/bin/env bash
set -euo pipefail
mkdir -p vendor
if [[ ! -d vendor/game-creator/.git ]]; then
  git clone https://github.com/PlayableIntelligence/game-creator.git vendor/game-creator
  git -C vendor/game-creator checkout 4e64b83b5fe400b34ad3a484d9b4a6090b26d512
fi
if [[ ! -d vendor/Claude-Code-Game-Studios/.git ]]; then
  git clone https://github.com/Donchitos/Claude-Code-Game-Studios.git vendor/Claude-Code-Game-Studios
  git -C vendor/Claude-Code-Game-Studios checkout 984023ddac0d5e27624f2baacde6105e45de375f
fi
echo "Full upstream snapshots downloaded under vendor/. They are optional and not required by the merged benchmark core."
