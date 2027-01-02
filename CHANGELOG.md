# Property Investor versions

Each version says how to get it:
- Update file: computers that already have the program can drop the UPDATE file onto the window.
- Full install: the FULL download is needed (new outside component or a change to the launcher).

## V1.8.2
Main: a new update is offered while the program is open, menus in the right place at every screen size, and the accountant's e-mail is used
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- While the program is open it looks every 30 seconds (and each time the window comes back to the front) for a newer UPDATE zip, Downloads first, then Desktop and Documents (also inside OneDrive and iCloud). A zip downloaded now is offered within half a minute: Install now or Later. Later is kept until the program is closed; an update already installed and waiting for the restart is not offered again
- Fixed: with the screen size setting above 100% (125%, 140%) the menus opened off to the right or below the window, so entries such as "Enviar ao contabilista" could not be clicked. They now open under their button, inside the window
- Fixed: the e-mail to the accountant did not use the accountant saved in Settings > Empresa. It does now (name and address)

## V1.8.1
Main: Enviar ao contabilista fixed
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Fixed: after the zip, "Enviar email ao contabilista" did nothing when no accountant e-mail was saved (the program failed on the empty address without saying so). The mail now opens with the subject and the text, the address is typed there, and the page says where to save the accountant's e-mail (Settings > Empresa)
- The page now says so when something fails, instead of sitting still: the count of the period shows the error in red, and if the page itself cannot be drawn it shows the reason with "Tentar de novo" and "Voltar"
- The preview count no longer disables the button that was clicked while it loads

## V1.8.0
Main: motion and the maker's mark as in Production Studio, a waiting update offered when the program opens, one search rule in every box, and a credit note or receipt can refer to several invoices
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Settings > Program > Motion: Off, Subtle (default) or Full. The program follows the system: if Windows or the Mac says animations are off, nothing moves
- Subtle: each screen fades in, the red line under the top menu and the Archive sub menu slides to the chosen tab, menus, windows and lists open softly, buttons react on hover and press, messages fade in, an error message shakes once, a thin red line runs across the top while something takes more than a quarter of a second, and the long jobs (Arquivar, backup, check, Excel, zips, dossier, export) show a working dot and ignore a second click until done
- Full adds the property moments: the roof line draws itself on the start screen, an "Arquivado" stamp when papers are filed, the preview opens in a circle, errors carry a warning sign. Empty lists show a roof line
- Start screen with "Property Investor, by EIGER VISUALS" while the program loads (at least half a second)
- "by EIGER VISUALS" under the name opens About: name, version, copyright and the Licences list of the open-source parts. The exe properties and the installer name EIGER VISUALS with a copyright line
- A newer UPDATE zip in Downloads, Desktop or Documents (also in OneDrive and iCloud, names like "... (1).zip" accepted) is offered when the program opens: Install now or Later. Settings > Program has "Procurar atualizações", which also shows the folders it looked in
- Every dropdown with more than 10 entries (processes, properties, kinds of document) is a box you can type in: the list narrows as you type, accents ignored, arrows and Enter pick, Escape closes
- One search rule in every search and suggestion box on every tab (clients and suppliers, categories, invoice numbers, Documents, Faturas, People, Rentals, the top search): every word is found, with capitals, accents, spaces and signs ignored. "fta12", "ft a/12" and "FT-A-12" find FT A/12
- Nota de crédito, nota de débito and recibo can refer to several invoices ("FT A/1, FT A/2"): the box offers the same supplier's invoices with date and total, stays open after each pick, and the note is linked to each one. A receipt marks every invoice it pays as paid. All the invoice numbers printed on the paper are read. A credit note shared by several invoices shows on each, without a net figure, since the split is not on the paper
- The invoice edit window in Faturas offers the same list

