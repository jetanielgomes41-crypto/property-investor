"""V1.7.3: fatura, fatura-recibo, simplificada, nota de crédito, nota de débito and recibo: read from the paper, filed with
their kind, a note linked to the invoice it corrects and a receipt to the one it pays, in either filing order."""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = r'''
import os, sys, json, shutil
sys.path.insert(0, os.getcwd())
import core, readers
lib = sys.argv[1]
s = core.get_settings(); s.update(library=lib, setup_done=True, company_done=True, online_lookup=False); core.save_settings(s)
con = core.db()
cid = (con.execute("SELECT id FROM companies").fetchone() or [None])[0]
if cid: con.execute("UPDATE companies SET name='Martins & Marabuto - Gest, Lda', tax_id='500000000', country='PT' WHERE id=?", (cid,))
else: cid = con.execute("INSERT INTO companies(name, short, tax_id, country, currency) VALUES('Martins & Marabuto - Gest, Lda','MM','500000000','PT','EUR')").lastrowid
con.commit(); con.close()
import contracts
inbox = core.inbox_dir(); os.makedirs(inbox, exist_ok=True)
def pdf(name, lines):
    p = contracts.MiniPDF(); y = 760
    for l in lines: p.text(60, y, l, 11); y -= 20
    path = os.path.join(inbox, name); p.save(path); return path
def file(path, kind, number, total, ref="", fam="property", ptype="despesa", date="2026-11-03"):
    f = {"family": fam, "doc_type": ptype, "inv_doc_type": kind, "company_id": cid, "party_short": "Obras Tejo Lda", "party_tax": "504499777",
         "number": number, "doc_date": date, "total": total, "currency": "EUR", "ref_number": ref, "category": "Obras"}
    return core.file_document(path, f)
out = {}
r = readers.parse_text("Obras Tejo Lda\nNota de Crédito NC A/7\nReferente à Fatura FT A/100\nTotal 20,00 EUR")
out["read_nc"] = [r.get("number"), r.get("doc_type"), r.get("ref_number")]
# note filed BEFORE its invoice, receipt after
nc = file(pdf("nc.pdf", ["Nota de credito NC A/7"]), "credit_note", "NC A/7", "20.00", "FT A/100")
ft = file(pdf("ft.pdf", ["Fatura FT A/100"]), "invoice", "FT A/100", "100.00")
rc = file(pdf("rc.pdf", ["Recibo RC A/3"]), "receipt", "RC A/3", "80.00", "FT A/100")
fr = file(pdf("fr.pdf", ["Fatura-recibo FR A/5"]), "invoice_receipt", "FR A/5", "30.00")
# V1.8.0: one credit note cancelling two invoices, one receipt paying two, numbers written in small letters
f1 = file(pdf("f1.pdf", ["Fatura FT B/1"]), "invoice", "FT B/1", "40.00")
nc2 = file(pdf("nc2.pdf", ["Nota de credito NC B/2"]), "credit_note", "NC B/2", "90.00", "ft b/1; FTB/2")
f2 = file(pdf("f2.pdf", ["Fatura FT B/2"]), "invoice", "FT B/2", "50.00")
f3 = file(pdf("f3.pdf", ["Fatura FT C/1"]), "invoice", "FT C/1", "10.00"); f4 = file(pdf("f4.pdf", ["Fatura FT C/2"]), "invoice", "FT C/2", "20.00")
rc2 = file(pdf("rc2.pdf", ["Recibo RC C/9"]), "receipt", "RC C/9", "30.00", "FT C/1, ft c/2")
r2 = readers.parse_text("Obras Tejo Lda\nNota de Crédito NC A/8\nAnula as faturas FT A/5 e FT A/6\nTotal 10,00")
out["read_multi"] = r2.get("ref_numbers")
con = core.db()
links = lambda i: sorted(r[0] for r in con.execute("SELECT ref_id FROM doc_refs WHERE doc_id=?", (i,)))
out["nc2_links"] = links(nc2["id"]) == sorted([f1["id"], f2["id"]])
out["nc2_ref"] = con.execute("SELECT ref_number FROM documents WHERE id=?", (nc2["id"],)).fetchone()[0]
out["rc2_paid"] = [con.execute("SELECT paid FROM documents WHERE id=?", (x["id"],)).fetchone()[0] for x in (f3, f4)]
out["rc2_links"] = links(rc2["id"]) == sorted([f3["id"], f4["id"]])
out["search"] = [core.text_match("FT A/100 504499777", q) for q in ("fta100", "ft a/100", "FT-A-100", "504 499 777", "ft z/1")]
out["docs_search"] = [d["number"] for d in core.list_documents(q="fta100", family="invoice")] + [d["number"] for d in core.list_documents(q="ft a 100", family="invoice")]
row = lambda i: dict(con.execute("SELECT id, family, doc_type, paid, ref_number, ref_id, pays_id FROM documents WHERE id=?", (i,)).fetchone())
out["nc"] = row(nc["id"]); out["ft"] = row(ft["id"]); out["rc"] = row(rc["id"]); out["fr"] = row(fr["id"])
L = {d["id"]: d for d in core.list_invoices()}
out["ft_net"] = L[ft["id"]].get("net"); out["ft_notes"] = [n["number"] for n in L[ft["id"]].get("notes", [])]
out["nc_amount"] = L[nc["id"]]["amount"]; out["rc_is_payment"] = L[rc["id"]]["is_payment"]
# V1.8.1: Enviar ao contabilista: the count, the zip, and the e-mail with no accountant address saved
import archive
archive.webbrowser.open = lambda u, *a, **k: out.setdefault("mailto", u) or True
cl = archive.app.test_client()
r = cl.post("/api/export/preview", json={"company": cid, "from": "2026-11-01", "to": "2026-11-30", "kind": "", "unsent_only": True})
out["exp_preview"] = [r.status_code, r.get_json().get("count")]
r = cl.post("/api/export", json={"company": cid, "from": "2026-11-01", "to": "2026-11-30", "kind": "", "lang": "pt", "label": "2026-11", "unsent_only": True, "clear_after": False})
out["exp_zip"] = [r.status_code, (r.get_json() or {}).get("count"), os.path.isfile((r.get_json() or {}).get("path") or "")]
st = core.get_settings(); st["company"] = dict(st.get("company") or {}, acc_name="Ana Contas", acc_email="ana@contas.pt"); core.save_settings(st)
r = cl.post("/api/export", json={"company": cid, "from": "2026-11-01", "to": "2026-11-30", "kind": "", "lang": "pt", "label": "2026-11b", "unsent_only": False, "clear_after": False})
out["exp_acc"] = [(r.get_json() or {}).get("email"), (r.get_json() or {}).get("accountant")]
r = cl.post("/api/mail", json={"to": None, "subject": "Faturas", "body": "Em anexo"})
out["exp_mail"] = [r.status_code, out.get("mailto", "")[:20]]
print("OUT", json.dumps(out, ensure_ascii=False))
'''
def main():
    lib = tempfile.mkdtemp(); run = tempfile.mkdtemp()
    env = dict(os.environ, APPDATA=run, HOME=run, XDG_DATA_HOME=run, LOCALAPPDATA=run)
    p = subprocess.run([sys.executable, "-c", CODE, lib], cwd=HERE, env=env, capture_output=True, text=True, timeout=120)
    line = [l for l in p.stdout.splitlines() if l.startswith("OUT ")]
    if not line:
        print(p.stdout[-2000:], p.stderr[-3000:]); sys.exit(1)
    import json
    o = json.loads(line[0][4:]); bad = 0
    def ck(ok, what):
        nonlocal bad
        print(("ok    " if ok else "FAIL  ") + what); bad += not ok
    ck(o["read_nc"] == ["NC A/7", "NC", "FT A/100"], "a credit note is read as NC with the invoice it corrects")
    ck(o["nc"]["doc_type"] == "credit_note" and o["ft"]["doc_type"] == "invoice", "each is filed with its own kind (not all as Fatura)")
    ck(o["nc"]["ref_id"] == o["ft"]["id"], "the credit note filed before its invoice is linked once the invoice comes")
    ck(o["nc_amount"] == -20.0, "the credit note counts negative")
    ck(o["ft_net"] == 80.0 and o["ft_notes"] == ["NC A/7"], "the invoice shows the note and its net amount")
    ck(o["rc"]["family"] == "payment" and o["rc_is_payment"], "a receipt is a proof of payment, not a second cost")
    ck(o["rc"]["pays_id"] == o["ft"]["id"] and o["ft"]["paid"] == 1, "the receipt is linked to the invoice it pays, which is marked paid")
    ck(o["fr"]["doc_type"] == "invoice_receipt" and o["fr"]["paid"] == 1, "a fatura-recibo is filed as paid")
    ck(o["read_multi"] == ["FT A/5", "FT A/6"], "a credit note naming two invoices is read with both")
    ck(o["nc2_links"] and o["nc2_ref"] == "FT B/1, FTB/2", "one credit note is linked to the two invoices it cancels (small letters, no spaces, in any filing order)")
    ck(o["rc2_links"] and o["rc2_paid"] == [1, 1], "one receipt pays two invoices: both linked and marked paid")
    ck(o["search"] == [True, True, True, True, False], "search ignores capitals, spaces and signs in numbers and NIFs")
    if o["docs_search"] is not None:
        ck("FT A/100" in o["docs_search"], "the Documents search finds FT A/100 by typing fta100")
    ck(o["exp_preview"][0] == 200 and o["exp_preview"][1] >= 3, "Enviar ao contabilista: the count of the period")
    ck(o["exp_zip"][0] == 200 and o["exp_zip"][2], "Enviar ao contabilista: the zip is made")
    ck(o["exp_acc"] == ["ana@contas.pt", "Ana Contas"], "the accountant saved in Settings > Empresa gets the e-mail")
    ck(o["exp_mail"][0] == 200 and o["exp_mail"][1].startswith("mailto:?subject"), "the e-mail opens even with no accountant address saved")
    sys.exit(1 if bad else 0)
main()
