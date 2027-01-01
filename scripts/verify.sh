#!/usr/bin/env bash
set -euo pipefail
sha256sum --quiet -c circuit/r01.sha256
node catalog/test.mjs
node catalog/central-parts.mjs --self-test
node catalog/where-used.mjs --check
python3 panels/export.py --check
node software/adapters/rack/art.mjs
node software/adapters/metamodule/art.mjs
pnpm test:contracts
pnpm test:dsp
pnpm test:engine
pnpm test:web
python3 prints/rings.py --check
python3 prints/lamp_rod.py --check
python3 signals/test.py
python3 signals/run.py --check
pnpm circuit:doctor
pnpm circuit:check
pnpm circuit:generate
pnpm check
pnpm build
node --test scripts/compose-playground.test.mjs
pnpm check:site
python3 -B -m prototype.index.build --check doc/dist
node prototype/index/navigation.mjs
node prototype/index/viewer.mjs
python3 -B -m prototype.pcb.check --all
node prototype/pcb/browser.mjs --dist doc/dist
node scripts/publication.mjs
node scripts/rack-checks.mjs
git diff --exit-code
pnpm exec wrangler deploy --dry-run
pnpm exec wrangler dev --local --port 8831 > /tmp/tzdm-worker-$$.log 2>&1 &
worker=$!
trap 'kill "$worker" 2>/dev/null || true' EXIT
curl --retry 25 --retry-connrefused --retry-delay 1 -fsS http://127.0.0.1:8831/ -o /dev/null
node scripts/browser.mjs
node scripts/viewer.mjs
node scripts/playground.mjs
node scripts/playground-entry.mjs
