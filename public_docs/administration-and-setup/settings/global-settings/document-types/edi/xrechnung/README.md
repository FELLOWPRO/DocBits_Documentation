# Panoramica di XRechnung

[Controllare le fatture elettroniche con le regole KoSIT](../../../../document-processing/e-documents/validation-rules/README.md)

## Introduzione

XRechnung è uno standard tedesco per la fatturazione elettronica destinato alla pubblica amministrazione. Si basa sullo standard europeo EN 16931 ed esiste in due sintassi tecniche: **UBL** (Universal Business Language) e **CII** (Cross Industry Invoice). DocBits legge le fatture XRechnung, ne estrae i dati strutturati nei campi DocBits e può esportare il risultato verso i sistemi Infor. Le versioni esatte e i limiti per paese sono elencati nelle guide per paese indicate di seguito.

## Versioni di XRechnung in questa documentazione

| Versione | Sintassi | Mappatura dei campi | Esportazione di esempio |
| :--- | :--- | :--- | :--- |
| 1.2 | CII | [Mappatura dei campi CII](xrechnung-3-0.md) | [Esempio UBL](../e-invoice-examples/xrechnung-1.2.md) |
| 2.0 | UBL | non documentata separatamente | [Esempio](../e-invoice-examples/xrechnung-2.0.md) |
| 2.1 | CII | [Mappatura dei campi CII](xrechnung-3-0.md) | [Esempi](../e-invoice-examples/README.md) |
| 2.2, 2.3 | UBL | non documentata separatamente | [Esempi](../e-invoice-examples/README.md) |
| 3.0, 3.0.1, 3.0.2 | CII | [Mappatura dei campi CII](xrechnung-3-0.md) | [Esempi](../e-invoice-examples/README.md) |

La pagina della mappatura dei campi riguarda la sintassi CII per le versioni 1.2, 2.1, 3.0, 3.0.1 e 3.0.2. I file di esempio nella pagina [Esempi di fatture elettroniche](../e-invoice-examples/README.md) sono in formato UBL (più un esempio Cross Industry Invoice).

## Flusso di dati

1. **Estrazione**: DocBits analizza l’XML in base alla versione e alla sintassi di XRechnung (CII o UBL).
2. **Mappatura dei campi**: i valori estratti vengono mappati sui campi DocBits standard.
3. **Allineamento con l’ERP**: i campi DocBits vengono mappati sui campi del messaggio Infor per le fatture fornitore (il BOD `SyncSupplierInvoice`, un documento XML di business definito da Infor).
4. **Export**: i dati mappati vengono esportati nel sistema Infor.

## Standard alla base della mappatura

* **UN/CEFACT CII**: la base della struttura XML di XRechnung CII.
* **OAGIS**: lo standard su cui si basano i BOD Infor.
* **EN 16931**: lo standard europeo per la fatturazione elettronica.

## Pagine correlate

* [Configurare XRechnung](configuration.md): i file che un amministratore gestisce.
* [Anteprima standard](standard-preview.md): la visualizzazione leggibile di una XRechnung.
* [Esempi di fatture elettroniche](../e-invoice-examples/README.md).
* [Formati eDocs, versioni e guide per paese](../supported-electronic-documents/README.md).
