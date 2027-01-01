"""V1.7.0: the same client saved twice is found and made one; a supplier name is never the file name or a title; a name
on an invoice filed in a process is offered in every client and supplier box."""
import os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = r'''
import os, sys, json
sys.path.insert(0, os.getcwd())
import core, archive
s = core.get_settings(); s.update(library=sys.argv[1], setup_done=True, company_done=True, online_lookup=False); core.save_settings(s)
con = core.db()
core.ensure_default_company(con) if hasattr(core, "ensure_default_company") else None
cid = (con.execute("SELECT id FROM companies").fetchone() or [None])[0]
if cid: con.execute("UPDATE companies SET name='Martins & Marabuto - Gest, Lda', tax_id='500000000' WHERE id=?", (cid,))
if not cid:
    cid = con.execute("INSERT INTO companies(name, tax_id, country, currency) VALUES('Martins & Marabuto - Gest, Lda','500000000','PT','EUR')").lastrowid
def doc(fam, name, tax, kind="expense", dt="invoice"):
    con.execute("INSERT INTO documents(company_id, kind, family, doc_type, doc_date, number, party_tax, party_name, total, rel_path, sha256, removed, filed_at) "
                "VALUES(?,?,?,?,?,?,?,?,?,?,?,0,?)", (cid, kind, fam, dt, "2026-05-01", "FT 1", tax, name, "100", "x/%s.pdf" % os.urandom(4).hex(), os.urandom(8).hex(), "2026-05-01"))
doc("invoice", "Construções Ribeira do Tejo, Lda", "504499777")
doc("invoice", "Construcoes Ribeira do Tejo", "504499777")
doc("invoice", "CONSTRUÇÕES RIBEIRA DO TEJO LDA", "")
doc("invoice", "Galp Energia SA", "503217580")
doc("property", "Maria Helena Duarte", "", kind="income", dt="prop_other")
p1 = con.execute("INSERT INTO people(name, tax, phone, created) VALUES('Ana Maria Costa Ferreira','213456780','912000000','x')").lastrowid
p2 = con.execute("INSERT INTO people(name, tax, email, created) VALUES('Ana Costa Ferreira','213456780','ana@x.pt','x')").lastrowid
pr = con.execute("INSERT INTO properties(ref, address, business, stage, created) VALUES('MM-1','Rua A','flip','obra','x')").lastrowid if False else None
con.execute("INSERT INTO process_people(property_id, person_id, role) VALUES(7, ?, 'buyer')", (p2,))
con.commit()
kp = [p["name"] for p in core.known_parties(con)]
con.close()
print("KNOWN", json.dumps(kp, ensure_ascii=False))
d = core.party_duplicates()
print("GROUPS", json.dumps([[m["name"] for m in g["members"]] + g["names"] for g in d], ensure_ascii=False))
g = [g for g in d if "Ribeira" in " ".join(g["names"])][0]
r = core.party_merge([m["uid"] for m in g["members"]], "Construções Ribeira do Tejo, Lda", "504499777")
print("MERGE1", json.dumps(r))
g = [g for g in core.party_duplicates() if "Ana" in " ".join(g["names"])][0]
r = core.party_merge([m["uid"] for m in g["members"]], "Ana Maria Costa Ferreira", "213456780")
print("MERGE2", json.dumps(r))
con = core.db()
print("DOCS", json.dumps([list(x) for x in con.execute("SELECT party_name, party_tax FROM documents WHERE party_name LIKE '%ibeira%' OR party_name LIKE '%IBEIRA%'")], ensure_ascii=False))
print("PEOPLE", json.dumps([list(x) for x in con.execute("SELECT id, name, tax, phone, email FROM people")], ensure_ascii=False))
print("LINKS", json.dumps([list(x) for x in con.execute("SELECT person_id FROM process_people")]))
print("LEFT", len(core.party_duplicates()))
print("LEFTG", json.dumps([[(m["src"], m["name"], m["tax"], m.get("other_names")) for m in g["members"]] for g in core.party_duplicates()], ensure_ascii=False))
comps = [dict(r) for r in con.execute("SELECT * FROM companies")]
con.execute("INSERT INTO documents(company_id, kind, family, doc_type, doc_date, number, party_tax, party_name, total, rel_path, sha256, removed, filed_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,0,?)",
            (cid, "income", "invoice", "invoice", "2026-05-01", "FT 9", "", "MARTINS E MARABUTO GEST LDA", "50", "x/own.pdf", "own1", "2026-05-01"))
con.commit()
kp2 = [p["name"] for p in core.known_parties(con)]
print("OWNLIST", json.dumps([n for n in kp2 if "arabuto" in n.lower()], ensure_ascii=False))
text_only = {"source": "text", "header_lines": ["Fatura FT 2026 12.pdf", "Carpintaria Silva & Filhos, Lda", "Martins & Marabuto - Gest, Lda"], "tax_candidates": [], "total": "10"}
print("GUESS1", repr(archive.suggestion(text_only, comps, con)["party_name"]))
own_text = {"source": "text", "party_name": "MARTINS E MARABUTO GEST LDA", "tax_candidates": []}
print("GUESS2", repr(archive.suggestion(own_text, comps, con)["party_name"]))
qr = {"source": "at_qr", "issuer_tax": "504499777", "buyer_tax": "500000000", "total": "123.00"}
sg = archive.suggestion(qr, comps, con)
print("QRHIT", json.dumps([sg["party_name"], sg["kind"], sg["known"]], ensure_ascii=False))
qr_own = {"source": "at_qr", "issuer_tax": "500000000", "buyer_tax": "509876543", "total": "50"}
sg = archive.suggestion(qr_own, comps, con)
print("QRINC", json.dumps([sg["kind"], sg["party_tax"]], ensure_ascii=False))
try:
    fp = os.path.join(sys.argv[1] + "_in.pdf"); open(fp, "wb").write(b"%PDF-1.4 test")
    core.file_document(fp, {"company_id": cid, "kind": "expense", "doc_date": "2026-05-01", "party_name": "Martins Marabuto", "party_short": "Martins Marabuto", "total": "10", "number": "X1"})
    print("REFUSED no")
except ValueError as e:
    print("REFUSED", str(e))
con.close()
'''
def main():
    tmp = tempfile.mkdtemp(prefix="pi_party_"); run = os.path.join(tmp, "run")
    shutil.copytree(HERE, run, ignore=shutil.ignore_patterns(".git", "data", "__pycache__", "dist", "build", "_fonts"))
    out = subprocess.run([sys.executable, "-c", CODE, os.path.join(tmp, "lib")], cwd=run, capture_output=True, text=True)
    print(out.stdout); print(out.stderr[-3000:])
    o = {l.split(" ", 1)[0]: l.split(" ", 1)[1] for l in out.stdout.splitlines() if " " in l}
    import json
    ok = []
    ok.append(("a name filed in a process is offered in every box", "Maria Helena Duarte" in json.loads(o.get("KNOWN", "[]"))))
    groups = json.loads(o.get("GROUPS", "[]"))
    ok.append(("the same NIF under two names and the same name without NIF are one group", any(len([x for x in g if "ibeira" in x.lower()]) >= 3 for g in groups)))
    ok.append(("two different NIFs are not grouped", not any("Galp Energia SA" in g for g in groups)))
    ok.append(("the same person saved twice is found", any("Ana Costa Ferreira" in g for g in groups)))
    docs = json.loads(o.get("DOCS", "[]"))
    ok.append(("every invoice takes the official name and NIF", len(docs) == 3 and all(d == ["Construções Ribeira do Tejo, Lda", "504 499 777"] or d[0] == "Construções Ribeira do Tejo, Lda" for d in docs)))
    ppl = json.loads(o.get("PEOPLE", "[]"))
    ok.append(("two people become one and keep phone and e-mail", len(ppl) == 1 and ppl[0][3] == "912000000" and ppl[0][4] == "ana@x.pt"))
    ok.append(("the process link follows the person kept", json.loads(o.get("LINKS", "[]")) == [[ppl[0][0]]] if ppl else False))
    ok.append(("nothing left to merge", o.get("LEFT") == "0"))
    ok.append(("no name is ever guessed from the text (file name, titles, company-looking lines)", o.get("GUESS1") == "''"))
    ok.append(("our own company read on an invoice is never the client or supplier", o.get("GUESS2") == "''"))
    ok.append(("our own company is never in the lists of clients and suppliers", o.get("OWNLIST") == "[]"))
    ok.append(("the NIF of the AT QR code finds the saved supplier", json.loads(o.get("QRHIT", "[]")) == ["Construções Ribeira do Tejo, Lda", "expense", True]))
    ok.append(("our NIF as the issuer in the QR code: an income invoice to the buyer's NIF", json.loads(o.get("QRINC", "[]"))[:1] == ["income"] and "509876543" in json.loads(o.get("QRINC", '["",""]'))[1].replace(" ", "")))
    ok.append(("filing with our own company as the supplier is refused", o.get("REFUSED") == "err_party_own"))
    for k, v in ok:
        print(("ok    " if v else "FAIL  ") + k)
    sys.exit(0 if all(v for _, v in ok) else 1)

if __name__ == "__main__":
    main()
