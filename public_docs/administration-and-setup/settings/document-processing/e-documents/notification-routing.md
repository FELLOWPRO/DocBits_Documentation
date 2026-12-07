# Instradamento delle notifiche

<figure><img src="../../../../.gitbook/assets/einvoice-notification-routing-it.png" alt="Rotte di notifica"><figcaption><p>Assegnazione dei risultati di validazione agli agenti</p></figcaption></figure>

Quando una fattura elettronica in entrata non supera la validazione, DocBits può informare il fornitore del problema. **Instradamento delle notifiche** ti permette di decidere quale agente di notifica (un agente AI Workforce che prepara il messaggio) gestisce quale tipo di risultato, così che, ad esempio, i problemi sui dati bancari e quelli sulla partita IVA ricevano ciascuno un messaggio adatto.

Aprila in **Settings** → **Document Processing** → **E-Documents** → **Notification Routing**. Ha effetto solo quando **Validate incoming e-invoices** è attivo nelle [impostazioni E-Documents](README.md).

Ogni risultato bloccante attiva esattamente un agente: quello il cui prefisso del codice di risultato corrisponde in modo più specifico (il prefisso corrispondente più lungo). Ad esempio, un codice di risultato che inizia con un prefisso di regole aziendali tedesche viene gestito dalla rotta per le **regole aziendali tedesche**. Un risultato che non corrisponde a nessuna rotta va all'agente di notifica al fornitore predefinito.

## Rotte di notifica

Scegli chi gestisce ogni tipo di problema della fattura. Tutto ciò che non è elencato va all'agente predefinito:

| Rotta | Risultati coperti |
|-------|-------------------|
| **Regole aziendali colombiane** | Risultati delle regole aziendali specifiche della Colombia. |
| **Regole aziendali tedesche** | Risultati delle regole aziendali specifiche della Germania. |
| **Controlli IBAN / conto bancario** | Risultati sui dati di pagamento (checksum IBAN, lunghezza, paese). |
| **Controlli partita IVA** | Risultati sul formato della partita IVA. |
| **Tutto il resto** | Il fallback predefinito per tutto ciò che non corrisponde sopra. |

Per ogni rotta, scegli l'agente responsabile dal menu a discesa. **Avanzate (regole di codice personalizzate)** consente di instradare in base a un codice di risultato esatto quando serve un controllo più preciso rispetto alle rotte sopra.

{% hint style="warning" %}
Controlla l'assegnazione prima di modificarla: se una rotta punta all'agente sbagliato, i fornitori ricevono un messaggio che non corrisponde al problema.
{% endhint %}

## Agenti disponibili

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-it.png" alt="Registro degli agenti disponibili"><figcaption><p>Registro di sola lettura degli agenti AI Workforce</p></figcaption></figure>

La sezione **Agenti disponibili** è un registro di sola lettura degli agenti AI Workforce forniti con la tua installazione, ad esempio:

| Agente | Scopo |
|--------|-------|
| **Notifica fornitore predefinita** | E-mail generica di notifica al fornitore; l'agente jolly quando nessun agente più specifico corrisponde. |
| **Banking Bot** | Modello specializzato per i risultati sui dati di pagamento (correzioni IBAN/BIC). |
| **Tax Bot** | Notifica al fornitore specifica per la partita IVA. |
| **Compliance Bot** | Agente di notifica per i risultati legati alla conformità. |

Ogni agente mostra anche i prefissi di codice di risultato che gestisce per impostazione predefinita.
