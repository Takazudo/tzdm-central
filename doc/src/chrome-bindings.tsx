// ADR-016 seam: registers the package's MDX components (EvidenceAnchor,
// EvidenceDetails, EvidenceFact, EvidenceTable, ComponentReferences,
// PackageModelViewer) with zudo-doc's chrome, so generated component pages
// can use them with no import. Referenced by `zfb.config.ts`'s
// `chromeBindingsModule`.
import { Island } from "@takazudo/zfb";
import { defineChromeBindings } from "@takazudo/zudo-doc/chrome-bindings";
import { circuitDocMdxExtras } from "@takazudo/zudo-circuit-doc/mdx-extras";
import PanelViewer from "./components/panel-viewer";

// zfb's island scanner accepts a component-map wrapper only in this
// Fragment-wrapped fixed-target shape.
function PanelViewerIsland() {
  return (
    <>
      <Island when="load">
        <PanelViewer />
      </Island>
    </>
  );
}

export const chromeBindings = defineChromeBindings({
  mdxExtras: { ...circuitDocMdxExtras, PanelViewer: PanelViewerIsland },
});
