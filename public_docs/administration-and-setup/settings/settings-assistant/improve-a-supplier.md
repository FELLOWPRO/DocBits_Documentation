---
description: >-
  Trovare il fornitore i cui documenti vengono corretti più spesso e trasformare
  una correzione ripetuta in una regola testata.
---

# Migliorare un fornitore

Se per lo stesso fornitore si corregge sempre lo stesso campo, può occuparsene una regola. L’Assistente Impostazioni trova queste correzioni, suggerisce una regola e la prova su documenti precedenti prima che Lei la attivi.

## Prima di iniziare

* È amministratore della Sua organizzazione.
* Ci sono almeno 10 documenti completati del fornitore negli ultimi 60 giorni e almeno 5 di essi sono stati corretti.

## Aprire l’ottimizzazione fornitori

Apra l’Assistente Impostazioni e digiti `/suppliers`, oppure chieda ad esempio «Quale fornitore causa più correzioni?» e faccia clic su **Trova il fornitore con più correzioni**.

## Esempio: manca sempre la condizione di pagamento

### 1. Scegliere il fornitore

L’elenco mostra i fornitori con più correzioni negli ultimi 60 giorni. Nell’esempio, tutte le 12 correzioni riguardano _Musterlieferant GmbH_. Faccia clic su **Mostra le cause**.

<figure><img src="../../../.gitbook/assets/flow-supplier-list-20261224-it.png" alt="Correzioni per fornitore con Musterlieferant GmbH, 12 correzioni in 12 documenti"><figcaption><p>Il fornitore con più correzioni è in alto.</p></figcaption></figure>

### 2. Leggere la regola suggerita

L’assistente mostra i campi corretti più spesso. Qui qualcuno ha inserito _30 days net_ come **Payment Terms** in ogni fattura. Le correzioni seguono uno schema fisso, quindi l’assistente suggerisce una regola. Vale solo per questo fornitore.

<figure><img src="../../../.gitbook/assets/flow-supplier-rule-20261224-it.png" alt="Regola suggerita: impostare Payment Terms su 30 days net, solo per questo fornitore, con il test su documenti precedenti"><figcaption><p>La regola suggerita e il suo test.</p></figcaption></figure>

Se non c’è uno schema fisso, l’assistente lo dice e non suggerisce nulla.

### 3. Controllare il test

L’assistente applica la regola a documenti precedenti senza modificarli e conta quanti sarebbero migliori, invariati o peggiori.

**Peggiori** significa che la regola sostituirebbe un valore corretto. Esamini ciascuno di questi documenti e selezioni **Ho esaminato questo documento**. Solo allora può attivare la regola.

### 4. Attivare la regola

Faccia clic su **Crea regola e attivala**. Se le regole erano disattivate per questo tipo di documento, vengono attivate anch’esse. L’assistente indica quali altre regole iniziano a funzionare di conseguenza.

<figure><img src="../../../.gitbook/assets/flow-supplier-active-20261224-it.png" alt="Regole create qui, con la nuova regola e il pulsante Annulla"><figcaption><p>La regola è attiva.</p></figcaption></figure>

In **Regole create qui** vedrà più avanti quante volte il campo è stato corretto prima e da allora. Servono almeno 10 documenti completati dopo l’attivazione.

## Ritirare la regola

Faccia clic su **Annulla** accanto alla regola. La regola viene disattivata. I documenti già elaborati restano come sono.

## Se non c’è alcun suggerimento

| Messaggio | Che cosa significa |
|---|---|
| Documenti completati: … | Una regola richiede almeno 10 documenti completati del fornitore. I documenti completati da poco vengono contati un po’ più tardi. |
| DocBits non legge questo fornitore in modo affidabile | Una regola non potrebbe essere limitata a questo fornitore. Verifichi prima il numero e il nome del fornitore. |
| Le correzioni non seguono uno schema fisso | Può comunque creare una regola manualmente con **Apri regole**. |

## Pagine correlate

* [Assistente Impostazioni: cosa può fare la chat](settings-assistant-chat.md)
