---
description: "Individua la famiglia eDocs configurata, la sintassi, la versione e il profilo prima di testare l'elaborazione dei documenti."
---

# Formati eDocs, versioni e guide per paese

Le fatture elettroniche arrivano in molti formati. Questa pagina e le guide per paese ti aiutano a scoprire se DocBits dispone di una configurazione per il formato che ricevi, quali versioni sono disponibili e dove trovarle nelle impostazioni. Parti dal documento sorgente e dalla guida del paese corrispondente. Il solo nome di un paese non identifica un formato di file.

{% hint style="info" %}
Le guide descrivono le regole e i componenti di configurazione disponibili, senza certificare ogni file, requisito legale o distribuzione in produzione. La tua organizzazione può sovrascrivere i valori predefiniti.
{% endhint %}

## Leggere correttamente la matrice di supporto

Un formato ha quattro proprietà indipendenti. Esempi:

* **Famiglia:** il formato del documento elettronico, ad esempio XRechnung, Factur-X, KSeF o CFDI.
* **Sintassi:** il contenuto effettivo, ad esempio XML CII, XML UBL o un PDF con XML incorporato. Un PDF acquisito tramite scansione, un'esportazione JSON o un'immagine QR non costituiscono un contenuto XML equivalente.
* **Versione:** la pubblicazione o la versione dello schema dichiarata, ad esempio 3.0.2 per XRechnung. Un'etichetta generica di famiglia non dimostra il supporto per ogni versione.
* **Profilo:** un sottoinsieme aziendale o di dati, ad esempio BASIC, EN16931, EXTENDED o la fatturazione da parte del cliente (self-billing). Un profilo non è una versione di pubblicazione.

Ogni formato nelle guide per paese è mostrato con i suoi **componenti**. Ogni componente è un passaggio di configurazione a sé stante:

| Componente | Cosa fa |
| --- | --- |
| Riconoscimento | DocBits identifica il file come questo formato e questo documento aziendale. |
| Transformation | Converte l'XML sorgente in un albero XML strutturato. |
| Preview | Definisce la vista leggibile del documento. |
| Extraction Paths | Compila i campi e le colonne di tabella di DocBits a partire dall'XML trasformato. |

Un profilo configurato non ha necessariamente una propria regola di riconoscimento. Il tipo di documento indicato in una guida per paese è il tipo con cui viene cercata la configurazione; una Transformation può comunque classificare una nota di credito tramite una mappatura Invoice, quindi testa una nota di credito e controlla il tipo memorizzato. Anche il rendering o l'estrazione di un file non verifica, di per sé, tutte le regole legali, le firme, l'autorizzazione fiscale o la consegna tramite rete.

## Note importanti

* Le voci del catalogo descrivono la configurazione disponibile. Controlla le regole effettive nella tua organizzazione e testa file sorgente rappresentativi prima di affidarti a un formato.
* Elaborazione dei file, validazione legale e trasmissione tramite rete richiedono verifiche separate.
* **Chorus Pro** è una piattaforma di trasmissione. L'elaborazione di XML Factur-X o Peppol non stabilisce la connettività con Chorus Pro né l'autorizzazione fiscale. Conferma separatamente il connettore, l'ambiente e il processo di trasmissione richiesti.
* Per un requisito aggiuntivo, conserva un campione originale e identificane formato, sintassi, versione, profilo e tipo di documento aziendale. Confrontalo con la guida del paese, quindi testa l'estrazione e l'esportazione richieste nella tua organizzazione.
* Riferimenti di versione: [ZUGFeRD 2.5](zugferd-2-5.md), [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md).

## Guide per paese

La tabella rimanda alla guida di ogni paese o regione e a una guida internazionale. Ogni guida elenca le etichette esatte dei formati così come compaiono in DocBits, i tipi di documento e i componenti disponibili.

