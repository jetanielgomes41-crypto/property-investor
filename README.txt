PROPERTY INVESTOR | by Eiger Visuals

What it does
The workstation of a property company that buys, renovates and sells houses
(Revenda), and buys houses to let them by units: rooms, flats, parking
spaces, alojamento local (Arrendamento). Every document of a property goes
into that property's own folder, renamed the same way every time, checked and
locked. Each property shows which documents it still needs, who has them,
what it cost against its budget, and what it made.

A mediation company can do some of the work (finding, negotiating, selling).
It is a role, never part of the process: the stages, documents, dates and
costs are the same with or without it. What the mediator hands over is filed
here, so the company holds its own complete record of every property.

Built from Property Archive V4.1.1 (the program for mediation companies).

The menu (V1.4)
  Imóveis        the processes; each opens with its stages and its own tabs
                 (photos and videos, identification, accounts, contracts)
  Arrendamentos  the units: rooms, flats, parking, alojamento local, rents due
  Arquivo        Entrada (files waiting to be identified), Documentos,
                 Faturas, Contratos (register of every contract), Pessoas
  Relatórios     accounts, IMPIC report, VAT estimate
  Definições     sub tabs: Empresa, Processos, Arquivo e nomes, Contratos e
                 modelos, Programa
The search box at the top finds a process, a unit, a person, a document, an
invoice or a contract from any screen.

Invoices the accountant asks for (V1.5)
  Arquivo > Faturas: choose "Todos os anos", search (supplier, NIF, number,
  amount) and tick. Ticks stay until the zip is made. "Lista do contabilista"
  reads the accountant's list (Excel, Google Sheet as Excel or CSV, .xls, CSV,
  or pasted lines), ticks what is found and lists what is missing. "Zip para o
  contabilista" makes the zip with the PDFs, an Excel list and the accountant's
  list coloured (green sent, red missing).


GETTING THE PROGRAM
The programs are built on GitHub every time the files here change.
Download them from this repository's Releases page, "Property Investor (latest)":
  Windows, easiest: PropertyInvestor-V...-Setup-Windows.exe. Double-click it:
           it installs the program with its shortcuts, or updates the one
           already installed (data stays). Uninstall in Settings > Apps.
  Windows, as a folder: PropertyInvestor-V...-FULL-Windows.zip (Extract All,
           run PropertyInvestor.exe inside it; it offers to install itself)
  Mac: PropertyInvestor-V...-FULL-Mac.zip (unzip it)
To build again by hand: Actions > Build Property Investor > Run workflow.

Windows, first start
"Windows protected your PC" may appear because the program is not signed.
Click More info > Run anyway. Only the first time. The program then offers to
install itself with shortcuts on the desktop and in the Start menu.
The downloaded folder is only read, never changed: keep it (or the zip) on a
USB stick or in the cloud to install the same version on another computer.

Mac, first start
The app is not signed by Apple, so macOS refuses it the first time.
Open System Settings > Privacy & Security, scroll down, click "Open Anyway"
next to Property Investor, then confirm. After that it opens normally.


UPDATES WITHOUT A NEW DOWNLOAD
Every release also has an UPDATE zip (Windows and Mac). Drag it onto the
program window, or Settings > Program > Install an update file, then Restart
now. An update older than the installed program is ignored, and a damaged
update falls back to the built-in files.


FIRST START
A setup page opens first: language (Português or English), company name and
tax number, date format, archive folder (Documents/Property Investor).
Then "Your company": legal name, NIPC, head office, capital, registry,
manager, and the logo ("Add logo"; white or transparent margins are cut
away). The logo goes on the left of the header of every document the program
makes: contracts, Word models, reports and Excel files. References start with MM (MM-REVENDA-2026-001); Settings > Kinds of
deal and references changes the letters and the words.


KINDS OF DEAL AND STAGES
Revenda (buy to resell):
  Análise e proposta, Aquisição, Projeto e licenciamento, Obra,
  Comercialização, Venda, Fecho
Arrendamento (buy to let):
  Análise e proposta, Aquisição, Projeto e licenciamento, Obra, Arrendamento
