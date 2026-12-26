# tzdm brand assets

The docs site uses the approved hub constellation social card and the matching
tzdm mark. Source files live here; published files live under `doc/public/`.

## Files

| File | Contents |
| --- | --- |
| `source/social-card.svg` | Approved 1200 × 630 path-only OGP source (`01-hub-constellation`) |
| `source/render-social-card.cjs` | Rasterizes the SVG to the committed opaque PNG |
| `../public/img/social-card.png` | 1200 × 630 opaque PNG for `og:image` and `twitter:image` |
| `../public/tzdm-logo.svg` | Home page logo: the Takazudo Modular bird and fish with the tzdm letter panel, white on black, path-only |
| `../public/favicon.svg` | `#111111`, or `#ffffff` under `prefers-color-scheme: dark` |
| `../public/favicon.ico` | Black mark on white backing, frames 16/32/48 |
| `../public/favicon-16x16.png`, `favicon-32x32.png` | Black mark on white backing, exact sizes |

The SVG favicon is adaptive. Raster favicons keep a white backing so they stay
readable in clients that ignore `prefers-color-scheme`.

## Regenerating the social-card PNG

Normal docs builds use the committed PNG and need none of these tools.

From the repository root, install the optional rendering tools into a temporary
directory:

```sh
tzdm_social_tools="$(mktemp -d)"
npm install --prefix "$tzdm_social_tools" --no-save --package-lock=false \
  @resvg/resvg-js@2.6.2 sharp@0.35.6
NODE_PATH="$tzdm_social_tools/node_modules" node doc/brand/source/render-social-card.cjs
git diff --exit-code -- doc/public/img/social-card.png
```

The renderer reads `source/social-card.svg`, rasterizes it at 3600 px wide with
resvg, then uses sharp to remove the alpha channel, resize to 1200 px wide and
encode the opaque PNG at compression level 9. Rendering writes only
`doc/public/img/social-card.png`.