## V1.7.3
Main: the kind of invoice (fatura, fatura-recibo, fatura simplificada, nota de crédito, nota de débito, recibo) is kept and used, and a note or receipt is linked to the invoice it corrects or pays. The NIF box is no longer a second client search
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Fixed: the kind read from the AT QR code was lost when an invoice was filed from Entrada, so every paper went in as "Fatura" and a credit note counted as a positive cost. Now each is filed with its kind
- The kind comes from the AT QR code; without it, from the series code of the number printed on the paper (FT, FR, FS, NC, ND, RC) or its title. Entrada shows it in a "Tipo de fatura" box (one per invoice in the batch table), and it can be changed
- Nota de crédito and nota de débito: a box "Corrige a fatura" takes the number of the invoice they correct, read from the paper when it is printed there, with the same supplier's invoices offered. A credit note counts negative; in Faturas the invoice shows its notes and the net amount. The link is made in whichever order they are filed
- Recibo: it proves a payment, so it is filed as a proof of payment and never counted as a second cost. With the invoice number ("Paga a fatura") the invoice is linked and marked paid
- Fatura-recibo and fatura simplificada are filed as paid
- The invoice edit window in Faturas has the kind and the linked invoice too
- The NIF box is a plain box: no client list opens in it. A NIF that belongs to a saved client or supplier fills its name while you type
- Batch table: the kind sits under the file name, and a short "2 em falta" (the full list on hover) replaces the long status, so every column and the remove button fit the screen

## V1.7.2
Main: batch filling in Entrada redone (what you type is kept for every selected paper, each invoice keeps its own amount and date), and fields shown by kind of paper. Includes everything in V1.7.1
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Several invoices selected: the right side holds only what is common to them (process, expense or income, supplier or client, NIF, category, note, paid). It is saved to every selected invoice as you type, and stays saved when you click another paper or close the program. Number, date, total and VAT are written per invoice in the table, never shared. The shared date box is gone
- Several photos selected: only who took them (or the supplier), the process and a note. No number, tax, amount or date fields
- Several documents selected (contracts, certificates and so on): the process, who it is from or for, and a note
- Papers of different kinds selected together: only the process and the note are shared, with a button per kind ("Só as 4 faturas", "Só as 2 fotografias") to keep just one kind selected and fill the rest
- One paper open: every field is saved to the draft as you type, so moving to another paper never loses it
- Invoices, commission invoices and payment proofs are no longer given the file's date when no date was read: the date box stays empty and marked until you fill it. Other documents still take the file's date as a stand-in, now shown in grey italic so it is clear it was not read on the paper
- Entrada: beside the NIF there is a "Procurar" link when the NIF is complete and the name is not known yet, so the lookup can be started by hand

## V1.7.1
Main: the program never guesses a client or supplier name, and never takes our own company for one
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- No guessing: a name is filled only from hard data: the NIF of the AT QR code or of the e-invoice, matched to a saved client or supplier; a NIF printed on the invoice that belongs to a saved client or supplier; the online NIF lookup (when it is on); or what you type. The program no longer takes a line from the top of the text (it could be the file name, a title, a web address or a company mentioned on the page), no longer looks for a saved name somewhere in the text, and no longer takes the buyer or tenant of the process as the client of a commission invoice. When the name is not known, the box stays empty for you to fill (the NIF is there to look it up)
- Our own company is recognised however it is written: in full as registered, without its ending (Lda, S.A., Gest), with "e" for "&", in capitals, without accents, or in parts (two distinctive words of its name), and by its NIF. It is never filled in as the client or the supplier, never offered in a client or supplier list, never looked up online as one, and filing a document with our company as the client or supplier is refused with a clear message. Papers already in Entrada that showed our company lose that name when the Inbox opens
- The AT QR code carries no names (only the NIFs, the country, the type, the date, the number, the ATCUD, the VAT figures and the total), so the name always comes from the saved clients and suppliers or the lookup, by that NIF

