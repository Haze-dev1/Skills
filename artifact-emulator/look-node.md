# Step 3 with Node Playwright

Use this script in place of the Python one in `SKILL.md`'s step 3 when step 1's JSON line also held `node` and
`playwright`. Fill in its first lines and run it, never from a saved file, with

```bash
( cd / && HOME=/ NODE_OPTIONS= NODE_PATH= NODE_COMPILE_CACHE= NODE_DISABLE_COMPILE_CACHE=1 "<node>" - ) <<'EOF'
```

… `EOF`, where `<node>` is the path step 1 printed. The script itself writes only its screenshots, under `workDir`,
and prints the same JSON as the Python script: everything `SKILL.md` says after its script, about reading the result,
looking again, extending the script and stopping an earlier `serve`, applies to this one unchanged.

```javascript
const [COMMAND, SHELL_DIR, RUNTIME_DIR, WORK_DIR] = ["<command>", "<shellDir>", "<runtimeDir>", "<workDir>"]; // from step 1
const PLAYWRIGHT = "<playwright>"; // from step 1: Playwright is loaded from this full path and nowhere else
let SOURCE = "<a plain page: its .html file or folder, absolute>", EXTRA = [];
// made from a type, fill these in instead of SOURCE, and EXTRA = ["--contract", "<contract>", "--caps-from-meta"]:
const TYPE_FILES = "", PROJECT = ""; // the folder the read named; your project/ folder (both absolute)
// for another look (SKILL.md's "another slide" and "dark theme" bullets): selectors to click in the artifact; "dark" or "light"
const CLICKS = [], THEME = "";
const { spawn } = require("node:child_process"), { once } = require("node:events");
const fs = require("node:fs"), path = require("node:path"), readline = require("node:readline");

process.env.NO_PROXY ??= "127.0.0.1,localhost"; // the attach below is to this machine
delete process.env.NODE_OPTIONS;
const stop = (why) => (console.error(why), process.exit(1));
if (![PLAYWRIGHT, ...(TYPE_FILES || PROJECT ? [TYPE_FILES, PROJECT] : [SOURCE])].every((p) => p && path.isAbsolute(p)))
  stop("fill in PLAYWRIGHT, and SOURCE or both TYPE_FILES and PROJECT, with absolute paths");
if (TYPE_FILES) { // serve reads both folders itself: the type's page, your files at project/
  if (fs.readFileSync(path.join(TYPE_FILES, "index.html"), "utf8").slice(0, 5_000_000).includes("<!-- frame-runtime -->"))
    stop("that index.html is a copy of the served page, not the stored file: it cannot be shown here");
  [SOURCE, EXTRA] = [TYPE_FILES, [...EXTRA, "--project", PROJECT]];
}
// node's require finds modules only inside the checked Playwright (whose node side loads them no other way),
// and its optional add-ons are not asked for
const Module = require("node:module"), lookIn = Module._resolveLookupPaths;
const inside = (dir) => (dir + "/").startsWith(PLAYWRIGHT + "/");
Module._resolveLookupPaths = (...asked) => lookIn(...asked)?.filter(inside) ?? null;
process.env.WS_NO_BUFFER_UTIL = process.env.WS_NO_UTF_8_VALIDATE = "1";
const { chromium } = require(PLAYWRIGHT + "/index.js");
const out = fs.mkdtempSync(path.join(WORK_DIR, "look-")); // a fresh directory only you can write
// a line of the outline: role, name, state. No headings, paragraphs, other text, or links
const CLICKABLE = new RegExp(String.raw`^(\s*- )'?((?:listbox|option|tablist|tab|button|menu|menubar|menuitem\w*|radiogroup|radio|checkbox|switch|combobox|tree` +
  String.raw`|treeitem|toolbar|grid|gridcell|img)\b)(?: "((?:[^"\\]|\\.)*)")?((?: \[[^\]]*\])*)`);

