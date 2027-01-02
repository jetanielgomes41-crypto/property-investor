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
        # V1.7.1: more papers in the Inbox for the batch form: two invoices with their own amounts and a photo
        sys.path.insert(0, run_dir)
        import contracts
        inbox = lc.call(base, "/api/state")["inbox"]
        for i, amt in ((1, "100,00"), (2, "250,50")):
            pdf = contracts.MiniPDF(); pdf.text(60, 760, f"Fatura FT 2026/9{i}", 14, True); pdf.text(60, 730, f"Total {amt} EUR", 11); pdf.save(os.path.join(inbox, f"fatura-lote-{i}.pdf"))
        from PIL import Image
        Image.new("RGB", (3000, 2000), (40, 120, 60)).save(os.path.join(inbox, "IMG_0001.jpg"))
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
            # V1.7.1: batch filling
            await pg.evaluate("show('queue')"); await pg.wait_for_timeout(2500)
            for _ in range(30):
                if await pg.evaluate("() => Object.values(rows).filter(r => !r.item.reading).length >= 4"): break
                await pg.wait_for_timeout(700)
            await pg.evaluate("""() => { const fs = Object.keys(rows); fs.forEach(fn => { const f = rows[fn].f; if (/^fatura-lote/.test(fn)) { setFamily(f, 'expense'); f.party_short = f.party_name = ''; } });
              qSel = new Set(fs.filter(fn => /^fatura-lote/.test(fn))); renderQueue(); }""")
            await pg.wait_for_timeout(500)
            ok("two invoices selected: no shared date box", not await pg.is_visible("#qmDate") and await pg.is_visible("#qmSup"))
            await pg.click("#qmSup"); await pg.keyboard.type("Leroy Merlin Santarém", delay=20)
            await pg.evaluate("() => { const fn = Object.keys(rows).find(f => /^IMG_/.test(f)); qSel = new Set(); qCur = fn; renderQueue(); }")     # another paper, without leaving the box
            await pg.wait_for_timeout(500)
            got = await pg.evaluate("() => Object.keys(rows).filter(fn => /^fatura-lote/.test(fn)).map(fn => [rows[fn].f.party_short, String(rows[fn].f.total)])")
            ok("the supplier typed is kept on both, even after moving to another paper", all(g[0] == "Leroy Merlin Santarém" for g in got) and len(got) == 2)
            ok("each invoice keeps its own amount", sorted(g[1].replace(",", ".") for g in got) == ["100.00", "250.50"])
            await pg.wait_for_timeout(1200)
            saved = await pg.evaluate("() => Object.keys(rows).filter(fn => /^fatura-lote/.test(fn)).every(fn => rows[fn]._saved && rows[fn]._saved.includes('Leroy Merlin'))")
            ok("and saved in both drafts", saved)
            await pg.evaluate("() => { qSel = new Set(Object.keys(rows).filter(fn => !rows[fn].item.reading)); renderQueue(); }"); await pg.wait_for_timeout(500)
            ok("invoices and a photo together: only process and note, with a button per kind", await pg.is_visible("[data-only='inv']") and await pg.is_visible("[data-only='photos']") and not await pg.is_visible("#qmSup"))
            await pg.click("[data-only='photos']"); await pg.wait_for_timeout(400)
            ok("the photo button keeps only the photos", await pg.evaluate("() => [...qSel].every(fn => rows[fn].f.doc_type === 'photos')"))
            # V1.7.3: the kind of invoice, the invoice it refers to, and the NIF box is not a second search
            await pg.evaluate("() => { const fn = Object.keys(rows).find(f => /^fatura-lote-1/.test(f)); qSel = new Set(); qCur = fn; renderQueue(); }")
            await pg.wait_for_timeout(600)
            ok("one invoice open: a 'Tipo de fatura' box", await pg.is_visible("#qKind"))
            await pg.select_option("#qKind", "credit_note"); await pg.wait_for_timeout(500)
            ok("a credit note asks which invoice it corrects", await pg.is_visible("#qRef"))
            await pg.fill("#qRef", "ft 2026/92"); await pg.wait_for_timeout(300)
            kind = await pg.evaluate("() => { const f = rows[qCur].f; return [invKind(f), f.ref_number]; }")
            ok("the kind and the number it corrects are kept", kind == ["credit_note", "FT 2026/92"])
            # V1.8.0: the invoices of the same supplier are offered, typing in small letters, several picked
            await pg.evaluate("""() => { Object.keys(rows).filter(f => /^fatura-lote/.test(f)).forEach(f => { rows[f].f.party_tax = '504499777'; rows[f].f.party_short = 'Obras Tejo Lda'; });
              renderQueue(); }""")
            await pg.wait_for_timeout(500)
            await pg.click("#qRef"); await pg.evaluate("$('qRef').value = ''"); await pg.keyboard.type("ft 2026/9", delay=20); await pg.wait_for_timeout(300)
            sug = await pg.evaluate("() => [...document.querySelectorAll('.ppbox .ppi b')].map(x => x.textContent)")
            ok("small letters find the same supplier's invoice, and only those that match", sug == ["FT 2026/92"])
            await pg.keyboard.press("ArrowDown"); await pg.keyboard.press("Enter"); await pg.wait_for_timeout(300)
            left = await pg.evaluate("() => [...document.querySelectorAll('.ppbox .ppi b')].map(x => x.textContent)")
            ok("after one is picked, the list stays open with the others", len(left) == 1)
            await pg.keyboard.type("fT202641", delay=20); await pg.wait_for_timeout(200)
            await pg.keyboard.press("ArrowDown"); await pg.keyboard.press("Enter"); await pg.wait_for_timeout(300)
            ok("a credit note can cancel two invoices", await pg.evaluate("rows[qCur].f.ref_number") == "FT 2026/92, FT 2026/41")
            await pg.keyboard.press("Tab")
            await pg.click("#qTax"); await pg.wait_for_timeout(300)
            ok("clicking the NIF box opens no client list", not await pg.evaluate("() => !!(PP.box && PP.box.style.display === 'block')"))
            await pg.evaluate("""() => { rows[qCur].f.party_short = rows[qCur].f.party_name = ''; rows[qCur].f.party_tax = '';
              const fake = JSON.parse(JSON.stringify(rows[qCur])); Object.assign(fake.f, {party_short: 'Construções Ribeira do Tejo, Lda', party_name: 'Construções Ribeira do Tejo, Lda', party_tax: '504499777'}); rows['zz-fake2.pdf'] = fake; }""")
            await pg.fill("#qTax", ""); await pg.keyboard.type("504499777", delay=15); await pg.wait_for_timeout(600)
            filled = await pg.evaluate("() => { const v = rows[qCur].f.party_short; delete rows['zz-fake2.pdf']; return v; }")
            ok("a NIF of a saved supplier fills its name", bool(filled) and "Ribeira" in filled)
            await pg.evaluate("() => { qSel = new Set(Object.keys(rows).filter(fn => /^fatura-lote/.test(fn))); renderQueue(); }"); await pg.wait_for_timeout(600)
            ok("several invoices: a kind per invoice in the table", await pg.locator("#qPv select[data-k='inv_kind']").count() >= 2)
            ok("no script error", not errs)
            if errs: print(errs[:5])
            await br.close()
    finally:
        srv.terminate(); shutil.rmtree(tmp, ignore_errors=True)

    return 0 if all(v for _, v in res) else 1

if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