## V1.7.0
Main: menus instead of rows of buttons (as in Production Studio), right click on every list, a close button and Escape on every window, one official client or supplier for the ones saved twice, and better reading of the supplier or client of an invoice
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Clients and suppliers: a new box at the top of Arquivo > Fornecedores lists the ones that look saved twice: the same NIF under different names, or the same name entered twice (with and without NIF, with and without Lda, accents, capitals). "Rever" shows each group: tick the ones that are the same, choose the official name and NIF, "Juntar num só". Every invoice, payment proof, folder document and process expense takes the official name and NIF, the saved supplier records become one, and people saved twice become one person (their processes, rentals and owner reports follow, phone and e-mail are kept). "Não são o mesmo" hides a group for good. Two different NIFs are never grouped
- Fixed: a client or supplier typed on one paper in Entrada was not offered on the next ones. Names typed in Entrada now count at once, before anything is filed, and the other papers with the same NIF (from the AT QR code) take the name straight away. Names of invoices filed in a process (expenses, commission invoices, receipts) are now in every client and supplier list too
- Fixed: the supplier of an expense could be the PDF's file name, the title at the top ("Fatura", "Original") or a web address printed by the browser. The name now comes from a line that looks like a company (Lda, S.A., Unipessoal) or the first line that is not a title, a date, an address, our own company or the file name; when nothing fits the box stays empty rather than wrong. The NIF of the AT QR code is looked up online (when the lookup is on) also for invoices filed in a process
- AT QR code: read even when the reader gives it with spaces or a line break, and an AT invoice whose code was not found is read again sharper, with the lower half of the last page enlarged
- Imóveis: "+ Adicionar ficheiros", "Mais" (Fazer documento, Organizar imóvel antigo) and "+ Novo imóvel". Right click on a process: Abrir, Editar dados, Pedir documentos, Dossiê em zip, Mostrar na pasta, Retirar or Reabrir
- Process page: Pedir documentos, Editar dados and "Mais" (Mudar etapa, Dossiê em zip, Histórico, Mostrar na pasta, Retirar o processo, Apagar). The stage list, the History card and the three links at the foot of the page are gone from the surface. "Compra e venda" (the prices and dates that feed the accounts, the IMT term and IMPIC) moved to the Contas tab; beside every stage a short Compra e venda card shows the figures with "Editar em Contas"
- Arrendamento: "+ Juntar documentos", Editar dados, Escrever contrato and "Mais" (Novo inquilino, Revogação do arrendamento, Mostrar na pasta, Desativar a unidade). "Novo contrato" is now called "Novo inquilino", so it is not confused with writing the contract
- Faturas: "+ Juntar faturas" and one "Exportar e importar" menu (Excel, Enviar ao contabilista, Lista do contabilista, Importar do Invoice Archive)
- Documentos: the kinds of document are a menu on the left (main ones first, then Outros) instead of two rows of pills and a type list. Several documents ticked: Exportar, Mover para outro processo, Retirar (Anular brings them back). New "Removidos" at the foot of the page: every document taken out of the archive, with Repor
- Right click (or press and hold on a touch screen) on documents, invoices, people, rentals, suppliers and clients opens their actions: preview, open, show in folder, edit, mark paid, tick for the accountant, everything of that supplier or client, open the process, remove
- Every window has a close button top right and closes with Escape. Menus close with Escape, a click elsewhere or a second click on their button
- Definições: the sections (Empresa, Processos, Arquivo e nomes, Contratos e modelos, Programa) are a menu on the left
- Fixed: "Fazer cópia agora" without a backup folder went to Definições but the folder box stayed hidden in another section. It now opens Arquivo e nomes with the cursor in the box
- Fixed: "+" for a task and "Juntar nota" with an empty box did nothing. The cursor goes to the box, which flashes
- Fixed: the zoom of Entrada offered "-" and "Página inteira" at the whole page, where they do nothing. They are greyed out there
- New checks before every build: the page template loads (a "{#" in the style could break it), the clients and suppliers test, the menus test