(async () => {
  // serve starts the viewer, stand-ins for its services and a headless Chromium (window 1200x800),
  // prints ONE line of JSON, and stays in the foreground: never run it by hand
  const args = ["serve", path.resolve(SOURCE), "--shell-dir", SHELL_DIR, "--runtime-dir", RUNTIME_DIR, ...EXTRA];
  const serve = spawn(COMMAND, args, { stdio: ["ignore", "pipe", "inherit"] });
  const ended = once(serve, "exit");
  let failed = "";
  const bare = (text) => text.replace(/\?[^\s:)]*/g, ""); // addresses carry a long token query
  try {
    const first = once(readline.createInterface({ input: serve.stdout }), "line");
    const [line] = await Promise.race([first, ended.then(() => [""])]);
    if (!line) throw "serve did not start: its reason is in the lines above";
    const ready = JSON.parse(line);
    const browser = await chromium.connectOverCDP(ready.cdp); // attach; never launch your own
    const page = await browser.contexts()[0].newPage();
    const errors = [], noise = "Unrecognized Content-Security-Policy directive"; // the emulator's own header, on every page
    page.on("console", (m) => m.type() === "error" && !m.text().startsWith(noise) && errors.length < 50 &&
      errors.push(`${bare(m.text()).slice(0, 500)} [${bare(m.location().url || "").slice(0, 200)}]`));
    page.on("pageerror", (e) => errors.length < 50 && errors.push("uncaught: " + bare(e.stack || String(e)).slice(0, 700)));
    let url = ready.shellUrl;
    if (THEME === "dark" || THEME === "light") {
      await page.emulateMedia({ colorScheme: THEME }); // for a page that follows the system's setting
      url += (url.includes("?") ? "&" : "?") + "m=" + THEME; // the viewer's own theme
    }
    await page.goto(url);
    try { // the viewer marks 'ready' when the artifact has started, then drops its loading ring
      const started = () => (window.__frameEmulator?.diag()?.marks ?? []).some((m) => m.ev === "ready");
      await page.waitForFunction(started, null, { timeout: 15000 });
      await page.waitForFunction(() => !document.getElementById("loading"), null, { timeout: 1500 });
    } catch (e) {
      if (e.name !== "TimeoutError") throw e;
    }
    // the artifact itself: click, press keys or read inside this frame
    const artifact = page.frames().find((f) => f.url().startsWith(ready.contentOrigin + "/_f/"));
    try { // a design canvas says "Loading…" for a few seconds after 'ready'
      const drawn = () => !document.body.innerText.includes("Loading…");
      if (artifact) await artifact.waitForFunction(drawn, null, { timeout: 10000 });
    } catch {}
    await page.waitForTimeout(500); // 'ready' means started, not finished drawing
    const shots = [out + "/look.png"];
    await page.screenshot({ path: shots[0] });
    const marks = await page.evaluate(() => (window.__frameEmulator?.diag()?.marks ?? []).map((m) => m.ev));
    let outline = ""; // what can be clicked inside the artifact, to choose CLICKS from: roles, and names cut to 40 characters
    try {
      const lines = (await artifact.locator("body").ariaSnapshot({ timeout: 3000 })).split("\n").map((l) => l.match(CLICKABLE));
      outline = lines.filter(Boolean).map((m) => m[1] + m[2] + (m[3] ? ` "${bare(m[3]).slice(0, 40)}"` : "") + m[4]).join("\n").slice(0, 3000);
    } catch {}
    if (CLICKS.length && !artifact) errors.push("nothing was clicked: the artifact's frame was not found");
    if (artifact && CLICKS.length > 10) errors.push("only the first ten of CLICKS are tried in one run: run again for the rest");
    for (const [i, what] of (artifact ? CLICKS.slice(0, 10) : []).entries()) {
      try { // a click that does not work, or a picture that fails after it, ends the list
        await artifact.locator(what).first().click({ timeout: 5000 });
        await page.waitForTimeout(700);
        await page.screenshot({ path: `${out}/look-${i + 1}.png` });
      } catch (e) {
        errors.push(`click ${i + 1}, or the picture after it, did not work (${e.name}): ${String(what).slice(0, 100)}`);
        break;
      }
      shots.push(`${out}/look-${i + 1}.png`);
    }
    const seen = { screenshots: shots, contentOrigin: ready.contentOrigin, marks, errors, outline };
    console.log(JSON.stringify(seen, null, 2));
  } catch (e) {
    failed = typeof e === "string" ? e : bare(String(e?.stack ?? e)); // Playwright's own failure text can name the viewer's address
  } finally {
    serve.kill("SIGTERM");
    await Promise.race([ended, new Promise((r) => setTimeout(r, 10000))]);
  }
  failed ? stop(failed) : process.exit(0);
})();
```
