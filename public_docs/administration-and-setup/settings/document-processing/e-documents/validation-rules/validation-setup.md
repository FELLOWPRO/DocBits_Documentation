# Configurazione della validazione e versioni accettate

Questa pagina spiega la procedura guidata di configurazione, le versioni XRechnung accettate e i profili accettati della pagina [Validazione della fattura elettronica](./). Solo gli amministratori dell'organizzazione possono modificare queste impostazioni.

## Configurazione della validazione

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-it-20261104.png" alt="Versioni XRechnung accettate. In questa versione alcuni testi dell’interfaccia possono essere ancora in inglese o tradotti in modo errato. La guida ne spiega il significato; le schermate mostrano l’interfaccia originale."><figcaption><p>Versioni XRechnung accettate. In questa versione alcuni testi dell’interfaccia possono essere ancora in inglese o tradotti in modo errato. La guida ne spiega il significato; le schermate mostrano l’interfaccia originale.</p></figcaption></figure>

La scheda **Validation Setup** mostra il tuo profilo di validazione attuale: il risultato della procedura guidata di configurazione, ad esempio *B2G — Public Sector Receiver* (fatture dei fornitori alle autorità pubbliche). Fai clic su **Edit answers** per eseguire di nuovo la procedura guidata. La procedura chiede della tua situazione, ad esempio se ricevi fatture come cliente del settore pubblico o come cliente business, e dalle risposte imposta lo standard rispetto al quale le tue fatture vengono convalidate.

## Versioni XRechnung accettate

L'elenco **Accepted XRechnung versions** mostra tutte le versioni di XRechnung. Seleziona le versioni che accetti. Una fattura la cui versione non è selezionata viene rifiutata prima di qualsiasi altro controllo, con il codice di risultato `VAL-VERSION-NOT-ALLOWED`. Se nessuna versione è selezionata, il filtro è disattivato e ogni versione viene accettata. Ogni versione è contrassegnata come **current**, **deprecated** o **EOL** insieme alla sua data di rilascio.

## Profili accettati

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-severity-it-20261104.png" alt="Profili ZUGFeRD e Factur-X accettati. In questa versione alcuni testi dell’interfaccia possono essere ancora in inglese o tradotti in modo errato. La guida ne spiega il significato; le schermate mostrano l’interfaccia originale."><figcaption><p>Profili ZUGFeRD e Factur-X accettati. In questa versione alcuni testi dell’interfaccia possono essere ancora in inglese o tradotti in modo errato. La guida ne spiega il significato; le schermate mostrano l’interfaccia originale.</p></figcaption></figure>

Scegli quali **profili** accettare (BASIC WL, BASIC, EN 16931 / COMFORT, EXTENDED, XRECHNUNG (CIUS)) tramite **Accept all** / **Clear**, quindi **Save**.

I profili descrivono quanti dati contiene una fattura elettronica, da minimi (BASIC WL) a estesi (EXTENDED). Accetta i profili che i tuoi fornitori inviano davvero e che il tuo processo è in grado di gestire, e deseleziona gli altri.

## Gravità


Ogni regola di validazione ha una **gravità** che decide cosa succede quando si attiva:

| Gravità | Effetto |
|---------|---------|
| **FATAL** | L’errore è così grave che ulteriori controlli non sono possibili, quindi DocBits interrompe la fase di validazione corrente. Il blocco dell’elaborazione dipende anche da **Blocking** per il tipo di documento. |
| **ERROR** | Un errore di validazione. Con **Blocking** attivo, il documento passa allo stato **Error**. È distinto dall’azione manuale **Reject document**. |
| **WARNING** | Compare nel report di validazione, ma il documento prosegue normalmente nel flusso. |
| **INFO** | Un messaggio informativo nel rapporto di convalida. Non blocca il documento. |

### Cosa cambia la procedura guidata

La scheda **Validation Setup** apre la stessa procedura guidata con **Edit answers**. La procedura guidata **sostituisce l'intero insieme delle modifiche di gravità delle regole** della tua organizzazione, incluse tutte le sovrascritture fatte nella [tabella delle regole](validation-rule-severities.md). DocBits ti avvisa prima del salvataggio. Controlla con attenzione il passaggio **Review and apply** e annota prima le tue sovrascritture se vuoi ripristinarle.

Continua con: [Gravità delle regole](validation-rule-severities.md) e [Validazione per ogni tipo di documento](validation-per-document-type.md).