Each stage has the documents it asks for (caderneta, certidão permanente,
CPCV and deed of the purchase, IMT and stamp duty, licence or prior notice,
works quote and contract, energy certificate, CPCV and deed of the sale,
identification of seller and buyer for anti-money laundering, IMPIC receipt)
and the tasks it starts with. Settings > Processes changes both.

A CPCV, deed or deposit read while the property is still in Análise or
Aquisição is filed as the purchase one; later, as the sale one. In a property
bought to let it is always the purchase one.


THE MEDIATOR
Settings > Mediator and terms: "We work with a real estate mediator", and who
handles each stage by default (us, the mediator, or both). Each property can
change it in the stage itself ("Handled by").
- Every document records who handed it over (mediator, seller, notary,
  architect, câmara, contractor, bank, us). It is proposed when filing and
  can be changed.
- A missing document says who to ask ("Ask: Mediator").
- "Ask for documents" on a property lists everything missing up to the next
  stage, grouped by who has it. Copy each list, or send the mediator's list by
  e-mail (link the mediator to the property in People, role Mediator).
- If the company stops using a mediator, untick it in Settings: new
  properties have every stage handled by the company. Old properties keep
  their record.


ACCOUNTS (CONTAS TAB OF A PROPERTY)
- Analysis before buying: asking price or purchase price, stamp duty (0.8 %),
  works estimate or cost budget, expected investment, expected sale price and
  expected margin. IMT is not estimated (regime and yearly table): record it
  as a cost when paid.
- Budget and real costs per category: IMT, stamp duty, deed and registrations,
  mediation, project and permits, works, materials, furniture, utilities, IMI
  and condominium, insurance, interest, photo and video, fees. Spending comes
  from the invoices and expenses linked to the property and its units.
- Result: invested (purchase plus costs), sale or rents, result, return,
  days of capital tied up, yearly return.
- Amounts include VAT: on the sale of a used home (VAT exempt) the company
  usually cannot recover it. Check the treatment with the accountant.

Purchase and sale card (right side): asking price, purchase price, CPCV and
deed dates, means of payment, IMT regime, financing, expected sale price,
sale price, sale dates. These feed the accounts, the IMT term and IMPIC.

IMT resale regime (CIMT articles 7 and 11): with "Exempt (resale)" or "Paid,
to recover", the program counts the resale term from the purchase deed (12
months since Lei 56/2023; Settings > Mediator and terms) and warns from 90
days before. The accountant has the last word on the regime.


LETTINGS (ARRENDAMENTOS TAB)
Every unit the company lets, grouped by property: room, flat, house, parking
space, shop, storage, alojamento local. A unit with a tenant and a start date
has its rent month by month (paid, partly paid, late); with neither it is
vacant. "New lease" ends the lease in force and starts the next one in the
same unit (student rooms: one per academic year). Lease end and notice date
are warned.
Rent received, other income and unit costs count in the property's Accounts
and in Reports. An expense invoice filed to a unit is a company invoice: it
goes to the accountant and to the property's costs.
Alojamento local: bookings (guest, nationality, dates, channel, gross, channel
fees, tourist tax), occupancy month by month, and SIBA: a booking whose
guests are not reported 3 days after check-in is flagged (term in Settings).


IMPIC (RELATÓRIOS TAB)
The company buys, sells and lets property, so it reports to IMPIC every
quarter (Lei 83/2017). The IMPIC card lists the quarter's purchases and sales
by deed date and the leases with a monthly rent of 2,500 € or more, with the
data still missing (counterparty identification, means of payment, tax
article, the identification form). "Data in Excel" gathers everything to fill
in the report on the IMPIC portal; a copy stays in _archive/IMPIC. "Mark as
reported" closes the quarter; until then the home screen reminds it.
People have the identification fields for this: kind and number of document,
validity, nationality, politically exposed person, beneficial owner (for
companies), source of funds, date identified.
The program prepares the data. The report itself is made on the IMPIC portal;
check every field against the official form.


