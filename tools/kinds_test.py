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
con = core.db()
row = lambda i: dict(con.execute("SELECT id, family, doc_type, paid, ref_number, ref_id, pays_id FROM documents WHERE id=?", (i,)).fetchone())
out["nc"] = row(nc["id"]); out["ft"] = row(ft["id"]); out["rc"] = row(rc["id"]); out["fr"] = row(fr["id"])
L = {d["id"]: d for d in core.list_invoices()}
out["ft_net"] = L[ft["id"]].get("net"); out["ft_notes"] = [n["number"] for n in L[ft["id"]].get("notes", [])]
out["nc_amount"] = L[nc["id"]]["amount"]; out["rc_is_payment"] = L[rc["id"]]["is_payment"]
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
    sys.exit(1 if bad else 0)
main()
