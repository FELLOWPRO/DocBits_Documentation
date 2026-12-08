# Configurazione della validazione e versioni accettate

Questa pagina spiega la procedura guidata di configurazione, le versioni XRechnung accettate e i profili ZUGFeRD / Factur-X accettati della pagina [Validazione delle fatture elettroniche](./) (**Impostazioni → Elaborazione documenti → Documenti elettronici → Validazione della fattura elettronica**, scheda **Regole e politiche**). Solo gli amministratori dell'organizzazione possono modificare queste impostazioni.

Usa queste schede per decidere **quali fatture elettroniche accetti in assoluto** e **con quale rigore DocBits le giudica**. Farlo una volta, all'inizio, evita entrambi gli estremi: rifiutare fatture di fornitori che vuoi mantenere, oppure lasciar passare fatture che il tuo processo non è in grado di gestire.

## Configurazione della convalida

La scheda **Configurazione della convalida** mostra il tuo profilo di validazione attuale e il suo stato (ad esempio **Salvato** e _B2G — Ente pubblico ricevente_). Fai clic su **Modifica risposte** per avviare la procedura guidata. La procedura ha due passaggi: **Setup** e **Review**.

Nel passaggio **Setup** scegli uno di cinque profili rapidi (domanda **Quale scenario si adatta alla vostra organizzazione?**):

<figure><img src="../../../../../.gitbook/assets/einvoice-wizard-step1-20261207-it.png" alt="Passaggio 1 della procedura guidata di validazione con i cinque profili rapidi"><figcaption><p>Passaggio 1 della procedura guidata: i cinque profili rapidi.</p></figcaption></figure>

| Profilo rapido | Situazione aziendale | Cosa imposta |
| --- | --- | --- |
| **B2G — Ente pubblico ricevente** | Ricevi fatture XRechnung come ente pubblico tedesco. | Controlli più severi, accetta le versioni XRechnung 2.2 e successive e solo il profilo XRECHNUNG, blocca le fatture non valide e informa il fornitore. |
| **B2B nazionale — Standard tedesco B2B** (predefinito) | Normali fatture tra imprese in Germania. | Gravità standard (predefinite KoSIT), accetta XRechnung 2.x e successive e i profili conformi a EN 16931, non blocca. |
| **B2B UE Transfrontaliero** | Fatture di fornitori di altri paesi dell'UE. | Controlli più severi su identificazione e imposte, controlli bancari attenuati (IBAN non tedeschi), non blocca. |
| **Migrazione / Test** | Inizi con le fatture elettroniche e vuoi che i fornitori si adeguino senza perdere fatture. | Ogni violazione è solo un'avvertenza, nulla viene bloccato. |
| **Personalizzato — rispondi a domande dettagliate** | Nessuno dei precedenti è adatto. | Parte dalla base B2B nazionale e ti guida con domande di dettaglio (formato del documento, dati bancari, imposte, identificazione, comportamento). |

Nel passaggio **Review** vedi cosa applicherà il validatore dopo il salvataggio: le categorie di regole, le versioni e i profili accettati e il comportamento di blocco e di notifica. Seleziona **Save & apply** per attivarlo.

{% hint style="warning" %}
La procedura guidata fa più che impostare le gravità. **Sostituisce anche le versioni e i profili accettati, l'impostazione di blocco e l'impostazione di notifica al fornitore**, e **sostituisce ogni modifica manuale delle gravità** che hai fatto nella [tabella delle regole](validation-rule-severities.md). DocBits mostra un avviso prima del salvataggio. Annota prima le tue modifiche manuali se vuoi ripristinarle. I [rapporti di convalida](validation-report.md) già salvati non cambiano.
{% endhint %}

Se non sei sicuro, inizia con **B2B nazionale — Standard tedesco B2B** (non blocca nulla) e attiva **Blocco** per tipo di documento in un secondo momento, vedi [Validazione per ogni tipo di documento](validation-per-document-type.md).

## Versioni XRechnung accettate

La scheda **Versioni XRechnung accettate** elenca le versioni XRechnung. Ogni versione ha un badge **attuale**, **deprecato** o **EOL** (fine vita), la sua data di rilascio e una nota. Seleziona le versioni che accetti e premi **Salva**.