| Paese / regione | Famiglie e ambito delle versioni |
| --- | --- |
| [Austria](austria.md) | ebInterface 4.3, 5.0, 6.0 e 6.1 hanno voci separate. |
| [Danimarca](denmark.md) | OIOUBL 2.1 è la voce danese indicata. |
| [Finlandia](finland.md) | Finvoice 1.3, 2.0, 2.01 e 3.0 hanno voci separate. TEAPPSXML è un’altra famiglia. |
| [Francia](france.md) | Factur-X ha voci generiche e specifiche per pubblicazione, tra cui 1.0.05, 1.08 e 1.09. VRBL FR CIUS 1.0 è distinto. |
| [Germania](germany.md) | XRechnung ha tredici etichette di versione da 1.0 a 3.0.2, ciascuna in CII e UBL. ZUGFeRD comprende profili precedenti e voci 2.5 CII e UBL. |
| [Italia](italy.md) | FatturaPA è la famiglia italiana configurata. |
| [Paesi Bassi](netherlands.md) | SI-UBL 2.0 ha una voce dedicata. |
| [Norvegia](norway.md) | EHF Invoice 3.0 è elencato insieme a EHF Order, Order Response e Despatch Advice. |
| [Polonia](poland.md) | KSeF ha voci generiche, FA2 e FA3. |
| [Slovenia](slovenia.md) | e-SLOG 1.6 e 2.0 hanno voci separate. |
| [Spagna](spain.md) | Facturae ha voci generiche, 3.2, 3.2.1 e 3.2.2. |
| [Svezia](sweden.md) | Svefaktura 1.0 è la voce svedese indicata. |
| [Australia](australia.md) | PINT A-NZ ha voci di regole per fatture e note di credito condivise con la Nuova Zelanda. |
| [Nuova Zelanda](new-zealand.md) | PINT A-NZ ha voci di regole per fatture e note di credito condivise con l’Australia. |
| [India](india.md) | India GST E-Invoice e GST CreditNote hanno voci separate. |
| [Indonesia](indonesia.md) | Indonesia E-Faktur è la famiglia configurata. |
| [Cina](china.md) | Il catalogo comprende Fapiao, E-Fapiao, General VAT Invoice e Special VAT Invoice. |
| [Giappone](japan.md) | JP PINT e JP PINT Self-Billing hanno voci separate. |
| [Corea del Sud](korea.md) | Korea E-Tax Invoice e Korea NTS sono famiglie configurate. |
| [Malaysia](malaysia.md) | MyInvois ha voci di regole per fatture e note di credito. |
| [Filippine](philippines.md) | Philippines EIS è la famiglia configurata. |
| [Singapore](singapore.md) | InvoiceNow ha voci per fatture e note di credito; InvoiceNow SG è un’altra etichetta configurata. |
| [Taiwan](taiwan.md) | Taiwan eGUI è la famiglia configurata. |
| [Thailandia](thailand.md) | Thailand E-Tax Invoice è la famiglia configurata. |
| [Vietnam](vietnam.md) | Vietnam E-Invoice è la famiglia configurata. |
| [Argentina](argentina.md) | Argentina AFIP e Factura Electronica sono etichette configurate. |
| [Brasile](brazil.md) | Il Brasile ha voci NF-e, NFC-e, CT-e, NFS-e e SPED NFS-e. NFS-e comprende le versioni 1.00 e da 2.00 a 2.04; SPED comprende 1.00.02 e 1.01. |
| [Cile](chile.md) | Chile DTE ha voci per fatture, note di credito e guide di spedizione. |
| [Colombia](colombia.md) | Colombia Factura Electronica e Documento Soporte hanno voci separate. |
| Costa Rica | Al momento non è configurata alcuna voce di formato specifica per il Costa Rica. L'elaborazione integrata attuale non è confermata: chiedi al supporto di verificare la mappatura distribuita e testa un file sorgente rappresentativo prima dell'introduzione. |
| [Ecuador](ecuador.md) | Ecuador SRI ha voci generiche, 1.0.0, 1.1.0, 2.0.0 e 2.1.0. La ritenuta è un tipo di documento separato. |
| [Messico](mexico.md) | Mexico CFDI 3.3 e 4.0 hanno voci separate. |
| [Paraguay](paraguay.md) | Paraguay DTE, SIFEN e SIFEN 150 sono etichette configurate. |
| [Perù](peru.md) | Peru CPE ha voci generiche, UBL 2.0 e UBL 2.1. Factura Electronica è un’altra etichetta. |
| [Uruguay](uruguay.md) | Uruguay CFE ha voci generiche, 24 e 25. Sono elencate anche E-Factura ed E-Nota Credito. |
| [Kazakistan](kazakhstan.md) | Kazakhstan ESF è la famiglia configurata. |
| [Arabia Saudita](saudi-arabia.md) | ZATCA Fatoorah, Reporting, Semplificato e Fattura Fiscale hanno voci separate. |
| [Turchia](turkey.md) | Turkey E-Fatura ed E-Arsiv sono famiglie configurate separate. |
| [Emirati Arabi Uniti](united-arab-emirates.md) | UAE VAT Invoice è l’etichetta configurata. |
| [Internazionale](international.md) | Le voci internazionali comprendono Peppol BIS 3.0, UBL 2.1, CII puro, EDI, INVOIC02, cXML, OCI, BOD e SPS Commerce RSX 7.7.4. |

