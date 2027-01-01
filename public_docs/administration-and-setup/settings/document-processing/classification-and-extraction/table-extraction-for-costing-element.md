# Estrazione delle tabelle per l’elemento di costo

Gli elementi di costo sono addebiti o altri importi che compaiono come righe separate nella tabella della fattura, ad esempio il trasporto o un supplemento per l’imballaggio, e che vuoi contabilizzare in modo diverso dagli articoli ordinari. Se questa funzione è abilitata e il documento contiene righe estratte, DocBits può classificare tali righe rispetto agli elementi di costo configurati per l’organizzazione. Un revisore può correggere la classificazione di una riga nella tabella del documento.

## Abilitare l’impostazione

1. Come amministratore, apri **Classificazione Ed Estrazione** nelle impostazioni. Se la voce non compare nel menu, apri `/settings/classify-extract` nel tuo ambiente DocBits.
2. Nella scheda **Generale**, espandi **Estrazione**.
3. Sotto i campi richiesti, attiva **Estrazione della tabella per l'elemento di costo**.

<figure><img src="../../../../.gitbook/assets/doc-type-charge-0101-it.png" alt="Interruttore «Estrazione della tabella per l&#x27;elemento di costo» sopra «Estrazione automatica del codice fiscale»" width="800"><figcaption><p>Il primo interruttore abilita il riconoscimento degli elementi di costo. Nell’esempio è disattivato.</p></figcaption></figure>

{% hint style="info" %}
Il solo interruttore non crea elementi di costo né righe di fattura. Configura prima gli elementi e importa i dati necessari. La [guida alla configurazione degli elementi di costo](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md) collegata spiega l’esempio M3. Consulta [Classificazione ed estrazione](README.md) per gli altri controlli di estrazione.
{% endhint %}

## Rivedere o correggere una riga

Apri un documento la cui tabella della fattura contiene righe estratte ed esamina l’icona dell’elemento di costo accanto alla riga interessata. Seleziona l’icona per aprire le classificazioni disponibili. Scegli l’elemento di costo configurato corretto, oppure scegli **Uncategorize** se la riga è un articolo ordinario. Poi rivedi la riga risultante e i totali prima di salvare il documento.

Se l’icona o una classificazione mancano, verifica prima che il documento abbia righe estratte, che la funzione sia abilitata e che un elemento di costo sia configurato per l’organizzazione.
