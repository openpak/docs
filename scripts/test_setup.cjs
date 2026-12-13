// Run after mkdocs build with Playwright and Chromium installed. No network or server.
const {chromium} = require("playwright");
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");
const site = path.resolve(process.argv[2] || "site");
const catalog = JSON.parse(fs.readFileSync(path.join(site, "assets/setup.json")));
(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROMIUM});
  try {
    const page = await browser.newPage();
    const errors = [];
    page.on("pageerror", e => errors.push(e.message));
    await page.route("**/*", route => {
      const url = new URL(route.request().url());
      if (url.origin !== "https://docs.openpak.org") return route.abort();
      let file = path.join(site, url.pathname);
      if (file.endsWith("/")) file += "index.html";
      return fs.existsSync(file) ? route.fulfill({path:file}) : route.abort();
    });
    await page.goto("https://docs.openpak.org/players/setup/first-session/");
    await page.waitForSelector("#setup-picker", {timeout:5000});
    for (const width of [320,768,1440]) {
      await page.setViewportSize({width,height:900});
      for (const choice of catalog.choices) {
        for (const key of ["device","os","cpu"]) {
          if (choice[key]) await page.selectOption("#setup-fields select[name="+key+"]", choice[key]);
        }
        const links = await page.locator("#setup-result a").evaluateAll(as => as.map(a => a.href));
        const guide = new URL(links[0]);
        assert.equal(guide.origin, "https://docs.openpak.org");
        const html = fs.readFileSync(path.join(site, guide.pathname, "index.html"),"utf8");
        if (guide.hash) assert(html.includes('id="'+guide.hash.slice(1)+'"'));
        assert.deepEqual(links.filter(l => l.startsWith("https://github.com/")),
          choice.files.map(f => "https://github.com/openpak/"+choice.repo+"/releases/download/"+choice.tag+"/"+f));
        assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), choice.device+" overflow at "+width);
      }
    }
    await page.selectOption("select[name=device]", "");
    assert.equal(await page.locator("#setup-result a").count(),0);
    assert.deepEqual(errors,[]);
    console.log(catalog.choices.length+" setup paths passed at three widths");
  } finally { await browser.close(); }
})().catch(err=>{console.error(err);process.exitCode=1;});