* **Scopo:** escludere le versioni che il tuo processo o il tuo ERP non è in grado di gestire, oppure obsolete.
* **Effetto:** una fattura la cui versione non è selezionata viene rifiutata prima di qualsiasi altro controllo, con il codice di risultato `VAL-VERSION-NOT-ALLOWED`. Questo controllo vale per il tipo di documento Invoice.
* **Confronto:** le versioni vengono confrontate per numero principale e secondario (ad esempio 3.0). Una fattura XRechnung non indica il numero di patch, quindi selezionando `3.0.2` vengono accettate anche le fatture della famiglia 3.0.
* **Accetta tutto:** accetta ogni versione e anche quelle aggiunte in seguito. Viene salvato subito, senza **Salva**. È il valore predefinito se non hai mai configurato una politica.
* **Almeno una voce:** non puoi salvare una selezione vuota. Se vuoi accettare tutto, usa **Accetta tutto**.
* Le **versioni di anteprima** come 4.0 Preview sono elencate, ma non selezionate. Selezionale solo per test con fornitori che inviano già la nuova versione.
* **Rischio:** se rimuovi una versione che un fornitore invia ancora, le sue fatture vengono rifiutate. Controlla la base dei tuoi fornitori prima di deselezionare una versione **current**.

## Profili ZUGFeRD / Factur-X accettati

La scheda **Profili ZUGFeRD / Factor-X accettati** funziona come quella delle versioni. I profili descrivono quanti dati contiene una fattura, da minimi a estesi:

| Profilo | Significato |
| --- | --- |
| **MINIMUM** | Solo i dati di base dell'intestazione. Badge **non conforme alla norma EN 16931**. |
| **BASIC WL** | Dati di intestazione senza righe di fattura. Badge **non conforme alla norma EN 16931**. |
| **BASIC** | Dati di intestazione e righe di fattura. |
| **EN 16931 / COMFORT** | Standard europeo completo. |
| **EXTENDED** | Standard più estensioni. |
| **XRECHNUNG (CIUS)** | La variante tedesca per il settore pubblico. |

Un documento che dichiara un profilo non compreso nella tua selezione viene rifiutato con `VAL-PROFILE-NOT-ALLOWED`. I semplici file XRechnung UBL non sono interessati. Seleziona **Accetta tutto** oppure i profili e premi **Salva**. Accetta i profili che i tuoi fornitori inviano davvero e che il tuo processo è in grado di gestire. I profili contrassegnati **non conforme alla norma EN 16931** non contengono tutti i dati dello standard europeo, quindi i documenti in questi profili possono richiedere un completamento manuale.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-20261207-it.png" alt="La scheda Configurazione della convalida e la scheda Versioni XRechnung accettate con le caselle delle versioni"><figcaption><p>Versioni XRechnung accettate.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-20261207-it.png" alt="La scheda Profili ZUGFeRD / Factor-X accettati con le caselle dei profili"><figcaption><p>Profili ZUGFeRD e Factur-X accettati.</p></figcaption></figure>

## Gravità

Ogni regola di validazione ha una **gravità** che decide cosa succede quando si attiva. Gli stessi nomi sono mostrati nella scheda **Che cosa significano questi livelli di gravità?** della pagina:

| Gravità | Effetto |
| --- | --- |
| **Errore fatale** | Interrompe subito la validazione. Non viene eseguito nessun altro controllo. Se il documento viene bloccato dipende anche dall'impostazione **Blocco** del tipo di documento. |
| **Errore** | Il documento viene rifiutato. Gli altri risultati dello stesso documento vengono comunque mostrati e il fornitore viene informato se è attivato. Con **Blocco** disattivato per il tipo di documento, il documento non viene fermato. |
| **Avvertimento** | Compare nel rapporto di convalida, ma il documento prosegue normalmente nel flusso. |
| **Informazioni** | Registrato solo a titolo informativo. Non rifiuta né blocca il documento. |

Continua con: [Gravità delle regole](validation-rule-severities.md) e [Validazione per ogni tipo di documento](validation-per-document-type.md).
