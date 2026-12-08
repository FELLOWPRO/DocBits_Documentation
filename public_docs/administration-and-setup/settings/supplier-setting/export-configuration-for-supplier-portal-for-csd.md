# Portale fornitori e Infor CSD

L’[integrazione fatture Infor CSD](../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md) usa fornitori esistenti. Importare i loro dati in DocBits o inviare una fattura non crea né modifica l’anagrafica ERP dal portale.

## Ambito del modello standard

Il [modello M3](export-configuration-for-supplier-portal-for-m3.md) utilizza programmi MI come `CRS620MI` e operazioni M3. Non è un mapping pronto per creare o aggiornare fornitori in CSD. Un URL diverso o un mapping delle fatture non sostituisce l’interfaccia fornitori.

## Definire la scrittura nell’ERP

Documentare e approvare:

1. Società destinataria, trasporto e operazioni supportate di creazione/aggiornamento.
2. Stato di approvazione del portale che avvia la scrittura e gestione delle modifiche successive.
3. Mapping di identificativi, nome, indirizzi, contatti, imposte e pagamenti richiesti.
4. Sistema che assegna l’identificativo, regole sui duplicati e distinzione tra creazione e modifica.
5. Risposta ERP, memorizzazione dell’identificativo e riconciliazione con l’importazione abituale.
6. Errori, responsabile della risoluzione ed effetto di un fallimento sull’approvazione.

Testare creazione, modifica successiva e rifiuto fuori produzione. Confrontare record ERP e fornitore DocBits. Finché l’interfaccia non è concordata e verificata, gestire il fornitore nell’ERP e importarlo in DocBits.