## V1.6.2
Main: transfer receipts are read (who, how much, which way) and linked to the invoice they pay; "Ver tudo" shows everything of a supplier, client or person
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Transfer receipts: the program reads the beneficiary or payer name and the amount from the bank's receipt. When the company is the receiver it is marked "Recebemos". The name is matched to the saved supplier, client or person (bank names like "RUI CANALIZACOES UNIPESSOAL LDA" find "Rui Canalizacoes") and the NIF comes with it
- The unpaid invoice with the same amount is picked as the one the receipt pays (that supplier's first). With no name on the receipt, a single unpaid invoice with that amount fills the supplier too. Typing the name or amount by hand does the same search
- Filed receipts: Faturas > Editar dados now has "Paga a fatura" to link, change or remove the invoice it pays. Unlinking puts the invoice back to unpaid when no other receipt pays it. An invoice with a receipt shows "Tem comprovativo"
- New "Tudo de..." window: invoices, receipts (with the invoice each pays), documents in their folder, documents of their processes and any filed document where the NIF appears, with totals, unpaid count, a zip export and "Abrir em Faturas". Opens by clicking a supplier or client in Fornecedores, from "Ver tudo" next to the supplier in Entrada, from an invoice's edit window and from a folder document
- Fewer repeated buttons: Entrada no longer shows a second "same supplier" box inside the form (the chips above the list do it). Fornecedores: a click on a row opens "Tudo de...", "Ver faturas" is gone (it is "Abrir em Faturas" in that window) and "Editar" stays. Faturas: one Excel button (exports the ticked ones when some are ticked, otherwise the list on screen), and "Lista do contabilista" is hidden while a list is open (the bar has Ver and Fechar). A person's page already lists all their documents, so it has no extra "Ver tudo"
- Accountant's list: the zip now holds one list only. With the accountant's list open it is the answer to that list: each invoice asked for with "Enviada" (and the file name in the zip) or "Em falta", the missing ones first, then the invoices sent that were not on the list. Without a list, it is the list of the invoices sent. No more second list in the zip and no extra copy next to it
- Every Excel the program makes (lists of invoices, the accountant's answer, the export summary, reports) now looks like a clean document: no grid, a black header band, a thin line under each row, roomy rows, amounts aligned right, the company header on top
- Fixed: every suggestion list (categories, portals, marital status and the rest) now uses the program's own list. The browser's list was drawn in the wrong place with the screen size setting and a click on it could be lost. Clicking a box shows the whole list with the current value first; typing filters it
- Fixed: zooming a document in Entrada no longer resets when you click or type in a field of the form
- Fixed: some saved suppliers, clients and people were missing from the lists (names only on expenses, contracts or folder documents, and lists longer than 30)
- Fixed: the long explanation at the top of Faturas could sit over the buttons. It now has its own line and an x to hide it

## V1.6.1
Main: choosing a supplier's, client's or person's folder is now two clear buttons at the top of the form
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Fixed: for a document that is not an invoice, keeping it in a supplier's, client's or person's folder was a hidden line in the process list ("Sem processo: pasta de quem é") and its fields showed further down the form, so it looked like it did not exist. The form now starts with "Onde guardar": "Num processo" or "Na pasta de fornecedor, cliente ou pessoa". The second one puts "De quem é", NIF and "É um/a" right there, opens the list of suppliers, clients and people, and needs no process. Same for several documents selected

## V1.6.0
Main: a list to choose the supplier, client or person in every box
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Fixed: the supplier, client or person boxes only suggested names after typing (the browser's own list), and in some windows not at all, so in "Sem processo: pasta de quem é" there was nothing to choose from. Every such box (Entrada, several documents, receipts, Faturas, process expenses, documents in a folder) now opens the program's own list when clicked: name, NIF and whether it is a person or a supplier/client. Typing filters it by name or NIF; arrows and Enter choose. Choosing fills the NIF (or the name) as before
- Fixed: with the screen size setting other than 100%, the box drawn with the mouse over Entrada documents was drawn in the wrong place
- Fixed: in the invoice edit window the buttons ran off the edge ("Mostrar na pasta" cut, "Retirar" out of reach). Buttons now wrap to a second line when there is no room

## V1.5.9
Main: documents that are not invoices can go to a supplier's, client's or person's folder without a process; the process is suggested from the people and suppliers
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Entrada, documents that are not invoices: the process list has "Sem processo: pasta do fornecedor, cliente ou pessoa". Then "De quem é" (with suggestions from suppliers, clients and Pessoas), NIF and "É um/a" Fornecedor, Cliente or Pessoa (chosen for you when the name or NIF is a saved person). Works for one document or several selected
- Those documents are kept in Fornecedores, Clientes or Pessoas / name / Documentos / year, shown in Documentos ("Guardado na pasta: ...") with their own panel and edit window, and on the person's page
- The process is now also suggested from who is on the document: a person of exactly one open process whose NIF is on it, or a supplier whose other documents all went to one open process. Shown as a suggestion to confirm, never filed on its own
- Documentos: payment receipts show as "Comprovativo"

## V1.5.8
Main: payment and transfer receipts without a process, Atualizar button, one document of a group opened on its own
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- New type in Entrada: "Comprovativo de pagamento ou transferência". No process needed. Pagámos or Recebemos; paid to or received from a person (from Pessoas), a supplier or a client, with suggestions as you type; date, amount, transfer reference and note
- A receipt can say which invoice it pays ("Paga a fatura"): that invoice is marked Pago and linked to it. The unpaid invoice of the same supplier with the same amount is chosen for you
- The program recognises transfer receipts by their words (comprovativo de transferência, transferência SEPA, IBAN do beneficiário...)
- Receipts are filed with the invoices (accountant's folder and the person's or supplier's folder) but never added to the totals, since the invoice already counts. In Faturas they are marked "Comprovativo" with the invoice they pay, there is a "Comprovativos" filter, and a paid invoice has "ver comprovativo"
- A person's page shows the receipts in their name or NIF, even with no process
- Atualizar on the right of the Arquivo bar (or F5): reads the Entrada folder again (files that failed to read too), reloads the lists and draws the tab again
- Several documents: double click a row of the table to open that document alone with its whole form; arrows go through the group and "Voltar ao grupo" goes back with everything kept
- Fixed: a NIF read on an expense, income or receipt now fills the saved name of that supplier, client or person
- Fixed: changing the amount did not update the Arquivar button until something else was changed
- Fixed: filing a process or rental document could leave the original in Entrada when Windows held it open (now deleted once free, as with invoices)

## V1.5.7
Main: filed documents no longer come back to Entrada, free categories, batch editing with the same fields as one document, sharp zoom up to 800%
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Fixed: a filed document could stay in Entrada when Windows would not let the program delete the original (the PDF open in another program, or held by OneDrive or the antivirus). The program now tries again, hides it from Entrada at once and deletes it as soon as it is free
- Fixed: on a "Despesa (fatura ou recibo)" the category was a fixed list ("Tipo") and new categories could not be typed. There is now one Categoria box everywhere: type anything or choose from the list (your categories and the expense types)
- One document: Pago and Nota added to the invoice form
- Several documents: the same fields as one document. Invoices: expense or income, supplier, NIF, category, date, note and Pago for all; number, date, total, VAT and Pago of each one in the table. Other documents: process, type, issue date, valid until and "Entregue por" for all; each one's issue date and valid until in the table
- Zoom: past 1,4x the page is loaded again in high resolution, so a zoomed invoice stays sharp, up to 800%. The large view of a document from the table zooms the same way (buttons, double click, Ctrl + wheel, drag to move)

## V1.5.6
Main: Entrada list no longer jumps, groups by supplier or person work on real files, already filed documents shown and discarded in one go, accountant's Excel with several tabs
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Fixed: ticking a document in the Entrada list made the list jump to another place. The list and the form now stay where they were
- Fixed: the "same supplier" groups only worked on documents already marked as invoices, so on real files they almost never showed. Groups now use the NIF read on any document (invoices, IDs, contracts) or else the supplier's name, so the same supplier or the same person shows as one group ("GALP ENERGIA 6 · 6 prontas", "NIF 123456789 2"). The company's own NIF is never a group
- Entrada: a document from a group shows a box "aparece em mais N documentos" with a button to select them all and handle them together
- Entrada: documents already in the archive are marked "Já arquivado" in red in the list, and "Descartar os N já arquivados" discards them all at once (with undo)
- Entrada: several documents selected (a group, ticks or a box drawn with the mouse) now show together in the middle in one table: each one's supplier, number, date, total and paid can be changed right there, with "Pronto" or what is missing on each row. Click a small preview to see it large; the × takes one out of the group. What they share (expense or income, supplier, NIF, category, date, process, Pago) is set once in the form on the right
- Fixed: after typing in a field, a click on a button or preview right next to it could be lost
- Accountant's list: an Excel with several tabs is read whole. Every tab that is a list of invoices (its header names the number, ATCUD or NIF) is read; a summary or notes tab is left out. The result shows the tabs read and skipped, and you can tick which ones to read. The coloured reply marks each row on its own tab

## V1.5.5
Main: Accountant's list reads the ATCUD and invoice number, Entrada keeps what you type, full screen, archive folder button
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Accountant's list: the ATCUD is read and matched (it is unique, so it finds the exact invoice even with the same supplier, date and amount)
- Accountant's list: number and ATCUD in one column ("Nº Fatura / ATCUD", like the e-Fatura export) are split; "504499777 - NAME" is split into NIF and name; a "Tipo" or "Tipo de documento" column is no longer taken for the number
- Accountant's list: the result shows which column was read as what (date, NIF, number, ATCUD, name, amount) and you can change it and read again
- Accountant's list: while a list is open, a bar in Faturas shows it with "Ver resultado" and "Fechar lista". Closing it unticks the invoices it ticked
- Faturas: opens on all years (it opened on the current month, so older and imported invoices looked missing). A line at the top says what the tab is for. When a filter shows nothing, it says how many invoices are elsewhere
- Entrada: what you type or choose is saved to disk as you go and comes back after switching documents, tabs or closing the program. A red pencil marks previews with saved work, and the form shows "Guardado" with the time
- Entrada: full screen with the same form (double click a preview, or the Ecrã inteiro button). Arrows go to the previous or next document; Esc or "Voltar à lista" goes back
- Entrada: drag a box with the mouse over the previews to select several (Ctrl or Shift adds to the selection). Ctrl+A selects all
- Entrada: new layout: the list of documents on the left (it scrolls on its own), the big preview in the middle, the form on the right. "Ver miniaturas em baixo" switches back to the small previews at the bottom, and the choice is remembered
- Entrada: a tick box on every document (list and small previews) to work on several at once, and "Selecionar tudo"
- Fixed: one click on a document right after typing in a field did nothing (only a double click worked). One click opens it again and what was typed is kept
- Fixed: with many documents, the small previews made the whole window scroll sideways. Only the row of previews scrolls now
- Entrada: the same supplier several times shows as a group at the top ("Oficina Ribeiro 3 · 3 prontas"). Click a group to select all of it and edit it together
- Entrada: "Arquivar todas as prontas (N)" files in one go every document that has everything filled in; the rest stays
- Entrada: after you type a supplier or NIF, the program looks for it in the text of the other documents (also scans with nothing filled in) and offers "Dar este fornecedor aos N", "Só selecionar para ver" or "Não são deste"
- Arquivo: "Abrir pasta do arquivo" on the right of the Arquivo bar opens the archive folder. The invoice edit window has "Mostrar na pasta"

## V1.5.4
Main: Supplier autofill fixed in Entrada, Faturas tab reworked
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Fixed: in Entrada, typing a supplier you already have now offers the name as you type and fills its NIF and last category. Typing a known NIF fills the name. Works with one invoice or several selected
- Fixed: the same suggestions in the Faturas edit window and in process expenses
- Fixed: a supplier renamed in Fornecedores is offered with the new name straight away
- Fixed: opening an invoice from Faturas now lets the arrows go through the whole list
- Faturas: search works as you type (supplier, NIF, number, amount, category)
- Faturas: click any column title to sort (date, supplier, number, category, process, total, paid)
- Faturas: category filter, and a "Por verificar" filter with counts: no amount, no NIF, no number, not paid, repeated (same supplier and number twice). Missing NIF and repeated invoices are marked in red in the list
- Faturas: Pago column, one click marks an invoice paid or not paid
- Faturas: ticked invoices can be changed together (expense or income, supplier, NIF, category, process, paid). Anything left on "Manter" stays as it is
- Faturas: Excel button for the list shown, and one for the ticked invoices. Excel lists now have a Pago column and real dates the accountant can sort
- Faturas: the edit window has paid, a note, "Ver documento" and Remove (with undo)
- Faturas: long lists show 200 at a time with "Mostrar mais", so years of invoices open fast
- Faturas: invoices without an amount are counted under the totals, with a link to see them

## V1.5.3
Main: Edit several invoices at once in Entrada
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Several invoices selected in Entrada (Ctrl or Shift on the small previews): one form for all of them, with expense, income or not an invoice, supplier, tax number, category, date, process and paid. What is typed goes to all of them; an empty field changes nothing; fields that differ show "(vários)". Each one's number and total stay as they are
- Several invoices selected: the process list starts on "Sem processo (fatura geral)" instead of asking for a process

## V1.5.2
Main: Suppliers you can edit, and zoom in Entrada
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Arquivo > Fornecedores: every supplier and client of the invoices, with tax number, legal name, how many invoices, their total and the last date. Click one to change its name, legal name or tax number, and, if you want, in the invoices already filed too (their file names stay). The name chosen here is used for every new invoice with the same tax number. "Ver faturas" opens all of their invoices, from every year
- Zoom in the large preview of Entrada: double click zooms in where you click (double click again: whole page), Ctrl + wheel or a pinch zooms step by step, drag moves the page, and the buttons at the top (minus, plus, whole page) do the same. The full editor opens with "Todos os campos" or a double click on a small preview at the bottom

## V1.5.1
Main: Entrada shows invoices as invoices again
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Fixed: in Arquivo > Entrada, an invoice read as an invoice (tax QR code or text) only offered the kinds of document. It now opens with its fields: expense or income, supplier, tax number, number, date, category, total, VAT, process
- More invoices from the same supplier waiting in Entrada: copy category and process to them, select them all, or file them all in one go, as in the full list
- Double click on a small preview at the bottom (or on the large one) opens the full editor with every field; the "Todos os campos" button does the same
- The small previews of invoices say expense or income and the supplier

## V1.5.0
Main: Invoices asked for by the accountant, and units with their own registry
Install: Full install (Windows Setup file or FULL zip, Mac FULL zip) to read old .xls lists; the Update file works for everything else. Archive and data stay
- Faturas searches any period: "Todos os anos" next to the year. The search finds supplier or client, tax number, number (FT 2025/123 finds FT2025-123), amount (84,20 or 84.20), category, process
- A tick on each invoice, and one to tick everything on screen. Ticks are kept through other searches, other tabs and a restart, until the zip is made or they are cleared. "Ver só as marcadas" shows only the ticked ones
- "Zip para o contabilista": the PDFs of the ticked invoices and an Excel list of them, in the export folder (Pedidos do contabilista), with the folder and an e-mail to the accountant ready to open
- "Lista do contabilista": the list the accountant sends, as Excel (also a Google Sheet downloaded as Excel or CSV), old Excel (.xls), CSV, or lines pasted from the e-mail, in any layout. The program finds the date, supplier, tax number, number and amount columns by their names or by their values, finds every invoice in the archive, ticks the ones found and lists the ones missing (with a copy button to ask the suppliers)
- The list goes back to the accountant inside the zip, in its own layout, every row coloured with a status column: green sent (with the file name in the zip), red still missing. A copy stays in the same folder
- A list that comes back coloured is read again: rows already sent, or that the accountant coloured green, are left out; red, yellow or uncoloured rows are looked for again
- Units: optional registry data of their own (fração, artigo, descrição predial, use licence). A lease of a parking space or flat that is its own fração uses them instead of the building's
- "Criar várias unidades": one kind, a name and a range of numbers (Lugar 1 to Lugar 15) and the usual rent, in one step. Names already used in the property are skipped

Main: Settings in sub tabs
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Definições has five sub tabs instead of one long page of cards: Empresa (company data and logo), Processos (types and references, mediator and deadlines, stages with their documents and tasks, own document types), Arquivo e nomes (folders, file names, automatic filing), Contratos e modelos (Word models and the clause library), Programa (setup, size on screen, backup and archive check, version and updates)
- Size on screen has its own card in Programa

## V1.4.0
Main: A simpler menu, and search from any screen
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- The top menu has five tabs instead of nine: Imóveis, Arrendamentos, Arquivo, Relatórios, Definições
- Arquivo holds what used to be four tabs, as sub tabs: Entrada (the files to identify, with its count on the Arquivo tab), Documentos, Faturas, Contratos (the register of every contract) and Pessoas. It opens on the sub tab used last
- Search box at the top of every screen: processes, units, people, documents, invoices and contracts, by name, address, tax number or number. Arrows and Enter to open
- Each process's Contratos tab: "Juntar contrato recebido" to add the contract the mediator or the lawyer sent, and a list of the contracts received and filed in the process next to the ones the program wrote
- Definições: the clause library, to add and delete the company's own clauses for leases, terminations, CPCV and works contracts
- Tested as a user through every screen (new process, files to the inbox, people, units, invoices, accountant export, reports, IMPIC, tasks, notes, contracts) with no errors; checked at six screen sizes

Main: Import from Invoice Archive on another computer
Install: Update file (drop the UPDATE zip on the window) or Full install. Archive and data stay
- Faturas > Importar do Invoice Archive now offers three ways: the Invoice Archive of this computer, a folder copied from another computer (USB stick, external drive, shared folder) or a zip of that folder
- Each invoice comes with its data (date, number, supplier or client and tax number, total, VAT, category, paid) and is filed in the accountant's tree and the supplier or client tree. Invoice Archive is only read, never changed. Invoices already here are skipped, so importing twice adds nothing
- A folder or zip without Invoice Archive's data (only PDFs or pictures) is not refused: its files go to the inbox to be read and filed, with the folders they came from as a hint

## V1.2.0
Main: The contracts each process needs, clauses never cut, logo on every document
Install: Full install (Windows Setup file or FULL zip, Mac FULL zip). It adds a new program file, so an Update file is not enough
- Purchase and sale promissory contract (CPCV): the company buys or sells and the parties swap places. Deposit and extra deposit with the means of payment, the rest at the deed, deed deadline and who books it, free of charges or mortgage cancelled at the deed, bank loan condition, technical visits before the deed, estate agency with AMI licence, specific performance kept or excluded, certified signatures (CC art. 410(3)). Warnings for a missing use licence, a married seller, deposits above the price
- Lease termination agreement (CC art. 1082): end date and keys, rent paid up to, amount owed, deposit returned or kept, condition of the property, utility contracts, mutual quittance. Opened from the unit, with the tenant, deposit and the last lease filled in
- Each process shows the contracts it needs, in order: Revenda (purchase CPCV, works contract, service contract, sale CPCV), Arrendamento (purchase CPCV, works contract, service contract, lease). Each unit has its lease and its termination. The Contratos page has a picker with all six
- Clauses are never cut in the middle: no paragraph breaks across two pages, a clause up to about a page moves whole to the next page, its title always goes with its text, the place and date stay with the signatures, table rows never split. Applies to the program's contracts, the Word models and the Word reports
- Every Excel file the program makes (register of contracts, accountant's list, checklists, expenses, reports, IMPIC) starts with the company header: logo on the left, name, address and contacts on the right, landscape and fitted to the page width for printing. The CSV for the accountant stays plain
- New document types: Revogação do arrendamento; register numbers CPC, CPV and REV

Main: Leases and contractor agreements written by the program
Install: Full install (Windows Setup file or FULL zip, Mac FULL zip)
- Lease contract with a choice of property kind (room, flat, house, parking space, shop, storage, other) and use (permanent home, non-permanent home with its reason, non-residential). Titles and clauses follow the choice: shared areas and house rules for rooms, car plate and access for parking, furniture inventory, guarantor with waiver of prior execution, condominium rules, insurance
- Works contract (empreitada) and service contract (prestação de serviços): object and attached documents, IMPIC licence, price with VAT added, included or reverse charge, payment plan by instalments with percentages and values, retention, penalty per day with a cap, extra works only in writing, waste to licensed operators, insurance, acceptance and warranty
- Every clause can be switched off, edited, moved and new ones added; clauses refer to each other by number and the numbers follow the order. Company clause library
- Live preview with filled values and blanks; empty fields print as a line to fill in by hand. Legal warnings that never block (CC arts. 1076, 1095, 1096; Lei 41/2015 art. 26; DL 97/2026)
- Numbered ARR / EMP / PSV per year, filed in the unit, the property or Contratos, recorded in the contract register with its data; "Use as base" starts a new contract from an old one
- Opened from the Contratos page, from a property's Contratos tab, or from a unit ("Write contract"), which fills tenant, rent, dates, deposit and the property's tax data
- New document type: Contrato de prestação de serviços
- Checked at six screen sizes, including the contract screens

## V1.0.0
Main: First version for Martins & Marabuto
Install: Full install (Windows Setup file or FULL zip, Mac FULL zip)
- Built from Property Archive V4.1.1: same archive engine, inbox, reading of scans and AT QR codes, viewer, invoices, accountant's zip, contracts from Word models, backups, updates and Setup file
- Two kinds of deal, each with its own reference (MM-REVENDA-2026-001, MM-ARRENDAMENTO-2026-001): Revenda (analysis, purchase, design and permits, works, marketing, sale, closing) and Arrendamento (analysis, purchase, design and permits, works, letting)
- The mediator is a role, not part of the process: each stage says who handles it (us, the mediator, both), each document records who handed it over, a missing document says who to ask. "Ask for documents" groups everything missing by who has it, ready to copy or e-mail to the mediator. Turning the mediator off in Settings changes nothing in the processes
- A CPCV, deed or deposit read while a property is still buying is filed as the purchase one
- Accounts tab per property: analysis before buying (stamp duty 0.8 %, works, expected margin), budget against real costs in 16 categories, invested, result, return and days of capital. Purchase and sale card with prices, dates, means of payment, IMT regime and financing
- IMT resale term (CIMT art. 7 and 11, 12 months since Lei 56/2023) watched from the purchase deed, with warnings from 90 days before, and the IMT to claim back shown
- Lettings by unit: rooms, flats, houses, parking spaces, shops, storage, alojamento local, grouped by property. Vacant units, new lease in the same unit, rent month by month. Unit costs filed with an invoice go to the accountant and to the property's accounts
- Alojamento local: bookings, channel fees, tourist tax, occupancy by month, SIBA reminder 3 days after check-in
- IMPIC quarterly report: purchases, sales and leases of 2,500 € or more per quarter, with missing data per transaction, Excel with the data for the IMPIC portal, mark as reported, reminder on the home screen
- People: identification fields for anti-money laundering (kind of document, PEP, beneficial owner, source of funds, date identified). Included model: Ficha de identificação de cliente (BC/FT)
- Reports count rents, alojamento local and the sale of each flip (and its purchase price in the same month)
- Program in Portuguese and English
- Checked at six screen sizes (1024x640 to 2560x1440)
