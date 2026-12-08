# Esportazione verso Infor

DocBits scambia dati con Infor M3, LN e CSD. Scegliere ERP e direzione del flusso prima di configurare la connessione.

| ERP | Fatture | Fornitori |
| --- | --- | --- |
| M3 | API M3 o flusso ION/BOD approvato. | Il [modello del portale M3](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-m3.md) usa programmi MI di M3. |
| [Infor LN](ln/README.md) | API fatture LN o flusso ION/BOD approvato. | Importare fornitori esistenti; concordare separatamente la scrittura dal portale. |
| [Infor CSD](csd/README.md) | Flusso ION/BOD con trasformazione e destinatario concordati. | Importare vendor esistenti; concordare separatamente la scrittura dal portale. |

**ERP → DocBits** importa fornitori, ordini e ricevimenti necessari all’abbinamento. **DocBits → ERP** invia fatture per fornitori esistenti. **Portale → ERP** crea o modifica dati anagrafici tramite un’interfaccia dedicata.

IDM archivia documenti; ION trasporta messaggi. Nessuno dei due dimostra da solo l’accettazione della fattura nell’ERP. Usare la [checklist LN e CSD](integration-checklist.md).
