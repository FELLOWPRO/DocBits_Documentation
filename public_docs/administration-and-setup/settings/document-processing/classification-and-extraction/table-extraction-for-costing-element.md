# Estrazione delle tabelle per l’elemento di costo

Gli elementi di costo sono addebiti o altri importi che compaiono come righe separate nella tabella della fattura, ad esempio il trasporto o un supplemento per l’imballaggio, e che vuoi contabilizzare in modo diverso dagli articoli ordinari. Se questa funzione è abilitata e il documento contiene righe estratte, DocBits può classificare tali righe rispetto agli elementi di costo configurati per l’organizzazione. Un revisore può correggere la classificazione di una riga nella tabella del documento.

## Abilitare l’impostazione

1. Apri **Settings → Document Processing → Classification and Extraction** (gruppo **Document Processing** della barra laterale).
2. Rimani su **General** ed espandi **Extraction**.
3. Trova **Table extraction for costing element** sotto i campi richiesti per l’estrazione delle tabelle. Un amministratore può attivare questo interruttore per l’organizzazione.

<figure><img src="../../../../.gitbook/assets/costing-table-extraction-setting-en.png" alt="The Extraction section of the Classification and Extraction settings with the switches Table Extraction, AI Table extraction, Use Table Extraction Vision, Use Structured Extraction, Table extraction for costing element, Auto extract tax code, Save extraction rules, Extract hidden fields and the AI model selector"><figcaption><p><em>Immagine · inglese</em> — L’interruttore <strong>Table extraction for costing element</strong> si trova tra <strong>Use Structured Extraction (AI)</strong> e <strong>Auto extract tax code</strong>.</p></figcaption></figure>

{% hint style="info" %}
Il solo interruttore non crea elementi di costo né righe di fattura. Configura prima gli elementi e importa i dati necessari. La [guida alla configurazione degli elementi di costo](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md) collegata spiega l’esempio M3. Consulta [Classificazione ed estrazione](README.md) per gli altri controlli di estrazione.
{% endhint %}

## Rivedere o correggere una riga

Apri un documento la cui tabella della fattura contiene righe estratte ed esamina l’icona dell’elemento di costo accanto alla riga interessata. Seleziona l’icona per aprire le classificazioni disponibili. Scegli l’elemento di costo configurato corretto, oppure scegli **Uncategorize** se la riga è un articolo ordinario. Poi rivedi la riga risultante e i totali prima di salvare il documento.

Se l’icona o una classificazione mancano, verifica prima che il documento abbia righe estratte, che la funzione sia abilitata e che un elemento di costo sia configurato per l’organizzazione.
