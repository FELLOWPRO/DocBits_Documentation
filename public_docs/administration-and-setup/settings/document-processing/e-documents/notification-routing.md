# Instradamento delle notifiche

<figure><img src="../../../../.gitbook/assets/edoc-notification-routing-20261207-it.png" alt="La pagina Agenti di notifica AI Workforce con le cinque rotte di notifica, la sezione Avanzato compressa e le schede degli agenti disponibili"><figcaption><p>Instradamento delle notifiche: le rotte, la sezione Avanzato e gli agenti disponibili.</p></figcaption></figure>

Quando una fattura elettronica in entrata non supera la validazione, DocBits può informare il fornitore del problema. **Instradamento delle notifiche** ti permette di decidere quale agente di notifica (un agente AI Workforce che prepara il messaggio) gestisce quale tipo di risultato, così che, ad esempio, i problemi sui dati bancari e quelli sulla partita IVA ricevano ciascuno un messaggio adatto.

Aprila in **Impostazioni** → **Elaborazione documenti** → **Documenti elettronici** → **Azioni** (il titolo della pagina è **Agenti di notifica AI Workforce**). Ha effetto solo quando **Validate incoming e-invoices** e **Notify supplier on rejection** sono attivi nelle [impostazioni E-Documents](README.md).

DocBits sceglie il prefisso più lungo che corrisponde al codice. Per esempio, `BR-DE-15` ha la precedenza su `BR-DE-`. Senza corrispondenze interviene l’agente predefinito. Tre errori IBAN assegnati allo stesso agente generano una sola attività per convalida. Un errore IVA assegnato a un agente diverso ne genera un’altra.

Il rifiuto attiva il blocco. Se prosegui, il rapporto conserva gli errori. La sola registrazione li converte in avvisi salvo quando il controllo si interrompe. In questa modalità DocBits non blocca la fattura e non avvisa il fornitore.

Il rifiuto manuale salva il motivo senza inviare email. Prima di scrivere al fornitore, verifica se la convalida automatica ha già generato una notifica. [Passo successivo e rifiuto di un documento](validation-rules/validation-next-step-and-reject.md)

## Rotte di notifica

Scegli chi gestisce ogni tipo di problema della fattura. Tutto ciò che non è elencato va all'agente predefinito:

| Rotta | Prefisso del codice | Risultati coperti |
| ----- | ------------------- | ----------------- |
| **Regole aziendali EN 16931** | `BR-CO-` | Identificazione del venditore ([BR-CO-26](https://docs.peppol.eu/poacc/billing/3.0/rules/ubl-tc434/BR-CO-26/)) |
| **Regole commerciali tedesche** | `BR-DE-` | Risultati delle regole aziendali tedesche di XRechnung. |
| **IBAN / assegni di conto bancario** | `VAL-IBAN-` | Risultati sui dati di pagamento (checksum IBAN, lunghezza, paese). |
| **IVA** | `VAL-VAT-` | Include anche le restrizioni sulla categoria IVA. |
| **Tutto il resto** | `*` | Il fallback predefinito per tutto ciò che non corrisponde sopra. |

Per ogni rotta, scegli l'agente responsabile dal menu a discesa.

* **Scopo:** il menu a discesa decide quale messaggio riceve il fornitore per quel tipo di problema.
* **Quando modificarlo:** quando una famiglia di risultati richiede un messaggio più specifico di quello generico, ad esempio la richiesta di un conto bancario corretto per i risultati IBAN.
* **Salvataggio:** una modifica viene salvata subito quando selezioni un agente e compare un messaggio di conferma. Non c'è un pulsante di salvataggio separato.
* **Predefinito:** ogni rotta usa la notifica al fornitore predefinita. Scegliendo **Standard (agente predefinito)** la rotta viene rimossa, così i risultati ricadono sull'agente predefinito.
* **Rischio:** se una rotta punta all'agente sbagliato, i fornitori ricevono un messaggio che non corrisponde al problema.

## Avanzato (regole di codice personalizzate)

La sezione **Avanzato (regole di codice personalizzate)** è compressa per impostazione predefinita. Usala quando le rotte sopra sono troppo generiche, ad esempio per inviare una singola regola a un agente specifico.

1. Espandi **Avanzato (regole di codice personalizzate)**.
2. Fai clic su **Aggiungi percorso binario**.
3. In **A quali risultati si applica?** scegli una famiglia di regole o una singola regola. Solo se ti serve un prefisso di codice che non è nell'elenco, attiva **Inserisci un prefisso personalizzato (esperto)** e digita il prefisso.
4. Scegli l'**Agente**.
5. Lascia **Abilitato** attivo perché la rotta abbia effetto. Disattivalo per conservare la rotta senza usarla.
6. Fai clic su **Salva** (oppure su **Annulla** per chiudere la finestra **Aggiungi percorso** senza salvare).

<figure><img src="../../../../.gitbook/assets/edoc-notification-add-route-20261207-it.png" alt="La finestra Aggiungi percorso con A quali risultati si applica, l'interruttore del prefisso personalizzato, Agente e Abilitato"><figcaption><p>La finestra Aggiungi percorso, aperta da Avanzato (regole di codice personalizzate).</p></figcaption></figure>

Una rotta personalizzata si applica a ogni risultato il cui codice inizia con il valore scelto. Quando più rotte corrispondono, vince il prefisso più lungo, quindi una rotta per una singola regola prevale su una rotta per una famiglia. Un `*` finale viene ignorato e il prefisso `*` da solo corrisponde a ogni risultato. Senza rotte personalizzate la sezione mostra «Nessun percorso personalizzato.». Le rotte personalizzate possono essere eliminate di nuovo dall'elenco.

{% hint style="warning" %}
Controlla l'assegnazione prima di modificarla: se una rotta punta all'agente sbagliato, i fornitori ricevono un messaggio che non corrisponde al problema.
{% endhint %}

## Agenti disponibili

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-it.png" alt="Registro degli agenti disponibili"><figcaption><p>Registro di sola lettura degli agenti AI Workforce</p></figcaption></figure>

La sezione **Agenti disponibili** è un registro di sola lettura degli agenti AI Workforce forniti con la tua installazione. Ogni scheda mostra la descrizione dell'agente, il nome tecnico del task e i prefissi dei codici di risultato che l'agente gestisce per impostazione predefinita:

| Agente | Scopo | Prefissi predefiniti |
| ------ | ----- | -------------------- |
| **Notifica del fornitore predefinito** | E-mail generica di notifica al fornitore con codice della regola, nome del campo e una breve motivazione; l'agente jolly. | `*` |
| **Banking Bot — Correzioni IBAN/BIC** | Modello per i risultati sui dati di pagamento; chiede al fornitore un conto bancario corretto prima che la fattura possa essere pagata. | `VAL-IBAN-` |
| **Tax Bot — Correzioni IVA/codice fiscale** | Spiega il formato della partita IVA specifico del paese e chiede al fornitore una correzione. | `VAL-VAT-` |
| **Bot per la conformità — KoSIT / B2G** | E-mail orientata alla conformità per i rifiuti Schematron di KoSIT XRechnung ed EN 16931; richiama la regola specifica. | `BR-DE-`, `BR-CO-` |
