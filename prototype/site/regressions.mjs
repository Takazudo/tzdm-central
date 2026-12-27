// Measure the selected panel before any Playwright action can auto-scroll it into view.
import assert from "node:assert/strict";

export async function regressions(browser, origin, base, inspect) {
  const failures = [];
  async function exercise(width, colorScheme) {
    const page = await browser.newPage({ viewport:{ width, height:width === 390 ? 844 : 900 }, colorScheme });
    page.setDefaultTimeout(9000);
    const id = width + "-" + colorScheme;
    const verify = (ok, name, metrics) => {
      console.log(id, name, JSON.stringify(metrics));
      if (!ok) failures.push(id + " " + name);
    };
    const shot = name => inspect(page, id + "-" + name);
    const pt = page.locator(".proto-view");
    const rail = pt.locator(".pt-stage");
    const menu = name => pt.getByRole("combobox", {name, exact:true});
    const button = name => pt.getByRole("button", {name, exact:true});
    const ready = () => pt.locator(".pt-count").waitFor();
    const visit = async path => {
      assert((await page.goto(origin + base + path)).ok());
      await ready();
    };
    const visible = async (variant, event) => {
      const bounds = await rail.evaluate((stage, v) => {
        const panel = stage.querySelector('img[src*="P107-' + v + '-"]').getBoundingClientRect();
        const clip = stage.getBoundingClientRect();
        return [Math.max(0, Math.min(panel.right,clip.right) - Math.max(panel.left,clip.left)),
          Math.min(panel.width,clip.width), panel.left - clip.left];
      }, variant);
      verify(bounds[0] >= bounds[1] - 1 && bounds[2] >= -1, event, bounds);
    };
    if (width === 800 || width === 801) {
      await page.goto(origin + "/docs/panels/");
      await page.locator(".pv").waitFor();
      const tokens = await shot("panels");
      await page.goto(origin + "/docs/project/");
      assert.deepEqual(await shot("project"), tokens);
    }
    await visit("p107/?variant=A&layout=Play&compare=variants&scale=4&view=plugged");
    await pt.locator(".pt-report summary").first().waitFor();
    await visible("A", "direct A");
    await rail.evaluate(r => { r.scrollLeft = r.scrollWidth; });
    await menu("Version").selectOption("B");
    await visible("B", "select B");
    await rail.scrollIntoViewIfNeeded();
    await rail.locator("img").last().evaluate(img => img.decode());
    await shot("select");
    await page.reload();
    await ready();
    await visible("B", "reload B");
    await menu("Front").selectOption("Compact");
    await menu("px / mm").selectOption("6");
    await menu("Drawing").selectOption("cut");
    await visible("B", "rescale B");
    await menu("Compare").selectOption("layouts");
    await visible("B", "layouts B");
    await menu("Compare").selectOption("variants");
    await visible("B", "variants B");
    await rail.locator("figcaption a").nth(1).click();
    await page.waitForURL(url => url.searchParams.get("variant") === "A");
    await pt.locator(".pt-count").filter({hasText:"P107-A"}).waitFor();
    const params = new URL(page.url()).searchParams;
    verify(params.get("compare") === "variants" && params.get("view") === "cut" &&
      params.get("scale") === "6" && params.get("layout") === "Compact", "caption state", params.toString());
    await visible("A", "caption A");

    await visit("?q=Dwell");
    await button("Reset filters").click();
    const add = pt.locator('.pt-option [data-pick="P001-A-Compact"]');
    await add.focus();
    // Put the still-visible trigger near the fold before the basket grows.
    await add.evaluate(b => window.scrollBy(0, b.getBoundingClientRect().top -
      (innerWidth === 390 ? 684 : innerHeight - 118)));
    console.log(id,"before add",await add.boundingBox());
    await page.keyboard.press("Enter");
    await pt.locator(".pt-basket strong").filter({hasText:"Selected · 1"}).waitFor();
    const focus = await add.evaluate(b => {
      const {top,bottom,left,width,height} = b.getBoundingClientRect();
      return {top,bottom, active:b === document.activeElement,
        exposed:document.elementFromPoint(left + width/2, top + height/2) === b,
        complete:top >= 0 && bottom <= innerHeight};
    });
    verify(focus.active && focus.complete && focus.exposed,"keyboard add",focus);
    await shot("focus");
    await button("Clear set").click();
    await pt.getByRole("link",{name:"Dwell Steps",exact:true}).click();
    await pt.locator(".pt-tools [data-pick]").click();
    const chosen = new URL(page.url()).searchParams.get("set");
    assert.equal(chosen,"P001-Core-Compact");
    const checkSet = async (value, name, path) => {
      await page.waitForURL(url => url.pathname === base + path);
      await pt.locator(path ? ".pt-tools [data-pick]" : ".pt-study").first().waitFor();
      const text = await pt.locator(".pt-basket strong").innerText();
      verify(new URL(page.url()).searchParams.get("set") === value &&
        text.startsWith("Selected · " + (value ? 1 : 0)), name, text);
    };
    await page.goBack();
    await checkSet(chosen,"Back to index","");
    await page.goForward();
    await checkSet(chosen,"Forward to detail","p001/");
    await pt.getByRole("link",{name:"All instruments",exact:true}).click();
    await checkSet(chosen,"All instruments","");
    await button("Clear set").click();
    await page.goBack();
    await checkSet(null,"Back after clear","p001/");
    await page.route("**/prototype-data/P004-B-Compact-visual_evidence.svg",
      r => r.fulfill({status:404,body:""}));
    await visit("p004/?variant=B&compare=one");
    const fallback = rail.getByText("Drawing unavailable");
    await fallback.scrollIntoViewIfNeeded();
    const box = await fallback.boundingBox();
    verify(box.width >= 100 && box.height < 100,"missing drawing",box);
    await shot("missing");
    await page.close();
  }
  for (const theme of ["light","dark"]) {
    for (const width of [390,800,801,1440]) await exercise(width,theme);
  }
  assert.deepEqual(failures, []);
}
