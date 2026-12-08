# Integrazione con Infor LN

DocBits può importare fornitori e ordini da LN ed esportare fatture verso LN. La scrittura dei fornitori dal portale è un’integrazione distinta.

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-it.png" alt="Schema dei dati anagrafici verso DocBits, delle fatture verso LN o CSD e dell’interfaccia separata del portale fornitori."><figcaption><p>Schema generale. Verificare l’interfaccia concordata e il risultato nell’ambiente di destinazione.</p></figcaption></figure>

## Flussi e prerequisiti

Importare i dati esistenti con la [guida di importazione LN](../../importing-customer-master-data/ln/suppliers-and-purchase-orders/README.md), includendo i ricevimenti se richiesti. Confermare ambiente, società finanziaria/logistica, organizzazione/sotto-organizzazione DocBits e identificativi dei fornitori. Verificare valuta, imposte, conti, dimensioni e riferimenti a ordine, riga e ricevimento.

## Configurazione delle fatture

1. Aprire **Impostazioni → Elaborazione documenti → Esportazione** per il tipo di documento e la sotto-organizzazione previsti.
2. Per l’API LN scegliere **Infor IDM + LN**, con credenziali ION, mapping IDM e mapping LN. L’operazione è `ExternalInvoiceRegistration`; vedere l’[esempio di mapping](example-export-ln/README.md).
3. Per BOD scegliere **Infor ION** o **Infor IDM + ION BOD**, con mapping BOD e flusso LN approvati. Vedere [Configurazione LN](ln-configuration.md).
4. Verificare e salvare. Testare una fattura non produttiva e controllare DocBits, ION/IDM se utilizzati e LN.

Un mapping API LN non è un mapping BOD. La [checklist](../integration-checklist.md) comprende campi, collaudo e diagnosi. Per HTTP 500 vedere la [guida agli errori LN](../../../overview-and-basics/faq/infor-ln-ln-integration/export-error-error-exporting-document-to-ln.-status-code-500/README.md).

## Portale fornitori

L’esportazione di una fattura non crea il fornitore. Il modello M3 richiama programmi come `CRS620MI`; cambiarne l’URL non lo trasforma in un’interfaccia LN. Vedere [Portale fornitori e Infor LN](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md).

[Mapping di esportazione per Infor LN e CSD](../export-mapping-for-ln-and-csd.md)
