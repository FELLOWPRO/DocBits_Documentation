# AI Table

Usa AI Table per verificare le righe estratte, correggere le colonne e salvare istruzioni adatte al layout di un fornitore. Scegli qui sotto la guida per la tua attività. Structured Output ha una propria guida di configurazione, con Predefinito/Sì/No, override, l'anteprima e un esempio pratico.

* [Impostazioni e override](configuration.md)
* [Structured Output per le tabelle](structured-output.md)
* [Colonne e correzioni](columns-and-corrections.md)
* [Istruzioni AI](ai-instructions.md)
* [Tag di AI Table](ai-table-tags.md)
* [Spiegare l'estrazione e risolvere i problemi](explain-extraction.md)
* [Assistente e permessi](assistant-and-permissions.md)
* [Video](videos.md)

<figure><img src="../../../.gitbook/assets/anatomy-ai-table.svg" alt="Illustrazione isometrica di un lettore di tabelle: una testina di lettura con una cartuccia di istruzioni scansiona la tabella di un documento, un pannello di connessione collega ogni colonna restituita a una colonna configurata, e le colonne configurate stanno come contenitori con una manopola Use AI a tre posizioni ciascuna."><figcaption><p>L'AI legge la tabella e restituisce le colonne. Ogni colonna restituita viene mappata a una colonna di tabella configurata (una colonna restituita senza mappatura resta nascosta), ogni colonna configurata ha la propria impostazione "Utilizzare l'IA" (Predefinito, Sì o No), e le istruzioni AI e <strong>Salva come addestramento</strong> determinano il modo in cui vengono letti i documenti successivi con lo stesso layout del fornitore.</p></figcaption></figure>

## Quando ottieni la tabella AI

* **Estrazione della tabella AI** attivata da un amministratore (**Impostazioni → Elaborazione dei documenti → Classificazione ed estrazione**, vedi [Impostazioni per gli amministratori](.#settings-for-admins)). Se è disattivata, l'area della tabella mostra _La tabella AI verrà visualizzata qui. Abilitazione in …_.
* Controlla il testo leggibile o l'input Vision selezionato. Le regole classiche di tabella salvate possono ancora determinare il percorso effettivo della tabella; controlla [quale percorso di estrazione è stato realmente usato](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).
* Le singole colonne hanno una propria selezione "Utilizzare l'IA" a tre stati. Controlla anche la fonte effettiva e le regole salvate per il layout, oltre a questa selezione; attivare Structured Output non sostituisce ogni tabella basata su regole.

Quale livello AI legge la tabella (Fast, Full, Nexus) è impostato per organizzazione e può essere sovrascritto per layout, vedi [Modello AI specifico per fornitore](../validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md).

## La tabella AI a colpo d'occhio

<figure><img src="../../../.gitbook/assets/ai-table-overview-it.png" alt="Tabella AI estratta con le intestazioni delle colonne e quattro righe"><figcaption><p>Le due schede, la tabella AI estratta e le intestazioni delle sue colonne.</p></figcaption></figure>

* **Schede.** _AI Tabella estratta_ è ciò che l'AI ha letto. _Tabella estratta_ è la tabella classica ottenuta dalle regole addestrate. La scheda AI si apre per impostazione predefinita quando il documento ha una tabella AI.
* **Intestazione di colonna.** Ogni colonna mostra il proprio nome, un piccolo simbolo di **origine** (passa il mouse: _IA · mappatura_, _IA · sinonimo_ e così via indicano come l'AI ha abbinato la colonna), un menu con i **tre puntini** e, per una colonna mappata, un **pulsante con il nome** su cui puoi fare clic per cambiare quale colonna è.
* **Pulsanti di riga.** La **x** all'inizio di una riga rimuove quella riga. Fai clic con il pulsante destro su una riga per _Selezionare come costo aggiuntivo_ / _Rimuovere come costo aggiuntivo_.
* **Barra degli strumenti in basso.** Le icone in fondo alla schermata aggiungono o nascondono colonne e righe, vedi [Barra degli strumenti in basso](columns-and-corrections.md#barra-degli-strumenti-a-pie-di-pagina).
* **Scheda delle istruzioni AI** sotto la tabella: prompt, colonne aggiuntive, **Modifica del test**, **Applicare**, **Salva come addestramento**, **Cancellare**, **Esportazione**, vedi [Dare le istruzioni all'AI](.#give-the-ai-instructions).

{% hint style="info" %}
I controlli delle colonne funzionano solo se puoi modificare il documento. Se sono disattivati, il documento è in sola lettura o bloccato in un'altra sessione. Quando il banner rosso indica che il documento è bloccato dal tuo stesso utente in un'altra sessione, **Sbloccare** assume il blocco.
{% endhint %}

## Estrarre di nuovo la tabella AI <a id="re-extract-the-ai-table"></a>

Non esiste un unico pulsante per una nuova esecuzione dell'AI. Ciò che accade dipende da che cosa modifichi:

| Vuoi | Usa | Che cosa succede |
| --- | --- | --- |
| Far leggere la tabella all'AI in modo diverso | **Prompt per l'IA** o **Colonne aggiuntive per l'IA**, poi **Applicare** | L'AI rilegge la tabella di questo documento. |
| Modificare la mappatura delle colonne, le colonne nascoste o **Extract From** | I comandi delle colonne | DocBits ricostruisce la tabella dal risultato AI salvato. Nessuna nuova esecuzione dell'AI. |
| Vedere prima il risultato | **Modifica del test** (compare dopo una modifica) | Mostra un confronto. Non viene scritto nulla. |
| Estrarre senza le regole salvate | **Cancellare** nella scheda delle istruzioni AI | Elimina le regole di tabella salvate di questo layout, anche per i documenti successivi, ed estrae di nuovo la tabella. |
| Usare un altro modello AI, l'estrazione strutturata o E-Text | **Altre opzioni** (solo amministratori) | Salva l'impostazione per questo layout e riavvia il documento. |
| Rielaborare l'intero documento | [Riavviare il documento](../dashboard/row-actions.md) | Rilegge tutti i campi e la tabella con le impostazioni attuali e l'addestramento salvato. |

{% hint style="info" %}
**Applicare** non avvia una nuova esecuzione dell'AI se il prompt e le colonne aggiuntive sono invariati. Anche dopo **Cancellare** o un riavvio DocBits può riutilizzare una risposta AI salvata per questo documento, se contenuto, istruzioni e impostazioni sono uguali. La tabella può quindi restare identica.
{% endhint %}

Passaggi: [Estrarre di nuovo la tabella AI passo per passo](ai-instructions.md#re-extract-the-ai-table-step-by-step).


## Impostazioni per gli amministratori <a id="settings-for-admins"></a>

Continua qui: [Impostazioni e override](configuration.md).

### Usa AI per colonna

Continua qui: [Structured Output per le tabelle](structured-output.md).

<a id="pick-the-right-column-remap"></a>
<a id="the-three-dots-menu"></a>
<a id="footer-toolbar"></a>

## Modificare una colonna

Continua qui: [Colonne e correzioni](columns-and-corrections.md).

<a id="suggest-with-nexus"></a>
<a id="test-apply-save-what-each-button-does"></a>

## Dare le istruzioni all'AI <a id="give-the-ai-instructions"></a>

Continua qui: [Istruzioni AI](ai-instructions.md).


## Vedere che cosa ha fatto l'AI

Continua qui: [Spiegare l'estrazione e risolvere i problemi](explain-extraction.md).


## Esempi pratici

Continua qui: [Spiegare l'estrazione e risolvere i problemi](explain-extraction.md).

<a id="suggest-a-rule-to-your-admin"></a>

## L'Assistente e la tabella AI

Continua qui: [Assistente e permessi](assistant-and-permissions.md).


## Chi può fare che cosa

Continua qui: [Assistente e permessi](assistant-and-permissions.md).

<a id="1-read-the-ai-table"></a>
<a id="2-fix-a-column-and-teach-docbits"></a>
<a id="3-three-typical-problems"></a>
<a id="4-discount-tax-and-zero-quantity-lines"></a>
<a id="5-what-the-ai-already-reads-correctly"></a>
<a id="6-the-assistant-and-who-can-change-what"></a>

## Serie di video

Continua qui: [Video](videos.md#video-series).


## Video per amministratori: modificare una colonna

Continua qui: [Video](videos.md#admin-column).

## Pagine correlate

* [Tag e istruzioni di AI Table](ai-table-tags.md)
* [Training Line Fields / Table Training](../../../administration-and-setup/setup/document-training/training-line-fields-table-training)
* [Modello AI specifico per fornitore](../validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md)
* [Quale percorso di estrazione è stato usato?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md)
* [Touchless Intelligence](../../../administration-and-setup/analytics-dashboard/touchless-intelligence)
