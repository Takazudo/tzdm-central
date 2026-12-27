// Verify a locally served synthetic set. Keep screenshots in fresh scratch.
import assert from "node:assert/strict";
import {mkdir} from "node:fs/promises";
import {chromium} from "playwright";

const [directory, port="3199"] = process.argv.slice(2);
assert(directory && /^\d+$/.test(port), "pass a new capture directory and optional port");
const origin = "http://127.0.0.1:" + port;
await mkdir(directory);
const browser = await chromium.launch({executablePath:process.env.CHROMIUM || "/usr/bin/chromium"});
try {
  for (const colorScheme of ["light", "dark"]) {
    for (const [width, height] of [[1440,900],[390,844]]) {
      const page = await browser.newPage({viewport:{width,height},colorScheme});
      const failures = [];
      page.on("pageerror",error=>failures.push(error.message));
      const capture = async name => page.screenshot({path:directory+"/"+width+"-"+colorScheme+"-"+name+".png"});
      await page.goto(origin+"/compare/#key=P061-Core&view=plugged");
      const stage = page.locator("#panels");
      const key = page.locator("#instrument");
      const mode = page.locator("#view");
      await page.reload();
      assert.equal(await key.inputValue(),"P061-Core");
      assert.equal(await mode.inputValue(),"plugged");
      await page.keyboard.press("Tab");
      assert(await page.locator("a:focus-visible").count());
      const bg = await page.evaluate(()=>getComputedStyle(document.body).backgroundColor);
      assert(await page.evaluate(()=>["--zd-bg","--zd-fg","--zd-accent","--zd-muted"].every(
        token=>getComputedStyle(document.body).getPropertyValue(token))));
      for(const id of ["P061-Core","P001-A","P106-Core","P130-B"]){
        await key.selectOption(id);
        for(const view of ["plugged","visual_evidence","cut","print"]){
          await mode.selectOption(view);
          await page.waitForFunction(([k,v])=>document.querySelector(".candidate img").src.endsWith(k+"-Compact-"+v+".svg"),[id,view]);
          const warning = page.locator("#cables");
          assert.equal(await warning.isVisible(), view==="plugged");
          if(view==="plugged"){
            const label=id.startsWith("P061")?"UP":id.startsWith("P106")?"G6":"CV";
            assert((await warning.innerText()).includes(label+" fully covered"));
          }
          const dimensions = await page.evaluate(async ()=>{
            const images = Array.from(document.querySelectorAll("figure img"));
            await Promise.all(images.map(img=>img.decode()));
            return images.map(img=>img.getBoundingClientRect().height);
          });
          assert.equal(dimensions.length,17);
          dimensions.forEach((h,i)=>assert.equal(h,view==="print" && i<2?600:514));
          assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
          assert(await stage.evaluate(el=>el.scrollWidth>el.clientWidth));
          if(view==="plugged" || id==="P061-Core")await capture(id+"-"+view);
          await stage.focus();
          await page.keyboard.press("End");
          await stage.evaluate(el=>el.scrollLeft=el.scrollWidth);
          assert(await stage.evaluate(el=>el.scrollLeft>0));
        }
      }
      // Check the contours themselves. A nested SVG with mm lengths can
      // retain the right sheet size while scaling its inner drawing by 96/25.4.
      const geometry = await page.evaluate(async()=>{
        const xml = await (await fetch(document.querySelector(".candidate img").src)).text();
        const sheet = new DOMParser().parseFromString(xml, "image/svg+xml").documentElement;
        document.body.append(sheet);
        const panel=sheet.querySelector("#metal").getBoundingClientRect();
        const bar=sheet.querySelector("#reference").getBoundingClientRect();
        sheet.remove();
        return [panel.height,bar.width];
      });
      assert(Math.abs(geometry[0]-128.5*96/25.4)<.1);
      assert(Math.abs(geometry[1]-50*96/25.4)<.1);
      await page.emulateMedia({media:"print"});
      const paper = await page.locator("figure img").first().boundingBox();
      assert(Math.abs(paper.height-150*96/25.4)<.1);
      assert(!await page.locator(".reference").first().isVisible());
      await page.emulateMedia({media:"screen"});
      for(const route of ["panels","project"]){
        await page.locator('a[href="/docs/'+route+'/"]').click();
        await page.waitForURL(origin+"/docs/"+route+"/");
        await page.locator("h1").first().waitFor();
        await capture(route);
        await page.goBack();
        await stage.waitFor();
        assert.equal(await key.inputValue(),"P130-B");
      }
      assert.deepEqual(failures,[]);
      console.log(width,height,colorScheme,bg,"PASS",browser.version());
      await page.close();
    }
  }
} finally {
  await browser.close();
}
