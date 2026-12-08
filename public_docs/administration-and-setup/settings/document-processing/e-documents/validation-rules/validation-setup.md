# Configurazione della validazione e versioni accettate

Questa pagina spiega la procedura guidata di configurazione, le versioni XRechnung accettate e i profili ZUGFeRD / Factur-X accettati della pagina [Validazione delle fatture elettroniche](./) (**Settings → Document Processing → E-Documents → E-Invoice Validation**, scheda **Regole e politiche**). Solo gli amministratori dell'organizzazione possono modificare queste impostazioni.

Usa queste schede per decidere **quali fatture elettroniche accetti in assoluto** e **con quale rigore DocBits le giudica**. Farlo una volta, all'inizio, evita entrambi gli estremi: rifiutare fatture di fornitori che vuoi mantenere, oppure lasciar passare fatture che il tuo processo non è in grado di gestire.

## Configurazione della convalida

La scheda **Configurazione della convalida** mostra il tuo profilo di validazione attuale e il suo stato (ad esempio **Saved** e _B2G — Public sector receiver_). Fai clic su **Modifica risposte** per avviare la procedura guidata. La procedura ha due passaggi: **Setup** e **Review**.

Nel passaggio **Setup** scegli uno di cinque profili rapidi:

| Profilo rapido | Situazione aziendale | Cosa imposta |
| --- | --- | --- |
| **B2G — Public sector receiver** | Ricevi fatture XRechnung come ente pubblico tedesco. | Controlli più severi, accetta le versioni XRechnung 2.2 e successive e solo il profilo XRECHNUNG, blocca le fatture non valide e informa il fornitore. |
| **B2B Domestic** (predefinito) | Normali fatture tra imprese in Germania. | Gravità standard (predefinite KoSIT), accetta XRechnung 2.x e successive e i profili conformi a EN 16931, non blocca. |
| **B2B EU Cross-border** | Fatture di fornitori di altri paesi dell'UE. | Controlli più severi su identificazione e imposte, controlli bancari attenuati (IBAN non tedeschi), non blocca. |
| **Migration / Testing** | Inizi con le fatture elettroniche e vuoi che i fornitori si adeguino senza perdere fatture. | Ogni violazione è solo un'avvertenza, nulla viene bloccato. |
| **Custom** | Nessuno dei precedenti è adatto. | Parte dalla base B2B Domestic e ti guida con domande di dettaglio (formato del documento, dati bancari, imposte, identificazione, comportamento). |

Nel passaggio **Review** vedi cosa applicherà il validatore dopo il salvataggio: le categorie di regole, le versioni e i profili accettati e il comportamento di blocco e di notifica. Seleziona **Save & apply** per attivarlo.

{% hint style="warning" %}
La procedura guidata fa più che impostare le gravità. **Sostituisce anche le versioni e i profili accettati, l'impostazione di blocco e l'impostazione di notifica al fornitore**, e **sostituisce ogni modifica manuale delle gravità** che hai fatto nella [tabella delle regole](validation-rule-severities.md). DocBits mostra un avviso prima del salvataggio. Annota prima le tue modifiche manuali se vuoi ripristinarle. I [rapporti di convalida](validation-report.md) già salvati non cambiano.
{% endhint %}

Se non sei sicuro, inizia con **B2B Domestic** (non blocca nulla) e attiva **Blocco** per tipo di documento in un secondo momento, vedi [Validazione per ogni tipo di documento](validation-per-document-type.md).

## Versioni XRechnung accettate

La scheda **Accepted XRechnung versions** elenca le versioni XRechnung. Ogni versione ha un badge **current**, **deprecated** o **EOL** (fine vita), la sua data di rilascio e una nota. Seleziona le versioni che accetti e premi **Save**.

* **Scopo:** escludere le versioni che il tuo processo o il tuo ERP non è in grado di gestire, oppure obsolete.
* **Effetto:** una fattura la cui versione non è selezionata viene rifiutata prima di qualsiasi altro controllo, con il codice di risultato `VAL-VERSION-NOT-ALLOWED`. Questo controllo vale per il tipo di documento Invoice.
* **Confronto:** le versioni vengono confrontate per numero principale e secondario (ad esempio 3.0). Una fattura XRechnung non indica il numero di patch, quindi selezionando `3.0.2` vengono accettate anche le fatture della famiglia 3.0.
* **Accept all:** accetta ogni versione e anche quelle aggiunte in seguito. Viene salvato subito, senza **Save**. È il valore predefinito se non hai mai configurato una politica.
* **Almeno una voce:** non puoi salvare una selezione vuota. Se vuoi accettare tutto, usa **Accept all**.
* Le **versioni di anteprima** come 4.0 Preview sono elencate, ma non selezionate. Selezionale solo per test con fornitori che inviano già la nuova versione.
* **Rischio:** se rimuovi una versione che un fornitore invia ancora, le sue fatture vengono rifiutate. Controlla la base dei tuoi fornitori prima di deselezionare una versione **current**.

## Profili ZUGFeRD / Factur-X accettati

La scheda **Accepted ZUGFeRD / Factur-X profiles** funziona come quella delle versioni. I profili descrivono quanti dati contiene una fattura, da minimi a estesi:

| Profilo | Significato |
| --- | --- |
| **MINIMUM** | Solo i dati di base dell'intestazione. Badge **not EN 16931**. |
| **BASIC WL** | Dati di intestazione senza righe di fattura. Badge **not EN 16931**. |
| **BASIC** | Dati di intestazione e righe di fattura. |
| **EN 16931 / COMFORT** | Standard europeo completo. |
| **EXTENDED** | Standard più estensioni. |
| **XRECHNUNG (CIUS)** | La variante tedesca per il settore pubblico. |

Un documento che dichiara un profilo non compreso nella tua selezione viene rifiutato con `VAL-PROFILE-NOT-ALLOWED`. I semplici file XRechnung UBL non sono interessati. Seleziona **Accept all** oppure i profili e premi **Save**. Accetta i profili che i tuoi fornitori inviano davvero e che il tuo processo è in grado di gestire. I profili contrassegnati **not EN 16931** non contengono tutti i dati dello standard europeo, quindi i documenti in questi profili possono richiedere un completamento manuale.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-it-20261104.png" alt="Versioni XRechnung accettate"><figcaption><p>Versioni XRechnung accettate.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-severity-it-20261104.png" alt="Profili ZUGFeRD e Factur-X accettati"><figcaption><p>Profili ZUGFeRD e Factur-X accettati.</p></figcaption></figure>

## Gravità

Ogni regola di validazione ha una **gravità** che decide cosa succede quando si attiva. Gli stessi nomi sono mostrati nella scheda **What do these severities mean?** della pagina:

| Gravità | Effetto |
| --- | --- |
| **Fatal error** | Interrompe subito la validazione. Non viene eseguito nessun altro controllo. Se il documento viene bloccato dipende anche dall'impostazione **Blocco** del tipo di documento. |
| **Error** | Il documento viene rifiutato. Gli altri risultati dello stesso documento vengono comunque mostrati e il fornitore viene informato se è attivato. Con **Blocco** disattivato per il tipo di documento, il documento non viene fermato. |
| **Warning** | Compare nel rapporto di convalida, ma il documento prosegue normalmente nel flusso. |
| **Information** | Registrato solo a titolo informativo. Non rifiuta né blocca il documento. |

Continua con: [Gravità delle regole](validation-rule-severities.md) e [Validazione per ogni tipo di documento](validation-per-document-type.md).
