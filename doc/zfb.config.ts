import { defineConfig } from "zfb/config";
import { zudoDoc } from "@takazudo/zudo-doc/config";

// The one config file for this project's doc site (@takazudo/zudo-doc). It
// must stay free of `node:*` imports and must not import `circuit.config.ts`
// (epic #1 Config contract, item 4): `zfb.config.ts` is evaluated through
// esbuild with `--platform=neutral`, a graph the circuit config never joins.
const site = zudoDoc({
  siteName: "tzdm",
  siteUrl: "https://tzdm.zudolab.dev",
  trailingSlash: true,
  favicon: {
    svg: "/favicon.svg",
    ico: "/favicon.ico",
    png32: "/favicon-32x32.png",
    png16: "/favicon-16x16.png",
  },
  metaTags: {
    description: true,
    keywords: false,
    ogImage: "/img/social-card.png",
    ogSiteName: true,
    twitterCard: "summary_large_image",
  },
  home: { image: { src: "/tzdm-logo.svg", width: 2023, height: 1000, alt: "tzdm logo: a bird chasing seven fish, beside the letters tzdm" }, imageLayout: "large", introMarkdown: "**[Play a first patch](/docs/playground/)** — move one cable and hear a triangle change shape. Or **[try the six-module browser rack](/playground/)** and build your own patch.\n\nTakazudo Modular is a set of small synthesizer modules. Browse the [module index](/docs/project/), or look at all front panels in the [panel viewer](/docs/panels/). Find [shared parts](/docs/project/catalog/), [shared circuits](/docs/architecture/shared-circuits/), [dimensions](/docs/architecture/dimensions/) and the [open holds](/docs/verification/holds/) of all modules.", sitemapHeading: "Explore tzdm" },
  // Required by the v1 asset URLs (FOOTPRINT_ASSET_BASE / MODEL_ASSET_BASE
  // in the package are root-absolute) — this already is the default, kept
  // explicit so it is never accidentally changed.
  base: "/",
  // ADR-020: templates set the locale explicitly.
  defaultLocale: "en",
  // Graphite is zudo-doc's default look; the allowlist keeps the other packs out of the build.
  themePack: "graphite",
  themePacks: ["graphite"],
  llmsTxt: true,
  cjkFriendly: true,
  dynamicPageTransition: true,
  docHistory: false,
  assetViewer: true,
  strictContentBridge: true,
  docSources: [],
  // These routes exist only for the default docsDir and never inside an
  // archived version directory; this project has no `versions` config, but
  // the prefixes stay explicit so a later version addition does not 404 them.
  defaultLocaleOnlyPrefixes: [
    "/docs/components/",
  ],
  chromeBindingsModule: "./src/chrome-bindings.tsx",
  headerNav: [
    {
      label: "Project",
      path: "/docs/project",
      categoryMatch: "project",
      children: [
        { label: "Module index", path: "/docs/project", categoryMatch: "project" },
        { label: "Playground", path: "/docs/playground", categoryMatch: "playground" },
        { label: "Panel viewer", path: "/docs/panels", categoryMatch: "panels" },
        { label: "Prototype", path: "/docs/prototype", categoryMatch: "prototype" },
        { label: "Prototype panel viewer", path: "/docs/prototype/panels" },
      ],
    },
    { label: "Architecture", path: "/docs/architecture", categoryMatch: "architecture" },
    { label: "Research", path: "/docs/research", categoryMatch: "research" },
    { label: "Decisions", path: "/docs/decisions", categoryMatch: "decisions" },
    { label: "Verification", path: "/docs/verification", categoryMatch: "verification" },
    {
      label: "Components",
      path: "/docs/components",
      categoryMatch: "components",
      children: [
        { label: "Catalog & Records", path: "/docs/components", categoryMatch: "components" },
      ],
    },
  ],
  headerRightItems: [
    { type: "component", component: "theme-toggle" },
    { type: "component", component: "search" },
  ],
  footer: {
    links: [],
    copyright: "Built with zudo-circuit-doc on zudo-doc.",
  },
});

site.plugins = [...(site.plugins ?? []), { name: "./src/content/docs/prototype/site.mjs" }];

// zfb's source-level `linkValidation` (which zudoDoc() switches on) only sees
// anchor ids written as a literal `id` on an intrinsic element, never the id a
// component such as the generated pages' `<EvidenceAnchor>` renders — so it
// warned "broken link: #fact-…" / "#src-…" for every in-page evidence link
// (#52, #68). The built-HTML scan in `pnpm check:site` (`check:links
// --strict-anchors --strict-broken`) sees rendered ids and checks every page,
// and `resolveMarkdownLinks` still warns on unresolvable `.md` links, so the
// source-level check adds nothing but noise here.
delete site.markdown?.features?.linkValidation;

export default defineConfig(site);
