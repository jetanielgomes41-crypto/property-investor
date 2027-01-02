"""Uses every button on every screen like a person would, one click per fresh screen, and reports script errors,
failed requests (HTTP 4xx and 5xx) and clicks that did nothing at all (no window, no message, no change on the page).
Buttons that delete, export, open folders or install are left out.
Usage: python3 tools/click_audit.py [screen-name ...]   (exit 1 when something is found)"""
import asyncio, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import layout_check as lc

SKIP = re.compile(r"(delet|remov|discard|apag|elimin|reset|repor|empty|esvaz|purge|install|instalar|restart|reinici|back ?up|c[oó]pia de seg|"
                  r"send to the acc|enviar ao contab|zip|excel|export|open the folder|show in folder|abrir a pasta|mostrar na pasta|abrir pasta|open archive|"
                  r"print|imprimir|^×$|^x$|close|fechar|cancel|cancelar|^sair|logout|decline|rejeit|recus|escolher pasta|choose folder|alterar pasta|change folder|"
                  r"arquivar todos|file all|^arquivar$|^\+ ?juntar|^\+ ?adicionar|adicionar ficheiros|juntar log|carregar modelo|^escolher$|^abrir$)", re.I)
BTN_JS = r"""() => {
const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.visibility !== "hidden" && s.display !== "none"; };
const m = document.getElementById("modal"), root = m && getComputedStyle(m).display !== "none" ? document.getElementById("modalBox") : (document.querySelector(".view.on") || document.body);
const out = []; let i = 0;
[...root.querySelectorAll("button, a.btn, [role=button]")].filter(vis).forEach(b => { b.setAttribute("data-ca", i); out.push({i, label: (b.innerText || b.title || "").trim().replace(/\s+/g, " ").slice(0, 50), dis: !!b.disabled}); i++; });
return out; }"""
STATE_JS = r"""() => { const m = document.getElementById("modal"); const t = document.getElementById("toast"); const c = document.getElementById("ctxm");
return JSON.stringify({modal: !!m && getComputedStyle(m).display !== "none", toast: !!t && getComputedStyle(t).display !== "none" && (t.innerText || "").length > 0,
  ctx: !!c && getComputedStyle(c).display !== "none", view: window.curView || "", len: document.body.innerText.length, html: document.body.innerHTML.length}); }"""


def screens(ids):
    f, s, h, r, al, o = ids["flip"], ids["sold"], ids["hold"], ids["rental"], ids["al"], ids["owner"]
    out = [(v, f"show('{v}')") for v in ("board", "queue", "archive", "contracts", "invoices", "rentals", "reports", "people", "parties")]
    out += [(f"flip-{t}", f"openProc({f}, '{t}')") for t in ("analise", "aquisicao", "obra", "venda", "photos", "ids", "expenses", "contracts")]
    out += [("sold", f"openProc({s})"), ("hold", f"openProc({h})"), ("hold-expenses", f"openProc({h}, 'expenses')"),
            ("rental", f"openRental({r})"), ("rental-al", f"openRental({al})"), ("person", f"openPerson({o})"),
            ("form-process", "propForm({}, false)"), ("form-company", "companyForm(false)"), ("form-booking", f"(async () => {{ await openRental({al}); bookingForm(); }})()"),
            ("lease", f"openAgreement('lease', {{rid: {r}}})"), ("works", f"openAgreement('works', {{pid: {f}}})"), ("cpcv", f"agStart('cpcv_buy', {{pid: {f}}})")]
    out += [("settings-" + g, f"(() => {{ show('settings'); setTabGo('{g}'); }})()") for g in ("company", "procs", "files", "contracts", "program")]
    return out


async def main():
    from playwright.async_api import async_playwright
    only = [a for a in sys.argv[1:] if not a.startswith("-")]
    tmp = tempfile.mkdtemp(prefix="pi_click_")
    run_dir, lib = os.path.join(tmp, "run"), os.path.join(tmp, "lib")
    shutil.copytree(lc.HERE, run_dir, ignore=shutil.ignore_patterns(".git", "data", "__pycache__", "dist", "build", "_fonts"))
    port = lc.free_port()
    srv = subprocess.Popen([sys.executable, lc.__file__, "--serve", run_dir, lib, str(port)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base = f"http://127.0.0.1:{port}"; found = {}; total = 0
    try:
        for _ in range(200):
            try:
                urllib.request.urlopen(base + "/api/state", timeout=2); break
            except Exception:
                time.sleep(0.2)
        ids = lc.seed(base, run_dir, lib)
        async with async_playwright() as p:
            br = await p.chromium.launch(); ctx = await br.new_context(viewport={"width": 1440, "height": 900}, locale="pt-PT"); pg = await ctx.new_page()
            errs, bad = [], []
            pg.on("pageerror", lambda e: errs.append(str(e)[:160]))
            pg.on("response", lambda r: bad.append(f"{r.status} {r.request.method} {r.url.split('/', 3)[-1][:70]}") if r.status >= 400 and "favicon" not in r.url else None)
            pg.on("dialog", lambda d: asyncio.ensure_future(d.dismiss()))

            async def fresh(js):
                await pg.goto(base + "/"); await pg.wait_for_timeout(900)
                try:
                    await pg.evaluate("void (() => { " + js + " })()")
                except Exception as e:
                    errs.append("setup: " + str(e)[:80])
                await pg.wait_for_timeout(900)
            for label, js in screens(ids):
                if only and label not in only:
                    continue
                errs.clear(); bad.clear()
                await fresh(js)
                if errs or bad:
                    found.setdefault(f"{label} | (opening)", []).extend(errs + bad)
                    print("  PROBLEM", label, "| (opening) |", "; ".join(errs + bad), flush=True)
                btns = await pg.evaluate(BTN_JS); print("screen", label, len(btns), flush=True)
                seen = {}
                for b in btns:
                    b["nth"] = seen.get(b["label"], 0); seen[b["label"]] = b["nth"] + 1
                    if b["dis"] or not b["label"] or SKIP.search(b["label"]):
                        continue
                    total += 1
                    await fresh(js); errs.clear(); bad.clear()
                    cur = await pg.evaluate(BTN_JS)
                    same = [c for c in cur if c["label"] == b["label"]]
                    tgt = same[b["nth"]] if b["nth"] < len(same) else None
                    if not tgt:
                        continue
                    before = json.loads(await pg.evaluate(STATE_JS))
                    try:
                        await pg.locator(f'[data-ca="{tgt["i"]}"]').first.click(timeout=3000)
                    except Exception as e:
                        found.setdefault(f"{label} | {b['label']}", []).append("could not be clicked: " + str(e).split("\n")[0][:90]); continue
                    await pg.wait_for_timeout(700)
                    after = json.loads(await pg.evaluate(STATE_JS))
                    probs = [f"script error: {e}" for e in errs] + [f"request failed: {x}" for x in bad]
                    if not probs and before == after:
                        probs.append("nothing happened")
                    if probs:
                        found.setdefault(f"{label} | {b['label']}", []).extend(probs)
                        print("  PROBLEM", label, "|", b["label"], "|", "; ".join(dict.fromkeys(probs)), flush=True)
            await br.close()
    finally:
        srv.terminate(); shutil.rmtree(tmp, ignore_errors=True)
    for k, v in found.items():
        print(k); [print("   ", x) for x in dict.fromkeys(v)]
    print(f"click audit: {total} buttons used, {len(found)} with a problem")
    return 1 if found else 0

if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
