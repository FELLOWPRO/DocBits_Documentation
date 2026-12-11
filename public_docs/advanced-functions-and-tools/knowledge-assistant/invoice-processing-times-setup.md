# Configurare i tempi di elaborazione delle fatture

Con **Invoice processing times** Company Brain può spiegare, per una singola fattura, dove è andato il tempo di elaborazione: ricezione, creazione nel sistema, estrazione, convalida, approvazione, esportazione e pagamento, ciascuna con i giorni. Questa pagina è per gli **amministratori**. I tuoi utenti trovano gli esempi di domande in [Farsi spiegare in chat i tempi di elaborazione delle fatture](invoice-processing-times.md).

La funzione è un interruttore **per organizzazione** ed è **disattivata per impostazione predefinita**.

{% hint style="info" %}
Abbiamo misurato il comportamento qui descritto sulla nostra installazione di test DocBits Local il 28 novembre 2026. Come la funzione si comporti con le tue fatture e nel tuo ambiente non è oggetto di questa pagina.
{% endhint %}

## Attivarla

1. Apri **Company Brain** → **Settings** e scegli la scheda **Organisation**. Solo gli amministratori vedono questa scheda.
2. Scorri fino a **Functions**.
3. Attiva **Invoice processing times**.

L'impostazione vale per l'intera organizzazione. Nell'interfaccia in tedesco l'interruttore si chiama **Rechnungs-Durchlaufzeiten**.

## Prerequisiti

* **Dati e cronologia delle fatture presenti in DocBits.** L'assistente calcola i tempi a partire dalla cronologia del documento, dai dati della fattura e dal momento dell'importazione. Le fasi per le quali DocBits non ha alcuna voce vengono mostrate come «not recorded». Può riguardare approvazione, esportazione e pagamento per alcune fatture.
* **Per le condizioni contrattuali: contratti in una base di conoscenza.** Una condizione come il termine di pagamento di un accordo quadro viene **letta dall'assistente dai contratti** in una base di conoscenza. Non è memorizzata come campo strutturato. Per le fatture senza contratto l'assistente risponde «no structured contract» e lavora solo con i dati della fattura. Se i tuoi utenti vogliono confrontare le scadenze dell'ERP con le condizioni contrattuali, carica prima i contratti in una base di conoscenza. Vedi [Attività e dove trovarle](tasks-and-where-to-find-them.md).

## Chi vede quali fatture

La funzione segue la **vista della sotto-organizzazione dell'utente che fa la domanda**. Le fatture di altre sotto-organizzazioni non vengono trovate: l'assistente risponde «no invoice found» e non indica se la fattura esista. Un utente che segnala «no invoice found» per una fattura esistente sta quindi spesso lavorando in una sotto-organizzazione diversa.

## Cosa verificare dopo l'attivazione

1. Fai una domanda su **una fattura nota** tramite numero di fattura o ID del documento in **Chat** con l'agente **Smart Reasoning**.
2. Confronta ogni fase e i suoi giorni con la cronologia della fattura in DocBits.
3. Verifica una fattura senza contratto: dovresti vedere «no structured contract».
4. Verifica una fattura con contratto: se la condizione contrattuale e la scadenza dell'ERP differiscono, l'assistente indica la contraddizione.
5. Verifica come utente di **un'altra sotto-organizzazione** che la fattura non venga trovata.

## Protezione dei dati

* L'assistente lavora con i dati e la cronologia delle fatture della **tua organizzazione** e solo per le fatture che l'utente che chiede può vedere.
* Le condizioni contrattuali vengono lette dai contratti in una base di conoscenza. Verifica chi può aprire quella base di conoscenza prima di inserirvi dei contratti.

## Limiti di questa fase

* **Nessun importo.** La funzione spiega i tempi, non le somme. Manca l'importo di uno sconto per pagamento rapido; un termine di sconto superato può essere riconosciuto solo attraverso i giorni.
* **Una fattura per domanda.** Una valutazione su molte fatture è pianificata e **non disponibile**.
* **Le fasi non registrate** compaiono come «not recorded».
* **L'approvatore come persona non viene valutato.**
* **Giorni di calendario**, arrotondati: 8,83 giorni di approvazione vengono indicati come 9 giorni.

Vedi anche: [Farsi spiegare in chat i tempi di elaborazione delle fatture](invoice-processing-times.md), [Attività e dove trovarle](tasks-and-where-to-find-them.md) e [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md).
