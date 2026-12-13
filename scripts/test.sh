#!/usr/bin/env bash
# Regenerate every example and run all verify gates.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 core/compose.py --brief briefs/pr-sandbox.json --blueprint checkpoint --theme dark  --out examples/pr-sandbox-checkpoint-dark.svg
python3 core/compose.py --brief briefs/pr-sandbox.json --blueprint checkpoint --theme light --out examples/pr-sandbox-checkpoint-light.svg
python3 core/compose.py --brief briefs/pr-sandbox.json --blueprint checkpoint --theme dark --variant blocked --out examples/pr-sandbox-blocked-dark.svg
python3 core/compose.py --brief briefs/pr-sandbox.json --blueprint checkpoint --theme light --variant blocked --out examples/pr-sandbox-blocked-light.svg
python3 core/compose.py --brief briefs/localcraft.json --blueprint storefront --theme light --out examples/localcraft-storefront-light.svg
python3 core/compose.py --brief briefs/localcraft.json --blueprint storefront --theme dark  --out examples/localcraft-storefront-dark.svg
python3 scripts/verify.py --brief briefs/pr-sandbox.json --theme dark  examples/pr-sandbox-checkpoint-dark.svg examples/pr-sandbox-blocked-dark.svg
python3 scripts/verify.py --brief briefs/pr-sandbox.json --theme light examples/pr-sandbox-checkpoint-light.svg examples/pr-sandbox-blocked-light.svg
python3 scripts/verify.py --brief briefs/localcraft.json --theme light examples/localcraft-storefront-light.svg
python3 scripts/verify.py --brief briefs/localcraft.json --theme dark  examples/localcraft-storefront-dark.svg
echo "TEST SUITE PASS"
