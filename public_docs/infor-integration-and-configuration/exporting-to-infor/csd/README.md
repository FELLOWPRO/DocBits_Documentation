# Integrazione con Infor CSD

Infor CSD significa **Infor CloudSuite Distribution**, chiamato anche **Distribution SX.e** nella documentazione. Questa guida riguarda un’integrazione delle fatture tramite ION/BOD.

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-it.png" alt="Schema dei dati anagrafici verso DocBits, delle fatture verso LN o CSD e dell’interfaccia separata del portale fornitori."><figcaption><p>Schema generale. Verificare l’interfaccia concordata e il risultato nell’ambiente di destinazione.</p></figcaption></figure>

## Ambito e prerequisiti

CSD fornisce a DocBits vendor, ordini e ricevimenti concordati. DocBits invia fatture validate attraverso la trasformazione ION approvata. La guida di [importazione fornitori BOD](../../importing-customer-master-data/importing-via-the-api/supplier-bod.md) descrive il destinatario DocBits; confermare il BOD pubblicato da CSD e il mapping.

Non esiste una selezione CSD dedicata tra i tipi di esportazione qui descritti. Non scegliere M3 o LN solo perché CSD è un altro ERP Infor. Confermare società, organizzazione/sotto-organizzazione, vendor esistenti, mapping, destinatario, uso di IDM e gestione degli errori.

## Configurare e verificare

1. Preparare [endpoint ION](../creating-an-ion-api-endpoint.md), [credenziali](../creating-an-ion-api-file.md) e [mapping BOD](../creating-a-bod-mapping-file.md).
2. Configurare il flusso DocBits, la trasformazione concordata e il destinatario CSD. `CaptureDocument` non diventa automaticamente una fattura CSD.
3. In **Impostazioni → Elaborazione documenti → Esportazione**, scegliere **Infor ION** oppure **Infor IDM + ION BOD** con IDM. Fornire credenziali e mapping corretti.
4. Controllare la destinazione prima di salvare e attivare. Testare una fattura non produttiva e verificare il record **Vendor Invoice Center Entry**, oltre a DocBits, ION e IDM se utilizzato.

## Fatture senza ordine

CSD offre **Allow Invoices Without Purchase Orders** in **Vendor Setup → eCommerce → Process Invoice Settings**. Se disattivata, la fattura senza ordine può essere rifiutata senza creare un record in Vendor Invoice Center Entry. L’impostazione di un record ship-from prevale, se presente. Confermare il processo con l’amministrazione CSD; vedere le [descrizioni Infor](https://docs.infor.com/csdis/latest/en-us/useradminlib_csd_cloud/sxepgov/tfq1503926051241.html).

Verificare anche tipo di fattura, conti e dimensioni. Seguire la [checklist](../integration-checklist.md) e controllare il risultato ERP prima di ripetere l’invio.

## Portale fornitori

L’integrazione delle fatture non fornisce da sola la creazione o modifica dei vendor dal portale. Vedere [Portale fornitori e Infor CSD](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md).

[Mapping di esportazione per Infor LN e CSD](../export-mapping-for-ln-and-csd.md)
