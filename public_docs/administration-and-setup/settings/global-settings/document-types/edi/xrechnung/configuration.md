# Configurazione di XRechnung

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits Tutorial sulla fattura elettronica: elaborare XRechnung / ZUGFeRD (Factur-X), convalidare dati e automatizzare i flussi di lavoro
{% endembed %}

XRechnung si configura come gli altri formati di documento elettronico. Modifica questi file solo se gestisci i formati di documento elettronico della tua organizzazione; è necessario l’accesso come amministratore.

## Dove si trova

**Impostazioni → Elaborazione dei documenti → Tipi di Documento**, apri **E-Doc** sul tipo di documento (di solito Fattura) ed espandi il formato XRechnung. Il formato elenca i propri file di configurazione con stato (Default o Custom), tipo, versione e data dell’ultima modifica. Il modo di aprire, modificare e provare i file è lo stesso di EDI; vedi le [impostazioni EDI](../edi/README.md).

## I tre file

| File | Tipo | Funzione |
| :--- | :--- | :--- |
| Transformation | XSLT | Converte l’XML della XRechnung in arrivo nell’XML strutturato con cui lavora DocBits. Legge i valori con espressioni come `<xsl:value-of select="//INVOICE/INVOICE_ID/text()" />`. Vedi la [guida alla Transformation](../edi/edi-transformation-file-guide.md). |
| Extraction Paths | JSON | Espressioni XPath che associano i valori di quell’XML ai campi e alle colonne di tabella di DocBits, ad esempio `"invoice_id": "//INVOICE/INVOICE_ID/text()"`. Per aggiungere un campo, aggiungi un percorso per esso. Vedi la [guida agli Extraction Paths](../edi/edi-extraction-paths-file-guide.md). |
| Preview | XSLT | Controlla la visualizzazione leggibile del documento. Vedi la [guida alla Preview](../edi/edi-preview-file-guide.md) e l’[Anteprima standard](standard-preview.md). |

Un valore deve prima essere fornito dalla Transformation, affinché un Extraction Path possa rilevarlo: per estrarre un valore aggiuntivo, ad esempio un riferimento cliente, aggiungilo nella Transformation e poi aggiungi il suo percorso negli Extraction Paths.

## Modifica e prova

Le versioni attive non possono essere modificate direttamente. Crea una bozza con l’icona della matita, modificala, provala con **Sample document** e **Run all steps** usando una XRechnung caricata, quindi attivala con il segno di spunta. L’attivazione di una versione sostituisce quella attiva in precedenza; le versioni precedenti restano nell’elenco delle versioni.

## Tipo di documento e note di credito

Un file specifico dell’organizzazione (Custom) ha la precedenza sul Default per il formato rilevato. Controlla quale nodo dell’XML trasformato fornisce il tipo di documento (`invoice_type`). Per le note di credito (codici 381/261) mostrate come fatture, vedi [La nota di credito elettronica viene riconosciuta come fattura](../credit-note-recognized-as-invoice.md). La mappatura dei campi è descritta nella pagina [Mappatura dei campi CII](xrechnung-3-0.md).
