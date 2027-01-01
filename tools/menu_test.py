"""V1.7.0: the Mais menus open and close on a second click, right click on rows opens a menu, every window has a close
button and closes with Escape, and a name typed on one paper of the Inbox reaches every paper with the same NIF."""
import asyncio, json, os, shutil, subprocess, sys, tempfile, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import layout_check as lc

async def main():
    from playwright.async_api import async_playwright
    tmp = tempfile.mkdtemp(prefix="pi_menu_"); run_dir, lib = os.path.join(tmp, "run"), os.path.join(tmp, "lib")
    shutil.copytree(lc.HERE, run_dir, ignore=shutil.ignore_patterns(".git", "data", "__pycache__", "dist", "build", "_fonts"))
    port = lc.free_port()
    srv = subprocess.Popen([sys.executable, lc.__file__, "--serve", run_dir, lib, str(port)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base = f"http://127.0.0.1:{port}"; res = []
    ok = lambda name, v: (res.append((name, bool(v))), print(("ok    " if v else "FAIL  ") + name, flush=True))
    try:
        for _ in range(200):
            try: urllib.request.urlopen(base + "/api/state", timeout=2); break
            except Exception: time.sleep(0.2)
        ids = lc.seed(base, run_dir, lib)
        async with async_playwright() as p:
            print("seeded", flush=True)
            br = await p.chromium.launch(); pg = await (await br.new_context(viewport={"width": 1440, "height": 900}, locale="pt-PT")).new_page()
            pg.set_default_timeout(6000)
            errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto(base + "/"); await pg.wait_for_timeout(1500)
            menu_on = "() => { const m = document.getElementById('ctxm'); return !!m && getComputedStyle(m).display === 'block'; }"
            modal_on = "() => getComputedStyle(document.getElementById('modal')).display !== 'none'"
            await pg.click("#v-board .mmb"); await pg.wait_for_timeout(200)
            ok("Mais on the list of processes opens a menu", await pg.evaluate(menu_on))
            ok("the menu offers Fazer documento and Organizar imóvel antigo", "Fazer documento" in await pg.inner_text("#ctxm") and "antigo" in await pg.inner_text("#ctxm"))
            await pg.click("#v-board .mmb"); await pg.wait_for_timeout(200)
            ok("a second click on Mais closes it", not await pg.evaluate(menu_on))
            await pg.click(".prow", button="right"); await pg.wait_for_timeout(200)
            ok("right click on a process opens its menu", await pg.evaluate(menu_on) and "Dossiê" in await pg.inner_text("#ctxm"))
            await pg.keyboard.press("Escape"); await pg.wait_for_timeout(150)
            ok("Escape closes the menu", not await pg.evaluate(menu_on))
            await pg.evaluate(f"openProc({ids['flip']})"); await pg.wait_for_timeout(1200)
            await pg.click("#procPage .mmb"); await pg.wait_for_timeout(200)
            txt = await pg.inner_text("#ctxm")
            ok("the process menu has Mudar etapa, Dossiê, Histórico, Mostrar na pasta, Retirar o processo", all(x in txt for x in ("Mudar etapa", "Dossiê", "Histórico", "Mostrar", "Retirar o processo")))
            await pg.click("#ctxm button:has-text('Histórico')"); await pg.wait_for_timeout(300)
            ok("Histórico opens in a window", await pg.evaluate(modal_on))
            ok("every window has a close button", await pg.is_visible("#mx"))
            await pg.click("#mx"); await pg.wait_for_timeout(200)
            ok("the close button closes it", not await pg.evaluate(modal_on))
            await pg.evaluate(f"openProc({ids['flip']}, 'expenses')"); await pg.wait_for_timeout(1200)
            ok("Compra e venda is in Contas", await pg.is_visible("#dl_buy"))
            await pg.evaluate("void propForm(propData.property)"); await pg.wait_for_timeout(500)
            await pg.keyboard.press("Escape"); await pg.wait_for_timeout(200)
            ok("Escape closes a window", not await pg.evaluate(modal_on))
            await pg.evaluate(f"openRental({ids['rental']})"); await pg.wait_for_timeout(1200)
            await pg.click("#rentalPage .mmb"); await pg.wait_for_timeout(200)
            ok("the rental menu has Novo inquilino and Revogação", "Novo inquilino" in await pg.inner_text("#ctxm") and "Revoga" in await pg.inner_text("#ctxm"))
            await pg.keyboard.press("Escape")
            await pg.evaluate("show('settings')"); await pg.wait_for_timeout(800)
            ok("the Settings sections are a menu on the left", await pg.evaluate("() => getComputedStyle(document.getElementById('stabs')).flexDirection === 'column'"))
            # the Inbox: a name typed on one paper reaches the other papers of the same NIF
            await pg.evaluate("show('queue')"); await pg.wait_for_timeout(1500)
            shared = await pg.evaluate("""() => { const fs = Object.keys(rows).filter(fn => !rows[fn].item.reading); if (!fs.length) return 'none';
              const a = rows[fs[0]].f; a.party_tax = '504499777'; a.party_short = a.party_name = ''; a.guessed = false;
              const fake = JSON.parse(JSON.stringify(rows[fs[0]])); fake.f.party_short = fake.f.party_name = 'Construções Ribeira do Tejo, Lda'; rows['zz-fake.pdf'] = fake;
              shareInboxNames(); const r = rows[fs[0]].f.party_short; const seen = allParties().some(p => p.name === 'Construções Ribeira do Tejo, Lda'); delete rows['zz-fake.pdf']; return r + '|' + seen; }""")
            ok("a name typed on one Inbox paper fills the others with its NIF", shared.startswith("Construções Ribeira do Tejo, Lda"))
            ok("and is offered in every client and supplier box at once", shared.endswith("|true"))
            ok("no script error", not errs)
            if errs: print(errs[:5])
            await br.close()
    finally:
        srv.terminate(); shutil.rmtree(tmp, ignore_errors=True)

    return 0 if all(v for _, v in res) else 1

if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
