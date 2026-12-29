# Private rack runtime check

Use Node 24 and pnpm 11.5.2. From the repository root run
`pnpm --filter @tzdm/rack-private build` for an in-memory Worker bundle
or `pnpm --filter @tzdm/rack-private test` for Node and local workerd checks.
The Worker export resolves under Node and workerd only. It always returns an
empty, uncached 404. No route, binding, database, provider call or secret is
needed. The static build still publishes only doc/dist.

The npm pin [Better Auth 1.7.32](https://github.com/better-auth/better-auth/releases/tag/v1.7.32)
includes fixes since 1.7.31 for email OTP verification and cached session
expiry. The lockfile records the registry integrity. Only the Google provider
factory and cookie reader run on synthetic data. A cookie value alone proves
no identity. Local Miniflare matches root Wrangler's version of Miniflare
and blocks Worker egress. No provider login or persistence is tested.

## Adding tests

Run `node scripts/rack-checks.mjs` after the site build to include the
publication scan. The same command works before a build for focused checks.
Under this app, software/midi, software/trials and software/host-parity,
pair each source with a sibling like voice.test.mjs for voice.mjs. For
shared tests, add rack-tests.json at that module root with relative paths,
for example `{"src/voice.cpp":"test/native.test.mjs"}`. Every referenced
source and test must exist. All discovered .test.mjs files run once in
sorted order within each root. The built-in Worker check owns verify.mjs.

When software/packs exists, its runtime/check.mjs must handle --all in
one invocation. That runner owns complete pack enumeration, cached
compilation and deterministic checks per pack. Each suite has a three-minute
budget within the existing site job. Keep fixtures disposable and synthetic.