## Factur-X / ZUGFeRD: non inventare una versione di pubblicazione

Un Guideline ID CII armonizzato può identificare una famiglia e un profilo pur condividendo lo stesso marcatore 1p0 tra più versioni. Factur-X XMP Version 1.0 è un marcatore di schema, non una pubblicazione come 1.08 o 1.09. I metadati XMP di ZUGFeRD possono dichiararne la versione. In assenza di metadati autorevoli, mantieni il risultato della famiglia generica e conferma il file originale con il mittente.

MINIMUM e BASIC WL possono omettere informazioni sulle righe necessarie alle elaborazioni successive. BASIC, EN16931/COMFORT ed EXTENDED offrono coperture di dati diverse. Un profilo più esteso può contenere campi non utilizzati dalla tua mappatura di estrazione. Verifica i campi richiesti con esempi reali.

## Leggere la matrice dei componenti nelle pagine dei paesi

Ogni guida per paese elenca le etichette esatte dei formati, il tipo di documento a cui si applicano e quali componenti di configurazione esistono:

* **C** = classificazione (riconosce il file come questo formato), **T** = Transformation, **P** = Preview, **E** = Extraction Paths.
* Un trattino indica che la verifica non ha riportato un componente dedicato per questo formato e questo tipo di documento. Non esclude una mappatura condivisa o di riserva. Verifica la mappatura effettiva con un file rappresentativo prima di affidartici.
* Il tipo di documento è la chiave di ricerca della regola (ad esempio `INVOICE` o `CREDIT_NOTE`). Non garantisce il tipo di fattura memorizzato in definitiva: una transformation può classificare una nota di credito tramite una mappatura `INVOICE`.

## Verificare un formato nell'organizzazione

1. Conserva l'XML originale o il PDF con il relativo XML incorporato. Leggi lo spazio dei nomi, lo schema o l'identificatore di personalizzazione, nonché la versione e il profilo dichiarati.
2. Apri **Impostazioni → Elaborazione dei documenti → Tipi di Documento**, seleziona il documento aziendale pertinente (ad esempio **Fattura**) e apri **E-Doc**. Cerca il formato esatto del documento elettronico indicato nella guida.
3. Verifica la sorgente Default o Custom effettivamente utilizzata e la sua versione di configurazione attiva. Esamina Transformation, Preview ed Extraction Paths. Salvare una bozza non la attiva.
4. Prova file sorgente rappresentativi per ogni sintassi, versione e documento aziendale necessari. Verifica i campi principali, gli importi, le imposte, la classificazione fattura/nota di credito e l'esportazione ERP.
5. Conferma separatamente i criteri di validazione e il trasporto. Conserva le mappature personalizzate e controlla le approvazioni e la cronologia delle esportazioni prima di riavviare l'elaborazione dei documenti esistenti.

Per le note di credito che compaiono come fatture e per l'attivazione sicura di una modifica, vedi le [verifiche di accettazione](../credit-note-recognized-as-invoice.md).

Per verificare o modificare i formati con un assistente AI, vedi [Configurare DocBits con Claude o Codex](../../../../../../advanced-functions-and-tools/docbits-mcp/configuration-with-claude-or-codex.md). Descrive la connessione, i prompt copiabili, le anteprime, le modifiche con versioni, le verifiche e il ripristino.
