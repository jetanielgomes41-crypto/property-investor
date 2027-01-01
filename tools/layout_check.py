"""Layout check: opens every tab and window of Property Investor at several screen sizes and fails when something is not neat.

What counts as not neat:
- the page is wider than the window (the whole window scrolls sideways)
- a button, tab, chip, status word, money figure or field label wraps onto two lines, or its text is cut
- a choice list (select) is too narrow for the choice shown in it
- two boxes, buttons or fields overlap
- something sticks out of the window or out of its own box
- a big empty band on the right of a page on a wide screen (the page does not use the width it has)
Runs before every release (and in the build); a problem stops the release.
Usage: python tools/layout_check.py [--shots folder] [--sizes 1366x768,1920x1080]
"""
import asyncio
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from datetime import date

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SIZES = {
    "small-1024x640": (1024, 640),
    "laptop-1280x720": (1280, 720),
    "laptop-1366x768": (1366, 768),
    "laptop-1536x864": (1536, 864),
    "fullhd-1920x1080": (1920, 1080),
    "qhd-2560x1440": (2560, 1440),
}

CHECK_JS = r"""
() => {
  const out = [];
  const W = document.documentElement.clientWidth;
  const vis = el => { if (!el || !el.getBoundingClientRect) return false; const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== "hidden" && s.display !== "none" && !el.closest("#toast") && !el.closest(".tsug"); };
  const name = el => (el.id ? "#" + el.id : el.tagName.toLowerCase() + (el.className && typeof el.className === "string" ? "." + el.className.trim().split(/\s+/).slice(0, 2).join(".") : "")) +
    ` "${(el.innerText || el.value || el.placeholder || "").trim().replace(/\s+/g, " ").slice(0, 34)}"`;
  const modalOn = getComputedStyle(document.getElementById("modal")).display !== "none";
  const scope = modalOn ? document.getElementById("modal") : (document.querySelector(".view.on") || document.body);
  const inScope = el => scope.contains(el) || (!modalOn && el.closest("header, nav"));
  const all = sel => [...document.querySelectorAll(sel)].filter(el => vis(el) && inScope(el));
  // 1. the whole page wider than the window
  if (document.documentElement.scrollWidth > W + 1) out.push(`page wider than window: ${document.documentElement.scrollWidth} > ${W}`);
  // 2. one-line things that wrap or are cut
  const lines = el => {
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let wrapped = false;
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      if (!n.textContent.trim() || !vis(n.parentElement)) continue;
      const rng = document.createRange(); rng.selectNodeContents(n);
      const rects = [...rng.getClientRects()].filter(r => r.width > 1);
      const lh = parseFloat(getComputedStyle(n.parentElement).lineHeight) || parseFloat(getComputedStyle(n.parentElement).fontSize) * 1.3;
      if (rects.length > 1 && Math.max(...rects.map(r => r.top)) - Math.min(...rects.map(r => r.top)) > lh * 0.6) wrapped = true;
    }
    return wrapped;
  };
  for (const el of all("nav button, button, .btn, .chip, .ms, .state, .tag, th, .money label, .money b, .kbd, .step .sl")) {
    if (el.closest(".pickrow") || el.closest(".qth") || el.classList.contains("pickrow") || el.closest(".docnav") || el.closest("#stabs")) continue;   // list rows of names may take two lines
    if (lines(el)) out.push(`wraps: ${name(el)}`);
    const s = getComputedStyle(el);
    if (el.scrollWidth > el.clientWidth + 2 && s.overflow !== "visible") out.push(`text cut: ${name(el)}`);
  }
  // 2b. field labels above inputs in a row of fields: two lines push the field below out of line
  for (const el of all(".grid2 > div > label, .grid3 > div > label")) if (lines(el)) out.push(`label wraps: ${name(el)}`);
  // 2c. a choice list too narrow for the choice it shows
  const cv = document.createElement("canvas").getContext("2d");
  for (const el of all("select")) {
    const o = el.options[el.selectedIndex]; if (!o) continue;
    const s = getComputedStyle(el); cv.font = `${s.fontWeight} ${s.fontSize} ${s.fontFamily}`;
    const need = cv.measureText(o.text).width + parseFloat(s.paddingLeft) + 22;
    if (need > el.clientWidth + 2) out.push(`select cut: ${name(el)} needs ${Math.round(need)} has ${el.clientWidth}`);
  }
  // 2d. a word split over two lines in a narrow cell
  for (const el of all("td, .kv > span, .person b")) {
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      for (const m of n.textContent.matchAll(/[^\s\-\/]{3,}/g)) {
        const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
        const tops = new Set([...r.getClientRects()].filter(x => x.width > 0).map(x => Math.round(x.top)));
        if (tops.size > 1) { out.push(`word split: "${m[0].slice(0, 20)}" in ${name(el)}`); break; }
      }
    }
  }
  // 3. sticks out of the window
  for (const el of all(".card, button, input, select, textarea, table, h1, h2, .money > div, .modalbox, #modalBox")) {
    const r = el.getBoundingClientRect();
    const sc = el.closest(".tablewrap, .qstrip, .stepper, .pages");
    if ((r.right > W + 1 || r.left < -1) && !(sc && sc.scrollWidth > sc.clientWidth)) out.push(`outside window: ${name(el)} right=${Math.round(r.right)} > ${W}`);
  }
  // 4. sticks out of its own box
  for (const box of all(".card, #modalBox, .money > div")) {
    const b = box.getBoundingClientRect();
    for (const el of box.querySelectorAll("button, input, select, textarea, .chip, b, table")) {
      if (!vis(el) || el.closest(".tablewrap") || el.closest(".pages")) continue;
      const r = el.getBoundingClientRect();
      if (r.right > b.right + 1 || r.left < b.left - 1) out.push(`outside its box: ${name(el)} in ${name(box)}`);
    }
  }
  // 5. neighbours that overlap
  const sel = ".card, button, .btn, input, select, textarea, label, h1, h2, h3, table, .money > div, .chip";
  const parents = new Set(all(sel).map(e => e.parentElement));
  for (const p of parents) {
    const kids = [...p.children].filter(e => e.matches(sel) && vis(e) && !["fixed", "absolute"].includes(getComputedStyle(e).position));
    for (let i = 0; i < kids.length; i++) for (let j = i + 1; j < kids.length; j++) {
      const a = kids[i].getBoundingClientRect(), b = kids[j].getBoundingClientRect();
      const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left), oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (ox > 2 && oy > 2) out.push(`overlap: ${name(kids[i])} / ${name(kids[j])}`);
    }
  }
  // 5b. a row that must stay on one line and does not fit: the top bar, the steps of a process, card titles, button rows
  for (const el of all("nav, .stepper, .phead, .chead, .actions, .money, .qhead, .qfoot")) {
    if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).flexWrap !== "wrap") out.push(`row does not fit: ${name(el)} ${el.scrollWidth} > ${el.clientWidth}`);
  }
  // 6. the page does not use the width it has: a wide empty band on the right of the cards
  if (!modalOn) {
    const cards = all(".card").filter(c => !c.closest("#modal"));
    if (cards.length) {
      const right = Math.max(...cards.map(c => c.getBoundingClientRect().right));
      const view = (document.querySelector(".view.on") || document.body).getBoundingClientRect();
      const empty = view.right - right;
      if (empty > Math.max(220, view.width * 0.22)) out.push(`unused width: ${Math.round(empty)}px empty on the right of the page`);
    }
  }
  return [...new Set(out)];
}
"""


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def serve_copy(run, lib, port):
    """Second process: a fresh copy of the program with its own settings and archive folder, served on a port."""
    os.chdir(run)
    sys.path.insert(0, run)
    import core
    s = core.get_settings()
    s.update(library=lib, online_lookup=False, ui_lang="pt", folder_lang="pt", setup_done=True, company_done=True, backup_reminder=False,
             users=["Ricardo Martins", "Sofia Marabuto"], current_user="Ricardo Martins", ref_prefix="MM",
             company={"name": "Martins & Marabuto - Gest, Lda", "nipc": "500000000", "hq": "Rua de Teste, 1, 2040-000 Rio Maior",
                      "phone": "+351 243 000 000", "email": "geral@martinsmarabuto.pt", "capital": "50000"})
    core.save_settings(s)
    import archive
    archive.serve(port)


