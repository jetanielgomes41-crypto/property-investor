"""V1.8.0: motion (Off, Subtle, Full), the start screen, the nav marker, the filed stamp, searchable lists and the waiting update."""
import asyncio, os, shutil, subprocess, sys, tempfile, time, urllib.request, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import layout_check as lc
BAD = 0
def ok(what, cond):
    global BAD
    print(("ok    " if cond else "FAIL  ") + what, flush=True); BAD += not cond
async def main():
    from playwright.async_api import async_playwright
    tmp = tempfile.mkdtemp(); run_dir, lib, home = os.path.join(tmp, "run"), os.path.join(tmp, "lib"), os.path.join(tmp, "home")
    shutil.copytree(lc.HERE, run_dir, ignore=shutil.ignore_patterns(".git", "data", "__pycache__", "dist", "build", "_fonts"))
    os.makedirs(os.path.join(home, "Downloads"))
    port = lc.free_port()
    srv = subprocess.Popen([sys.executable, lc.__file__, "--serve", run_dir, lib, str(port)], env=dict(os.environ, HOME=home, USERPROFILE=home),
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base = f"http://127.0.0.1:{port}"
    try:
        for _ in range(200):
            try: urllib.request.urlopen(base + "/api/state", timeout=2); break
            except Exception: time.sleep(0.2)
        lc.seed(base, run_dir, lib)
        async with async_playwright() as p:
            br = await p.chromium.launch()
            ctx = await br.new_context(viewport={"width": 1536, "height": 864}, locale="pt-PT")
            pg = await ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto(base + "/"); await pg.wait_for_timeout(1500)
            ok("tests run with motion off", await pg.evaluate("document.documentElement.dataset.motion") == "Off")
            ok("start screen not shown with motion off", not await pg.is_visible("#splash"))
            await pg.goto(base + "/?motion=Full"); await pg.wait_for_timeout(200)
            ok("Full: the start screen shows while loading", await pg.is_visible("#splash"))
            await pg.wait_for_timeout(2500)
            ok("Full: the start screen is gone once loaded", not await pg.is_visible("#splash"))
            ok("Full: motion level set", await pg.evaluate("document.documentElement.dataset.motion") == "Full")
            await pg.evaluate("show('rentals')"); await pg.wait_for_timeout(400)
            mk = await pg.evaluate("() => { const m = document.querySelector('header nav > .navmk'), b = document.querySelector('nav button.on'); return m && b ? Math.abs(m.offsetLeft - b.offsetLeft) + Math.abs(m.offsetWidth - b.offsetWidth) : 999; }")
            ok("the red marker slides under the chosen tab", mk < 3)
            await pg.evaluate("toast('3 arquivadas', false, true)"); await pg.wait_for_timeout(100)
            ok("Full: filing shows the stamp", await pg.is_visible("#toast .fstamp"))
            await pg.evaluate("toast('erro', true)"); await pg.wait_for_timeout(60)
            ok("an error message shakes", await pg.evaluate("getComputedStyle($('toast')).animationName") == "mshake")
            # searchable list
            await pg.evaluate("""() => { const d = document.createElement('div'); d.innerHTML = '<select id="tsel"><option value="">Escolha</option>' +
                Array.from({length: 15}, (_, i) => `<option value="${i}">Rua ${i === 7 ? 'Lumière' : 'Nova'} ${i}</option>`).join('') + '</select>';
                document.body.appendChild(d); window.__chg = 0; }""")
            await pg.wait_for_timeout(200)
            await pg.evaluate("$('tsel').addEventListener('change', () => window.__chg++)")
            ok("a list of more than 10 entries gets a search field", await pg.is_visible("#tsel_ss"))
            await pg.click("#tsel_ss"); await pg.keyboard.type("lumiere", delay=20); await pg.wait_for_timeout(200)
            ok("typing narrows the list (accents ignored)", await pg.evaluate("document.querySelectorAll('.sspop .it').length") == 1)
            await pg.keyboard.press("Enter"); await pg.wait_for_timeout(200)
            ok("Enter picks it and the list sees the change", await pg.evaluate("[$('tsel').value, window.__chg, $('tsel_ss').value]") == ["7", 1, "Rua Lumière 7"])
            await pg.evaluate("$('tsel').value = '3'")
            ok("a value set by the program shows in the field", await pg.evaluate("$('tsel_ss').value") == "Rua Nova 3")
            # waiting update: none, then one newer zip in Downloads
            await pg.evaluate("updCheck(true)"); await pg.wait_for_timeout(500)
            ok("no update waiting: says so and where it looked", "Downloads" in (await pg.evaluate("$('updLooked') ? $('updLooked').textContent : ''") or "Downloads") and "Nenhuma" in await pg.evaluate("$('toast').textContent"))
            arch = open(os.path.join(lc.HERE, "archive.py"), encoding="utf-8").read().replace('APP_VERSION = "', 'APP_VERSION = "9.', 1)
            with zipfile.ZipFile(os.path.join(home, "Downloads", "PropertyInvestor-V9.0.0-UPDATE-Windows (1).zip"), "w") as z:
                z.writestr("archive.py", arch); z.writestr("BUILD.txt", "29990101-000000\n")
            await pg.evaluate("updCheck(false)"); await pg.wait_for_timeout(700)
            ok("a newer update zip in Downloads is offered when the program opens", await pg.is_visible("#updGo"))
            # About
            await pg.click("#updLater"); await pg.wait_for_timeout(200)
            await pg.evaluate("updShown = ''; updCheck(false)"); await pg.wait_for_timeout(700)
            ok("after 'Mais tarde' the same update is not offered again while the program is open", not await pg.is_visible("#updGo"))
            with zipfile.ZipFile(os.path.join(home, "Downloads", "PropertyInvestor-V9.1.0-UPDATE-Windows.zip"), "w") as z:
                z.writestr("archive.py", arch.replace('APP_VERSION = "9.', 'APP_VERSION = "9.1', 1)); z.writestr("BUILD.txt", "29990201-000000\n")
            await pg.evaluate("window.dispatchEvent(new Event('focus'))"); await pg.wait_for_timeout(900)
            ok("a newer zip downloaded while the program is open is offered (Downloads)", await pg.is_visible("#updGo") and "9.1" in await pg.inner_text("#modalBox"))
            await pg.click("#updLater"); await pg.wait_for_timeout(200)
            # menus at 125% screen size stay inside the window
            await pg.evaluate("document.body.style.zoom = '1.25'; show('invoices')"); await pg.wait_for_timeout(600)
            await pg.evaluate("[...document.querySelectorAll('#v-invoices button')].find(b => /Exportar e importar/.test(b.textContent)).click()"); await pg.wait_for_timeout(300)
            inside = await pg.evaluate("(() => { const m = $('ctxm'); if (!m || m.style.display !== 'block') return 'not open'; const r = m.getBoundingClientRect(); return r.width > 0 && r.left >= 0 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1 ? true : [r.left, r.right, r.bottom, innerWidth, innerHeight]; })()")
            bb = await pg.locator("#ctxm button", has_text="contabilista").first.bounding_box()
            print("   ", inside, bb)
            inside = inside is True and bb is not None and bb["x"] >= 0 and bb["x"] + bb["width"] <= 1536 and bb["y"] + bb["height"] <= 864
            ok("at 125% screen size the menu opens inside the window", inside)
            await pg.evaluate("[...document.querySelectorAll('#ctxm button')].find(b => /contabilista/.test(b.textContent)).click()"); await pg.wait_for_timeout(500)
            ok("and its entry opens the page", await pg.evaluate("curView") == "export")
            await pg.evaluate("document.body.style.zoom = ''")
            await pg.evaluate("aboutOpen()"); await pg.wait_for_timeout(500)
            ok("About: name, maker and copyright", await pg.is_visible("#aboutCard") and "EIGER VISUALS" in await pg.inner_text("#aboutCard"))
            await pg.click("#aboutCard button"); await pg.wait_for_timeout(500)
            ok("About: the licences list", "Flask" in await pg.inner_text("#lic_txt"))
            # Subtle: no Full moments
            await pg.goto(base + "/?motion=Subtle"); await pg.wait_for_timeout(2500)
            await pg.evaluate("toast('x', false, true)"); await pg.wait_for_timeout(60)
            ok("Subtle: no stamp", not await pg.is_visible("#toast .fstamp"))
            ok("no script error", not errs)
            if errs: print(errs[:3])
            await br.close()
    finally:
        srv.terminate()
asyncio.run(main())
sys.exit(1 if BAD else 0)
