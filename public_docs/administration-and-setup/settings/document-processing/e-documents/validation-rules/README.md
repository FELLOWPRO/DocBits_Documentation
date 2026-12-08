# Validazione delle fatture elettroniche

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/einvoice-validation/v1/it.mp4" %}

La pagina **Validazione delle fatture elettroniche** controlla come DocBits convalida le fatture elettroniche in entrata, in modo che le fatture che violano lo standard non arrivino inosservate al tuo processo di registrazione. Si basa sul set di regole ufficiale **KoSIT XRechnung + ZUGFeRD** e su ulteriori controlli di DocBits, e permette di adattare la gravità di ogni regola per la tua organizzazione. Aprila in **Impostazioni → Elaborazione documenti → Documenti elettronici → Validazione della fattura elettronica** (in precedenza _Validation Rules_). Il gruppo della barra laterale **Documenti elettronici** contiene anche **Azioni** e **Mappatura del codice tributario**.

La pagina ha due schede: **Regole e politiche** (tutte le impostazioni) e **Registro delle modifiche** (chi ha cambiato cosa). Solo gli amministratori dell'organizzazione possono cambiare queste impostazioni.

> Questa pagina riguarda le **fatture elettroniche** (XRechnung, ZUGFeRD, Factur-X). Non è la stessa cosa di **Data Validation Rules**, che controllano i campi estratti dai documenti.

## Cosa c'è in questa pagina

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-it.png" alt="Pagina Validazione della fattura elettronica, scheda Regole e politiche, con la tabella Validazione per ogni tipo di documento e gli interruttori Abilitato e Blocco"><figcaption><p>Validazione e blocco per tipo di documento.</p></figcaption></figure>

La scheda **Regole e politiche** contiene, dall'alto verso il basso: la tabella **Validazione per ogni tipo di documento**, la scheda **Configurazione della convalida**, le schede **Versioni XRechnung accettate** e **Profili ZUGFeRD / Factor-X accettati**, la spiegazione **Che cosa significano questi livelli di gravità?** e la tabella con tutte le regole.

| Argomento | Cosa fa | Per chi |
| ----------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| [Configurazione della validazione e versioni accettate](validation-setup.md) | La procedura guidata, le versioni XRechnung accettate, i profili accettati e cosa significa ogni gravità. | Amministratori dell'organizzazione |
| [Gravità delle regole](validation-rule-severities.md) | La tabella delle regole: modificare la gravità di ogni regola per la tua organizzazione. | Amministratori dell'organizzazione |
| [Validazione per ogni tipo di documento](validation-per-document-type.md) | Attivare la validazione (**Abilitato**) e decidere se un controllo fallito blocca il documento (**Blocco**). Ogni modifica richiede una conferma. | Amministratori dell'organizzazione |
| [Registro delle modifiche](validation-change-log.md) | Ogni modifica delle impostazioni: quando, chi, quale regola, da → a. | Amministratori dell'organizzazione |
| [La schermata di errore per una fattura elettronica rifiutata](validation-error-screen.md) | Cosa vedi quando carichi un XML errato: la spiegazione, la riga difettosa e il passo successivo. | Tutti coloro che elaborano fatture |
| [Rapporto di convalida](validation-report.md) | Cosa vede un utente quando una fattura fallisce: i risultati in linguaggio semplice. Si apre dal documento, non da questa pagina. | Tutti coloro che elaborano fatture |
| [Passo successivo e rifiuto di un documento](validation-next-step-and-reject.md) | Cosa fare dopo aver letto il rapporto, i download del rapporto e **Reject document**. | Tutti coloro che elaborano fatture |
