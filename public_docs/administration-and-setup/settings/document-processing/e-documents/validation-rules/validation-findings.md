# Codici nel rapporto di convalida

Cerca il codice nel rapporto e apri la riga indicata nel file XML. Risolvi prima gli errori di lettura, che possono impedire i controlli successivi.

[Rapporto di convalida](validation-report.md)

## File e allegato XML

| Codice | Come intervenire |
| --- | --- |
| `PDF-UNREADABLE` | Apri il PDF originale. Se è danneggiato, richiedi una nuova copia. |
| `PDFA-NOT-A3` | Verifica la versione PDF/A. Se serve, richiedi un nuovo PDF/A-3. |
| `FX-AF-MISSING` | Chiedi al fornitore di rigenerare il PDF incorporando il file XML della fattura. |
| `XML-PARSE` | Controlla la riga e la colonna segnalate. Fai correggere gli eventuali tag XML errati. |
| `XSD-VALIDATION-ERROR` | La struttura non rispetta lo schema. Comunica al fornitore il nome dell’elemento e il percorso XML. |

## Versione e controlli eseguiti

| Codice | Come intervenire |
| --- | --- |
| `VAL-VERSION-NOT-ALLOWED` | Confronta la versione dichiarata con quelle ammesse per il tipo di documento. |
| `VAL-PROFILE-NOT-ALLOWED` | Verifica il profilo ZUGFeRD o Factur-X con l’amministratore. |
| `VAL-VERSION-NO-BUNDLE` | Mancano le regole per questa versione. DocBits non ha verificato lo schema né le regole aziendali. Può accadere con XRechnung 4.0 Preview. |
| `VAL-FORMAT-UNSUPPORTED` | Il formato non ha regole disponibili. Da sola, questa segnalazione non blocca la fattura. Consulta l’amministratore. |
| `VAL-RULES-NOT-CHECKED` | Nessuna regola aziendale è stata applicata. Comunica all’amministratore formato, profilo e ora del controllo. |

## Identificativi e importi

| Codice | Come intervenire |
| --- | --- |
| `BR-CO-26` | Chiedi almeno un identificativo del venditore nel file XML (BT-29, BT-30 o BT-31). |
| `BR-DE-15` | Manca il riferimento dell’acquirente (BT-10). Comunica al fornitore il valore concordato. |
| `VAL-BUYER-REFERENCE-MISSING` | La tua organizzazione richiede il riferimento per questo formato. Controlla la procedura guidata. |
| `VAL-AMOUNT-SUM-MISMATCH` | Confronta il totale con la somma calcolata e verifica la tolleranza di arrotondamento. |

## Dati bancari e IVA

| Codice | Come intervenire |
| --- | --- |
| `VAL-IBAN-CHECKSUM` | Le cifre di controllo non corrispondono. Chiedi al fornitore di verificare l’IBAN. |
| `VAL-IBAN-COUNTRY-NOT-ALLOWED` | Confronta il prefisso dell’IBAN con il paese ammesso. |
| `VAL-BIC-MISSING` | Manca il BIC richiesto per il bonifico. Verifica il metodo di pagamento. |
| `VAL-BIC-INVALID` | Chiedi al fornitore di verificare il formato del BIC. |
| `VAL-VAT-REVERSE-CHARGE-NOT-ACCEPTED` | Verifica se accetti l’inversione contabile (`AE`). |
| `VAL-VAT-INTRA-COMMUNITY-NOT-ACCEPTED` | Controlla l’impostazione per le cessioni intracomunitarie (`K`). |

Se hai modificato un’impostazione, riavvia l’elaborazione. Se il fornitore ha corretto la fattura, elabora il nuovo file come documento separato.

[Passo successivo e rifiuto di un documento](validation-next-step-and-reject.md)
