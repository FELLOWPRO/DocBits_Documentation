---
description: "Diagnosticare e correggere il tipo di documento delle note di credito elettroniche senza perdere le mappature specifiche dell’organizzazione."
---

# Una nota di credito elettronica viene riconosciuta come fattura

Una nota di credito elettronica può apparire come **Invoice** anche quando l’XML originale contiene un codice di nota di credito. Verificate la configurazione effettivamente utilizzata prima di considerare questo comportamento un difetto del prodotto. Una **TRANSFORMATION** specifica dell’organizzazione ha la precedenza su quella predefinita per il formato eDoc interessato. Una costante come `<INVOICE_TYPE>Invoice</INVOICE_TYPE>` può quindi sostituire la classificazione predefinita.


## Risposta breve

1. **Causa:** il codice di tipo nell'XML originale indica una nota di credito (ad esempio `381`), ma la Transformation attiva della vostra organizzazione scrive il tipo `Invoice` come valore fisso.
2. **Dove:** **Impostazioni → Tipi di Documento → Invoice → E-Doc** (gruppo **Elaborazione dei documenti**), formato del documento interessato, passaggio **Transformation**.
3. **Cosa fare:** aprire la versione attiva, modificare la condizione di classificazione in una **bozza**, testarla con una nota di credito e una fattura e solo dopo attivare la bozza. I dettagli seguono più sotto.

Questa pagina è destinata agli amministratori che gestiscono le regole E-Doc. Le sezioni tecniche (codici di tipo, XPath, strumenti MCP) sono rivolte a chi modifica le regole.

## Verificare la classificazione delle note di credito elettroniche

Il video mostra una verifica in sola lettura in DocBits, usando FACTURX 1.0.05 / ZUGFeRD 2.1 come esempio. Le mappature e le versioni possono variare nella vostra organizzazione. Verificate sempre la Transformation attiva del formato rilevato. L'interfaccia utente può apparire leggermente diversa dal video; i passaggi seguenti seguono l'attuale amministrazione E-Doc descritta in [Documenti elettronici e configurazione EDI](README.md).

Il foglio di stile di esempio mostrato nel video contiene rami per i codici 381 e 389. Verificate nella Transformation effettiva quali codici conserva la vostra versione; l’elenco generale dei codici non ne dimostra la copertura in tutte le mappature storiche.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_credit_note/v2/it.mp4" %}

[Verificare la classificazione delle note di credito elettroniche](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_credit_note/v2/it.mp4)

[WebVTT](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_credit_note/v2/it.vtt)

## Verificare il codice del documento

Leggete il codice del tipo nell’XML originale, non soltanto nel PDF o nel titolo del documento. La sua posizione dipende dalla sintassi XML. CII usa `ExchangedDocument/TypeCode`; UBL usa `InvoiceTypeCode` o `CreditNoteTypeCode`. Tenete conto degli spazi dei nomi XML quando verificate un’espressione XPath.

| Codice | Significato | Classificazione da verificare |
| --- | --- | --- |
| `380` | Fattura commerciale | Invoice |
| `381` | Nota di credito | Credit Note |
| `261` | Nota di credito emessa dal cliente in autofatturazione | Credit Note nella mappatura predefinita (FACTURX/ZUGFeRD) |
| `383` | Nota di debito | Non mappare a Credit Note solo perché rettifica una fattura |
| `384` | Fattura corretta | Non mappare a Credit Note solo perché corregge una fattura |

La mappatura predefinita delle note di credito FACTURX/ZUGFeRD comprende **381 e 261**. Un requisito aziendale che menziona soltanto 381 non rende 383 o 384 codici di nota di credito. Concordate qualsiasi scostamento previsto con il responsabile dell’integrazione contabile.

## Individuare dove cambia il valore

1. **Identificare il formato effettivo.** Aprite **Impostazioni → Tipi di Documento → Invoice → E-Doc**. Aprite il paese e selezionate il formato rilevato per il documento interessato, per esempio **FACTURX** sotto la Germania. Un PDF ZUGFeRD può contenere XML Factur-X; controllare le regole di un altro formato non spiegherà il comportamento di questo documento.
2. **Verificare la sorgente e la versione effettivamente utilizzate.** Aprite la scheda **Transformation**. Il menu a tendina delle versioni nell’intestazione mostra le versioni e il loro stato. Annotate la versione attiva e la relativa sorgente (predefinita o specifica dell’organizzazione). Una bozza più recente non è necessariamente attiva. Per un documento storico, individuate la sorgente e la versione usate durante quella elaborazione; la versione attiva oggi può essere diversa. Confrontate la versione dell’organizzazione con quella predefinita; non date per scontato che venga utilizzata quest’ultima.