def call(base, path, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(base + path, data=data, method="GET" if body is None else "POST", headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read() or b"{}")


def seed(base, run, lib):
    """A property company with real-looking content, long names included, so the screens are full: a flip being renovated,
    a flip sold, a house bought to let by rooms with a parking space and an alojamento local."""
    st = call(base, "/api/state")
    refs = st.get("next_refs") or {}
    y = date.today().year
    ids = {}
    r = call(base, "/api/properties", {"ref": refs.get("flip") or "", "address": "Rua Doutor Francisco Barbosa de Magalhães, 1234, 3.º Direito",
                                      "place": "Rio Maior", "business": "flip", "price": "185000", "works_budget": "42000", "artigo": "4567", "descricao": "1234",
                                      "stage": "obra", "owner_name": "Maria Helena Albuquerque Duarte", "owner_tax": "123456789"})
    ids["flip"] = r.get("saved_id")
    p = [x for x in r["properties"] if x["id"] == ids["flip"]][0]
    call(base, "/api/properties", dict(p, buy_price="178500", buy_date=f"{y}-03-14", buy_cpcv_date=f"{y}-02-01", buy_payment="transfer",
                                       imt_mode="refund", target_price="265000", loan_amount="120000"))
    call(base, f"/api/properties/{ids['flip']}/budget", {"budgets": {"works": "38000", "materials": "6500", "project": "2500", "imt": "9500", "stamp": "1428", "notary": "900"}})
    for cat, amt, sup in (("works", "14250,00", "Construções Ribeira do Tejo Unipessoal, Lda"), ("materials", "3120,45", "Leroy Merlin Santarém"),
                          ("imt", "9420,00", "Autoridade Tributária"), ("notary", "845,60", "Cartório Notarial de Rio Maior")):
        call(base, "/api/expenses", {"property_id": ids["flip"], "exp_date": f"{y}-04-10", "category": cat, "amount": amt, "supplier": sup})
    call(base, f"/api/properties/{ids['flip']}/handler", {"stage": "obra", "handler": "both"})
    refs = call(base, "/api/state").get("next_refs") or refs
    r = call(base, "/api/properties", {"ref": refs.get("flip") or "", "address": "Travessa do Rossio, 7", "place": "Santarém", "business": "flip",
                                      "price": "120000", "artigo": "998", "stage": "venda", "owner_name": "João Pedro Gonçalves Pires"})
    ids["sold"] = r.get("saved_id")
    p = [x for x in r["properties"] if x["id"] == ids["sold"]][0]
    call(base, "/api/properties", dict(p, buy_price="115000", buy_date=f"{y}-01-20", buy_payment="loan", sale_price="168000", deed_date=f"{y}-{(date.today().month):02d}-01",
                                       sale_payment="transfer", imt_mode="exempt"))
    b = call(base, "/api/people", {"name": "Ana Maria Costa Ferreira", "tax": "213456780", "phone": "912 345 678", "link_property": ids["sold"], "role": "buyer"})
    med = call(base, "/api/people", {"name": "Salinas Mediação Imobiliária", "email": "geral@salinasmediacao.pt", "link_property": ids["flip"], "role": "mediator"})
    refs = call(base, "/api/state").get("next_refs") or refs
    r = call(base, "/api/properties", {"ref": refs.get("hold") or "", "address": "Rua Serpa Pinto, 12", "place": "Rio Maior", "business": "hold",
                                      "artigo": "3321", "stage": "exploracao"})
    ids["hold"] = r.get("saved_id")
    t1 = call(base, "/api/people", {"name": "Beatriz Lopes da Silva Antunes", "phone": "913 222 111"})["id"]
    t2 = call(base, "/api/people", {"name": "Tiago Fernandes", "phone": "914 000 222"})["id"]
    room = call(base, "/api/rentals", {"property_id": ids["hold"], "unit_kind": "room", "unit_name": "Quarto 1", "tenant_id": t1, "rent": "350", "due_day": 8,
                                      "start": f"{y - 1}-09-01", "end_date": f"{y + 1}-07-31", "deposit": "350"})["id"]
    call(base, "/api/rentals", {"property_id": ids["hold"], "unit_kind": "room", "unit_name": "Quarto 2"})
    call(base, "/api/rentals", {"property_id": ids["hold"], "unit_kind": "parking", "unit_name": "Lugar 14", "tenant_id": t2, "rent": "45", "start": f"{y}-01-01"})
    al = call(base, "/api/rentals", {"property_id": ids["hold"], "unit_kind": "al", "unit_name": "Estúdio no rés-do-chão"})["id"]
    for g, n, ci, co, gross, fee in (("Jean-Pierre Dubois", "França", f"{y}-{max(1, date.today().month - 1):02d}-03", f"{y}-{max(1, date.today().month - 1):02d}-07", "320", "48"),
                                     ("Emma Schneider", "Alemanha", date.today().isoformat(), None, "190", "28")):
        from datetime import timedelta
        co = co or (date.today() + timedelta(days=3)).isoformat()
        call(base, "/api/bookings", {"rental_id": al, "guest": g, "nationality": n, "guests": 2, "checkin": ci, "checkout": co, "channel": "Airbnb",
                                     "gross": gross, "fees": fee, "tourist_tax": "8"})
    months = call(base, f"/api/rentals/{room}")["months"]
    for m in months[2:]:
        call(base, f"/api/rentals/{room}/month/{m['period']}", {"paid": "350", "receipt": True})
    call(base, f"/api/rentals/{room}/moves", {"kind": "expense", "mdate": f"{y}-03-15", "category": "repairs", "description": "Substituição da torneira da cozinha e do sifão", "amount": "185,50"})
    sys.path.insert(0, run)
    import contracts
    pdf = contracts.MiniPDF()
    pdf.text(60, 760, "Fatura FT 2026/41 - Leroy Merlin Santarem", 14, True)
    pdf.text(60, 730, "Total 245,30 EUR", 11)
    inbox = call(base, "/api/state")["inbox"]
    os.makedirs(inbox, exist_ok=True)
    pdf.save(os.path.join(inbox, "Fatura materiais obra.pdf"))
    return {"rental": room, "al": al, "owner": t1, "mediator": med["id"] if isinstance(med, dict) else med, **ids}


async def run(shots, sizes):
    from playwright.async_api import async_playwright
    tmp = tempfile.mkdtemp(prefix="pi_layout_")
    run_dir, lib = os.path.join(tmp, "run"), os.path.join(tmp, "lib")
    shutil.copytree(HERE, run_dir, ignore=shutil.ignore_patterns(".git", "data", "__pycache__", "dist", "build", "_fonts"))
    port = free_port()
    srv = subprocess.Popen([sys.executable, os.path.abspath(__file__), "--serve", run_dir, lib, str(port)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base = f"http://127.0.0.1:{port}"
    problems = {}
    try:
        for _ in range(200):
            try:
                urllib.request.urlopen(base + "/api/state", timeout=2)
                break
            except Exception:
                time.sleep(0.2)
        ids = seed(base, run_dir, lib)
        async with async_playwright() as p:
            exe = os.environ.get("CHROME_PATH")
            br = await p.chromium.launch(executable_path=exe, args=["--no-sandbox"]) if exe else await p.chromium.launch()
            for size, (w, h) in sizes.items():
                ctx = await br.new_context(viewport={"width": w, "height": h}, locale="pt-PT")
                pg = await ctx.new_page()
                errs = []
                pg.on("pageerror", lambda e: errs.append(str(e)))
                pg.on("dialog", lambda d: asyncio.ensure_future(d.dismiss()))

                async def check(label, js=None, wait=700):
                    if js:
                        await pg.evaluate("closeModal()")
                        await pg.evaluate("void " + js if not js.startswith("void") else js)
                    await pg.wait_for_timeout(wait)
                    found = await pg.evaluate(CHECK_JS)
                    found += [f"script error: {e}" for e in errs]
                    errs.clear()
                    if found:
                        problems[f"{size} | {label}"] = found
                    if shots:
                        await pg.screenshot(path=os.path.join(shots, f"{size}__{label}.png"))

                await pg.goto(base + "/")
                await pg.wait_for_timeout(2500)
                for v in ["board", "queue", "archive", "contracts", "invoices", "export", "rentals", "reports", "people", "settings"]:
                    await check(v, f"show('{v}')", 1200)
                for tab in ["analise", "aquisicao", "obra", "photos", "ids", "expenses", "contracts"]:
                    await check(f"process-flip-{tab}", f"openProc({ids['flip']}, '{tab}')", 1200)
                await check("process-sold", f"openProc({ids['sold']})", 1200)
                await check("process-sold-expenses", f"openProc({ids['sold']}, 'expenses')", 1200)
                await check("process-hold", f"openProc({ids['hold']})", 1200)
                await check("process-hold-expenses", f"openProc({ids['hold']}, 'expenses')", 1200)
                await check("form-requests", f"docRequests({ids['flip']})", 900)
                await check("rental", f"openRental({ids['rental']})", 1200)
                await check("rental-al", f"openRental({ids['al']})", 1200)
                await check("form-booking", "bookingForm()", 600)
                await check("rental-room", f"openRental({ids['rental']})", 1200)
                await check("person", f"openPerson({ids['owner']})", 1200)
                await check("form-person-edit", f"(async () => {{ await renderPeople(); personForm({ids['owner']}); }})()", 800)
                await check("form-rental", "rentalForm(rentalData)", 900)
                await check("form-rent-month", "rentMonth(rentalData.months[1].period)", 500)
                await check("form-rent-move", "rentMove('expense')", 500)
                await check("form-process", "propForm({}, false)", 800)
                await check("form-company", "companyForm(false)", 800)
                await check("form-person-add", f"addPersonTo({ids['flip']})", 800)
                await check("lease-room", f"openAgreement('lease', {{rid: {ids['rental']}}})", 1600)
                await check("lease-room-clause-open", "agOpen(2)", 900)
                await check("lease-parking", "agSet('unit_kind', 'parking', true)", 1300)
                await check("lease-guarantor", "agSet('g_on', true, true)", 1300)
                await check("works", f"openAgreement('works', {{pid: {ids['flip']}}})", 1600)
                await check("works-services", "agSet('variant', 'servicos', true)", 1300)
                await check("works-new-clause", "agAdd()", 900)
                await check("contracts-after", "show('contracts')", 1200)
                await check("files", "show('files')", 1200)
                await check("parties", "show('parties')", 1200)
                await check("queue-groups-hint", "void (async () => { show('queue'); await new Promise(r => setTimeout(r, 800)); const fs = queueFiles(''); fs.forEach(fn => { const f = rows[fn].f; if (!rows[fn].item.reading) { setFamily(f, 'expense'); f.party_short = f.party_name = 'Fornecedor Muito Comprido de Teste Lda'; f.party_tax = ''; } }); qCur = fs[0]; qSel = new Set(); qHint = {fn: fs[0], name: 'Fornecedor Muito Comprido de Teste Lda', tax: '', files: fs.slice(1)}; renderQueue(); })()", 1500)
                await check("queue-strip-view", "void (async () => { qFocusSet(false, true); qView = 'strip'; show('queue'); await new Promise(r => setTimeout(r, 600)); qSel = new Set(queueFiles('').slice(0, 2)); renderQueue(); })()", 1500)
                await check("queue-list-view", "void (async () => { qView = 'list'; qSel = new Set(); renderQueue(); })()", 1200)
                await check("queue-dups-groups", "void (async () => { qFocusSet(false, true); qView = 'list'; show('queue'); await new Promise(r => setTimeout(r, 600)); const fs = queueFiles(''); fs.forEach((fn, i) => { const x = rows[fn]; if (x.item.reading) return; x.f.party_tax = i % 2 ? '504499777' : '123456789'; x.f.party_short = i % 2 ? 'GALP ENERGIA, S.A.' : ''; if (i === 0) { x.status = 'duplicate'; } }); qSel = new Set(); qCur = fs[1]; renderQueue(); })()", 1500)
                await check("req-tabs", "void (async () => { show('invoices'); const r = await api('/api/invoices/request', {text: 'Galp FT 2025/1 10,00'}); reqResult(Object.assign({}, r, {sheets: [{name: 'Resumo', count: 40, used: false}, {name: 'Faturas em falta de janeiro a março', count: 12, used: true}, {name: 'Abril', count: 3, used: true}, {name: 'Notas', count: 1, used: false}]})); })()", 1500)
                await check("queue-batch-table", "void (async () => { qFocusSet(false, true); qView = 'list'; show('queue'); await new Promise(r => setTimeout(r, 600)); const fs = queueFiles('').filter(fn => !rows[fn].item.reading); fs.forEach((fn, i) => { const f = rows[fn].f; setFamily(f, 'expense'); f.party_short = f.party_name = 'Fornecedor Com Um Nome Bastante Comprido, Lda'; f.party_tax = '504499777'; f.number = 'FT 2026A1/' + (1000 + i); f.total = '1234,56'; }); qSel = new Set(fs); renderQueue(); })()", 1500)
                await check("queue-receipt", "void (async () => { qFocusSet(false, true); qView = 'list'; show('queue'); await new Promise(r => setTimeout(r, 600)); const fs = queueFiles('').filter(fn => !rows[fn].item.reading); qSel = new Set(); qCur = fs[0]; setDocType(fs[0], 'comprovativo'); rows[fs[0]].f.party_short = 'Fornecedor Com Um Nome Bastante Comprido, Lda'; rows[fs[0]].f.total = '1234,56'; renderQueue(); })()", 1500)
                await check("queue-group-one", "void (async () => { const fs = queueFiles('').filter(fn => !rows[fn].item.reading); qSel = new Set(fs); renderQueue(); await new Promise(r => setTimeout(r, 300)); qOpenFromGroup(fs[0]); })()", 1500)
                await check("queue-to-party", "void (async () => { qFocusSet(false, true); qView = 'list'; show('queue'); await new Promise(r => setTimeout(r, 600)); const fs = queueFiles('').filter(fn => !rows[fn].item.reading); qSel = new Set(); qCur = fs[0]; const f = rows[fs[0]].f; setFamily(f, 'property'); f.doc_type = 'prop_other'; f.to_party = true; f.party_role = 'person'; f.party_short = 'Maria Clara de Albuquerque Antunes'; f.party_tax = '298765432'; recheck(rows[fs[0]]); renderQueue(); })()", 1500)
                await check("party-picker-open", "void (async () => { const el = $('qSup'); if (el) { el.focus(); el.click(); } })()", 1000)
                await check("queue-dest-buttons", "void (async () => { qFocusSet(false, true); show('queue'); await new Promise(r => setTimeout(r, 600)); const fs = queueFiles('').filter(fn => !rows[fn].item.reading); qSel = new Set(); qCur = fs[1] || fs[0]; const f = rows[qCur].f; setFamily(f, 'property'); f.doc_type = 'prop_other'; f.to_party = false; renderQueue(); })()", 1200)
                await check("related-window", "void (async () => { closeModal(); show('invoices'); await new Promise(r => setTimeout(r, 600)); const l = (await api('/api/invoices')).invoices; const d = l[0] || {}; relatedOpen(d.party_tax || '', d.party_name || 'x'); })()", 1500)
                await check("category-picker-open", "void (async () => { closeModal(); qFocusSet(false, true); show('queue'); await new Promise(r => setTimeout(r, 800)); const fs = queueFiles('').filter(fn => !rows[fn].item.reading); qSel = new Set(); qCur = fs[0]; const f = rows[qCur].f; setFamily(f, 'invoice'); renderQueue(); await new Promise(r => setTimeout(r, 400)); const el = $('qCat2') || document.querySelector('#queuePage input[list]'); if (el) { el.focus(); el.click(); } })()", 1000)
                await check("parties-page", "void (async () => { closeModal(); show('parties'); })()", 1200)
                await check("queue-fullscreen", "void (async () => { show('queue'); await new Promise(r => setTimeout(r, 800)); qSel = new Set(); qFocusSet(true); })()", 1500)
                await check("req-bar-cols", "void (async () => { qFocusSet(false, true); show('invoices'); const r = await api('/api/invoices/request', {text: 'Galp FT 2025/1 10,00\\nEDP JFB7X2KD-1 5,00'}); IV.req = r; await renderInvoices(); reqResult(Object.assign({}, r, {width: 6, header: ['Data', 'Tipo', 'Entidade', 'NIF', 'Nº Fatura / ATCUD', 'Valor'], sample: [], colmap: {date: 0, name: 2, nif: 3, number: 4, atcud: 4, amount: 5}})); document.querySelector('.rqcols').open = true; })()", 1500)
                await check("req-closed", "void (async () => { closeModal(); IV.req = null; renderInvoices(); })()", 1000)
                await check("invoices-filters", "void (async () => { ivInit(); IV.year = 'any'; IV.chk = 'unpaid'; IV.sort = 'party'; show('invoices'); })()", 1500)
                await check("invoices-bulk", "void (async () => { ivInit(); IV.chk = ''; await api('/api/invoices/picked', {add: (await api('/api/invoices')).invoices.map(d => d.id).slice(0, 3)}); await renderInvoices(); ivBulk(); })()", 1500)
                await check("invoice-edit", "void (async () => { closeModal(); await renderInvoices(); let d = (window._ivShown || [])[0]; if (!d) { d = {id: 999999, kind: 'expense', doc_date: '2026-12-01', party_name: 'Fornecedor Com Um Nome Bastante Comprido, Lda', party_tax: '504499777', number: 'FT 2026A1/12345', total: '1234.56', vat: '231.00', category: 'Materiais de construção', property_id: null, note: '', paid: 0}; window._ivList = [d]; } invEdit(d.id); })()", 1200)
                await check("queue-many-invoices", "void (async () => { show('queue'); await new Promise(r => setTimeout(r, 800)); const fs = queueFiles(''); fs.forEach(fn => { const f = rows[fn].f; if (!rows[fn].item.reading) { f.family = 'invoice'; f.kind = 'expense'; f.doc_type = 'invoice'; } }); qSel = new Set(fs); renderQueue(); })()", 1500)
                await check("queue-zoom", "void (async () => { show('queue'); await new Promise(r => setTimeout(r, 900)); qZoom(2.2); })()", 1800)
                await check("invoices-any-year", "void (async () => { show('invoices'); IV.year = 'any'; await renderInvoices(); })()", 1500)
                await check("invoices-picked", "void (async () => { const l = window._ivList || []; if (l.length) await api('/api/invoices/picked', {add: l.slice(0, 2).map(d => d.id)}); renderInvoices(); })()", 1500)
                await check("req-open", "reqOpen()", 800)
                await check("req-result", "void (() => { closeModal(); reqResult({total: 5, found: [{item: {name: 'GALP ENERGIA SA', nif: '504499777', number: 'FT2025/1234', date: '2025-03-14', amount: 60, sure: true}, doc: {party_name: 'Galp Energia', number: 'FT 2025/1234', doc_date: '2025-03-14'}}, {item: {name: 'Leroy Merlin', number: '99812', amount: 312.55, sure: false}, doc: {party_name: 'Leroy Merlin', number: 'FT A/99812', doc_date: '2026-06-09'}}], missing: [{item: {name: 'Continente Modelo Hipermercados', nif: '502011475', number: 'FS 0021/554', date: '2026-08-21', amount: 22.1}}], skipped: {sent: 2, done: 1}}); })()", 900)
                await check("bulk-units", f"void (() => {{ closeModal(); bulkUnits({ids['hold']}); }})()", 900)
                await check("rental-form-legal", f"void (async () => {{ closeModal(); await rentalForm(Object.assign({{}}, (S.rentals_brief || [])[0] || {{}}, {{unit_fracao: 'AC', unit_artigo: '7788'}})); }})()", 1500)
                for g in ("company", "procs", "files", "contracts", "program"):
                    await check("settings-" + g, f"void (() => {{ show('settings'); setTabGo('{g}'); }})()", 1000)
                await check("search", "void (() => { show('board'); $('gQ').value = 'Rua'; gSearch(); })()", 1500)
                await check("search-person", "void (() => { $('gQ').value = 'Ana'; gSearch(); })()", 1500)
                await check("settings-library", "void (() => { $('gQ').value = ''; $('gRes').classList.remove('on'); show('settings'); setTimeout(libAdd, 600); })()", 1500)
                await check("ia-import", "show('invoices'); setTimeout(iaOpen, 500)", 1600)
                await check("contract-picker", "closeModal(); agPick({})", 700)
                await check("contract-picker-flip", f"closeModal(); agPick({{pid: {ids['flip']}, biz: 'flip'}})", 700)
                await check("cpcv-buy", f"closeModal(); agStart('cpcv_buy', {{pid: {ids['flip']}}})", 1700)
                await check("cpcv-sell-loan", "agSet('side', 'sell', true); agSet('loan', true, true)", 1500)
                await check("lease-end", f"openAgreement('end', {{rid: {ids['rental']}}})", 1600)
                await check("proc-contracts-tab", f"openProc({ids['flip']}, 'contracts')", 1400)
                await pg.evaluate("closeModal()")
                await ctx.close()
            await br.close()
    finally:
        srv.terminate()
        shutil.rmtree(tmp, ignore_errors=True)
    return problems


def main():
    if "--serve" in sys.argv:
        i = sys.argv.index("--serve")
        serve_copy(sys.argv[i + 1], sys.argv[i + 2], int(sys.argv[i + 3]))
        return
    shots = None
    if "--shots" in sys.argv:
        shots = sys.argv[sys.argv.index("--shots") + 1]
        os.makedirs(shots, exist_ok=True)
    sizes = SIZES
    if "--sizes" in sys.argv:
        want = sys.argv[sys.argv.index("--sizes") + 1].split(",")
        sizes = {k: v for k, v in SIZES.items() if any(k.endswith(x) for x in want)}
    problems = asyncio.run(run(shots, sizes))
    if problems:
        for where, items in problems.items():
            print(f"\n{where}")
            for it in items:
                print("   ", it)
        print(f"\nLayout check: {sum(map(len, problems.values()))} problems on {len(problems)} screens")
        sys.exit(1)
    print(f"Layout check: every screen neat at {len(sizes)} screen sizes")


if __name__ == "__main__":
    main()