GETTING DOCUMENTS IN
Drop files, or a whole folder, anywhere on the window or on a property, or
save them from the scanner app to the inbox folder. The program reads every
file, scans too, and files at once what it is sure about (property found by
tax article, registry number, reference, or dropped inside that property;
kind of document from its title, file name or folder). The rest waits in "To
identify". Everything filed can be undone (Ctrl+Z) and corrected later.


INVOICES, REPORTS, CONTRACTS
Faturas: every invoice received or issued, read from its AT QR code, filed for
the accountant (monthly zip with an Excel list), linked to a property or not.
Relatórios: income, costs and result by month, property and category. The
sale of a flip counts as income in the month of the deed, and its purchase
price as a cost in the same month. Rents count from the months marked paid.
This is a management view, not the company's accounts.
Contratos: the company's own Word models, filled from the property, the
company and the people. Included: "Ficha de identificação de cliente (BC/FT)",
the anti-money laundering identification form, which can be changed in Word.
Contratos also writes six contracts without a Word model: lease, lease
termination (CC art. 1082), purchase CPCV, sale CPCV, works contract and
service contract. Each Revenda process offers purchase CPCV, works, services
and sale CPCV; each Arrendamento process offers purchase CPCV, works, services
and the lease; each unit offers its lease and its termination.
The first three of them in detail:
- Lease (arrendamento): pick the kind of property (room, flat, house, parking
  space, shop, storage, other) and the use (permanent home, non-permanent home,
  non-residential). The clauses change with the choice. Opened from a unit it
  takes the tenant, rent, dates, deposit and the property's tax data.
- Works contract (empreitada) and service contract (prestação de serviços) for
  contractors: price, VAT mode, payment plan in instalments, retention,
  penalty per day, acceptance, warranty, IMPIC licence of the contractor.
- CPCV: the company buys or sells; deposit, extra deposit, deed deadline,
  bank loan condition, estate agency, specific performance. Signatures must be
  certified in person (CC art. 410(3)).
A clause is never cut across two pages: up to about a page it moves whole to
the next page, and a paragraph never breaks in the middle of a sentence.
Every clause can be switched off, edited, moved, deleted (new ones) and added.
A clause can be saved to the company's clause library and used again. The
Word file is numbered (ARR, REV, CPC, CPV, EMP, PSV - 001/2026), filed in the
unit, the property or Contratos, and its data is kept: "Use as base" starts
the next contract from it. Empty fields print as a line to fill in by hand.
Warnings (never blocking): term under 1 year for a permanent home, renewal
under 3 years, deposit or rents in advance above 2 (CC art. 1076), missing use
licence or energy certificate, works above 20,000 € without IMPIC licence
(Lei 41/2015 art. 26), VAT reverse charge conditions since 1 July 2026. The
texts are a careful starting point, not legal advice: have the lawyer read the
first lease and the first works contract once.


NOTHING IS DELETED
Remove and Discard move files to the _Removed folder. Every filing, change,
removal and export is written to a history in the archive database. "Check the
archive" compares every file with the fingerprint taken when it was filed.


PERSONAL DATA
Seller, buyer and tenant identification, contracts and bank papers are
personal data (GDPR). Keep the archive folder on this computer or an encrypted
drive, keep the backup somewhere equally safe.


FOLDERS
Program data (settings, fonts, updates):
  Windows: %LOCALAPPDATA%\Programs\PropertyInvestor
  Mac: ~/Library/Application Support/PropertyInvestor
Archive: the folder chosen in Settings:
  Imóveis / MM-REVENDA-2026-001 - Rua ... / 01 Análise e proposta ... 07 Fecho
  Arrendamentos / MM-UNIDADE-2026-001 - Quarto 1 / Documentos
  Contabilidade / 2026 / 11. Novembro / Despesas
  _archive / archive.db (list and history), IMPIC, Sent
The whole archive can be moved or restored by copying that one folder.

Fonts: Prosto One and Catamaran (SIL Open Font License) are built in.
Calibri is not free to redistribute, so Carlito (same measurements) is used.
