# Checklist delle integrazioni LN e CSD

Usarla con le guide [LN](ln/README.md) e [CSD](csd/README.md) per concordare il mapping e verificare il risultato ERP.

## Registrare l’ambito

Documentare ambiente, organizzazione/sotto-organizzazione, società destinataria, interfaccia, versioni dei mapping e responsabili. Negli esempi condivisi usare `<DOCBITS_ORG_ID>`, `<TARGET_COMPANY>`, `<SUPPLIER_ID>`, `<INVOICE_NUMBER>` e `<CORRELATION_ID>`. Non sono un payload importabile. Conservare dati reali e credenziali in registri protetti, senza copiarli nella documentazione generale.

## Verificare il mapping

| Area | Controllo |
| --- | --- |
| Fornitore e società | Identificativo esistente e stessa entità in entrambi i sistemi; società finanziaria/logistica LN corrette. |
| Instradamento | Organizzazione/sotto-organizzazione ed esportazione corrette. Se intervengono gruppi vendor CSD, definire corrispondenze e gestione dei valori senza associazione. |
| Identità e date | Numero, tipo, duplicati e note di credito concordati. Confrontare fonte, data interpretata e formato in uscita; `03/04` è ambiguo senza una convenzione. |
| Importi | Valuta, netto, imposte, totale, arrotondamento e cambio se necessario. |
| Imposte | Codice, paese, base e importo nelle intestazioni/righe effettivamente inviate, non solo visibili in DocBits. |
| Ordini e costi | Riferimenti completi di ordine/riga/ricevimento, inclusi i suffissi concordati. Per i costi: conti, dimensioni e processo senza ordine. |
| IDM e risultato | Documento, metadati e collegamento corretti; record/stato ERP che prova l’accettazione e correlazione delle risposte. |

## Prove di accettazione

Testare fuori produzione: fattura con ordine valido; fattura senza ordine se richiesta; più righe fiscali se pertinenti; fornitore non valido; rifiuto del destinatario; nuovo invio corretto senza duplicati; documento IDM se incluso. Verificare i record ERP e conservare i risultati.

Creazione e modifica dal portale richiedono test separati per creazione, cambiamenti, duplicati e rifiuti. L’accettazione delle fatture non verifica questa funzione.

## Diagnosi e tracciabilità

Controllare ambiente, endpoint, credenziali e permessi. Se manca un’imposta, seguire payload e trasformazioni fino alla validazione ERP. Per le date confrontare fonte, interpretazione ed esportazione. Per gli ordini controllare riferimenti e importazione; per i costi il processo senza ordine [CSD](csd/README.md#fatture-senza-ordine).

Seguire la stessa fattura in DocBits, ION e IDM se usati, fino al record ERP o al rifiuto. Annotare timestamp con fuso, versione del mapping, correlazione e stato di ogni sistema. HTTP corretto di ION o un documento IDM non provano l’accettazione ERP. Cercare un record esistente prima di riprovare e confermare il ritorno configurato, senza presumere un callback automatico.

**Quale connessione manca?** · [Infor ed esportazione](../../practice/50-cases.md#set-7)