3. **Esaminare l’XML trasformato.** Per FACTURX/ZUGFeRD, cercate `INVOICE_TYPE` nell’XSLT effettivamente utilizzato. Per un codice originale pari a 381, un output fisso `<INVOICE_TYPE>Invoice</INVOICE_TYPE>` indica un problema di configurazione. Provate la trasformazione proposta ed esaminatene l’output; il risultato atteso per una nota di credito è `Credit Note`. Conservate tutte le altre mappature necessarie specifiche dell’organizzazione.
4. **Verificare Extraction Paths.** Assicuratevi che il campo DocBits con ID `invoice_type` legga il nodo di classificazione previsto nell’**XML trasformato**. FACTURX/ZUGFeRD usa spesso `INVOICE_TYPE`; XRechnung può mantenere `TypeCode` (CII), `InvoiceTypeCode` o `CreditNoteTypeCode` (UBL). Esaminate la sorgente effettiva e il suo output prima di scegliere un percorso. Dopo una riorganizzazione dell’XML, i percorsi che puntavano al file originale potrebbero non essere più validi. Consultate la [guida a Extraction Paths](edi/edi-extraction-paths-file-guide.md).
5. **Verificare le elaborazioni successive.** Esaminate gli script che possono assegnare un valore a `invoice_type`, quindi confrontate il campo memorizzato, la dashboard e i dati esportati. Una trasformazione corretta non dimostra, da sola, che uno script successivo conservi il valore. Il rendering di **Preview** mostra la presentazione; non dimostra la classificazione memorizzata.

**Facoltativo: con un assistente IA (MCP).** Se il vostro team usa DocBits con Claude o Codex, l’intera verifica può essere eseguita con gli strumenti descritti in [Configurare DocBits con Claude o Codex](../../../../../advanced-functions-and-tools/docbits-mcp/configuration-with-claude-or-codex.md). Mostrano la sorgente e la versione attiva di una regola, provano una Transformation candidata e verificano la configurazione attualmente attiva (non una bozza inattiva).

## Correggere e attivare in sicurezza

1. Annotate la versione attualmente attiva e conservatene la sorgente per poterla ripristinare.
2. Modificate la versione dal menu a tendina delle versioni. La modifica di una versione attiva o già utilizzata crea una copia **bozza**. Modificate la condizione di classificazione o il percorso di estrazione individuato durante la diagnosi. Evitate di sostituire l’intera trasformazione per correggere un solo campo.
3. Salvate la bozza (**Ctrl + S**). Il salvataggio di una bozza **non** la attiva.
4. Provate la bozza in un’organizzazione di sviluppo o di test con documenti rappresentativi: codici 380 e 381. Includete 261, 383 e 384 se il formato rilevato e il vostro processo li accettano. Verificate la classificazione, gli importi e gli altri campi personalizzati. Confrontate i risultati con quelli della versione attiva.
5. Dopo il superamento delle verifiche, attivate la bozza dal menu a tendina delle versioni. Confermate che la versione desiderata mostri ora **Active**. L’attivazione è un passaggio distinto dal salvataggio o dal test di una bozza.
6. Elaborate un nuovo documento di test. Verificate il valore memorizzato di `invoice_type`, la dashboard, gli importi e l’esportazione verso **Infor ERP / SAP** o il vostro sistema di destinazione. Conservate la versione precedente per poterla ripristinare.

{% hint style="warning" %}
Non ripristinate le regole predefinite di un’organizzazione senza aver confrontato e conservato le personalizzazioni necessarie. Non riavviate in blocco l’elaborazione dei documenti storici. Un riavvio elimina i dati estratti e i log di esportazione e può ripetere le approvazioni o le esportazioni. Verificate lo stato di esportazione, le approvazioni e le modifiche manuali di ogni documento prima di decidere come rielaborarlo.
{% endhint %}

## Verificare separatamente il segno degli importi

La classificazione e il segno degli importi sono due verifiche correlate. L’impostazione [Set Negative Sign for Credit Notes](../../../document-processing/module/set-negative-sign-for-credit-notes.md) è attiva per impostazione predefinita, ma può essere disattivata. Quando è attiva, memorizza gli importi delle note di credito come valori negativi. Verificate l’impostazione effettiva dell’organizzazione e la convenzione del segno adottata dal sistema destinatario; non deducete il tipo di documento dal solo segno.

Se il risultato rimane errato con la sorgente attiva verificata, conservate per l’assistenza l’XML originale, il formato rilevato, gli ID delle versioni, l’output trasformato, la mappatura di estrazione e le eventuali modifiche introdotte dagli script successivi. Questi elementi consentono di stabilire se la discrepanza deriva dalla configurazione o richiede un’ulteriore analisi del prodotto.
