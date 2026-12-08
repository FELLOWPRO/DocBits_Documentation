---
hidden: true
---

# Configurare gli attributi EDI

Un modello EDI in DocBits è composto da un massimo di quattro file per un formato E-Doc di un tipo di documento. Li gestisci tutti in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → E-Doc**: apri il gruppo del formato (ad esempio **EDI**) e ogni file viene mostrato come una scheda con i chip **Default** o **Custom**, il suo tipo (JSON o XSLT), la versione e la data.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-it.png" alt="Il formato EDI espanso nell’amministrazione E-Doc con le schede Trasformazione, Percorsi di estrazione e Anteprima unite da frecce e il Descrittore di struttura sotto, ciascuno con Predefinito e il tipo"><figcaption><p>I tre passaggi del formato EDI e il Descrittore di struttura.</p></figcaption></figure>

Fai clic su una scheda per aprire il relativo editor. La pagina di dettaglio mostra un menu a tendina **Version** nell'intestazione (la versione in uso è contrassegnata come **Active**), il selettore **Sample document**, **Run all steps**, l'editor e **Save**. Nella vista del codice puoi riformattare il rientro del codice con **Format**. La modifica di un file Default crea prima una copia propria della tua organizzazione come bozza; attiva una versione dal menu a tendina delle versioni per renderla operativa.

| File | Tipo | Scopo | Dettagli |
| :--- | :--- | :--- | :--- |
| Structure Descriptor | JSON | Raggruppa i segmenti EDI ripetuti; DocBits crea quindi un XML intermedio. | [Guida](edi-structure-descriptor-file-guide/README.md) |
| Transformation | XSLT | Mappa l'XML intermedio sull'XML strutturato utilizzato da DocBits. Non è un'operazione diretta da JSON a XML. | [Guida](edi-transformation-file-guide.md) |
| Extraction Paths | JSON | Espressioni XPath che mappano l'XML risultante sui campi e sulle colonne di tabella di DocBits. | [Guida](edi-extraction-paths-file-guide.md) |
| Preview | XSLT | Visualizzazione leggibile del documento; configurata separatamente. | [Guida](edi-preview-file-guide.md) |

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-transformation-code-20261207-it.png" alt="Passaggio Trasformazione del formato EDI nella scheda Codice con il menu delle versioni che mostra v4 Attivo, il pulsante Modifica, il campo Documento di esempio e il foglio di stile XSLT"><figcaption><p>L’editor Transformation (XSLT) con il menu delle versioni nell’intestazione.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-extraction-code-20261207-it.png" alt="Passaggio Percorsi di estrazione del formato EDI nella scheda Codice con la mappatura JSON di campi e tabelle"><figcaption><p>L’editor Extraction Paths (JSON) con i percorsi di campi e tabelle.</p></figcaption></figure>

## Testare prima di attivare

Apri il modello che vuoi verificare, scegli un **Sample document** e fai clic su **Run all steps**. Il risultato mostra l'output della versione selezionata, così puoi verificarlo con un messaggio rappresentativo. Testa campi, righe e importi con esempi reali e convalida una bozza prima dell'attivazione. Per il quadro completo vedi la [panoramica delle impostazioni EDI](README.md).
