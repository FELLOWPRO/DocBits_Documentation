---
description: Connetti DocBits a Claude per chiedere informazioni sui dati ERP sincronizzati, confrontare gli ordini con consegne e fatture e creare grafici e report.
---

# I tuoi dati ERP in Claude

Chiedi a Claude di confrontare ciò che hai ordinato, ciò che è arrivato e ciò che è stato fatturato. Usa i record ERP sincronizzati in DocBits, così puoi approfondire una differenza di quantità, chiedere i documenti di origine e trasformare il risultato in un grafico.

## Connetti DocBits a Claude

1. Aggiungi DocBits MCP come connettore personalizzato in Claude. [Quick Connect](../quick-connect.md) elenca l'endpoint per la tua regione e il tuo ambiente. Su un account Claude aziendale, potrebbe essere necessario che il tuo amministratore aggiunga prima il connettore.
2. Connettiti con le tue credenziali DocBits e approva l'accesso.
3. Avvia una nuova chat con il connettore DocBits abilitato. Chiedi a Claude quali dati può leggere, poi prova una domanda su un ordine che conosci.

Claude usa i permessi del tuo account DocBits. I record ERP su cui puoi fare domande sono quelli disponibili in DocBits.

## ERP Insights · Londra

Parti da un ordine di acquisto e chiedi a Claude di verificarlo rispetto ai documenti di consegna e alle fatture. Puoi approfondire qualsiasi differenza nella stessa conversazione e chiedere quali documenti ha usato.

*Lingua del video · inglese*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.mp4" %}

[Guarda con i sottotitoli in inglese](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.html)

> Confronta l'ordine di acquisto [numero] con i relativi documenti di consegna e le fatture. Mostra le quantità di ogni riga in un grafico e spiega le differenze. Mantieni separate le diverse unità di misura ed elenca i documenti che hai confrontato.

## Cerca problemi ricorrenti dei fornitori

Puoi anche chiedere informazioni su un pattern ricorrente tra gli ordini:

> Quali fornitori hanno consegnato ripetutamente meno di quanto abbiamo ordinato? Confronta gli ordini con i record di consegna e le fatture. Mostra le differenze per fornitore ed elenca i record che dovrei controllare.

Se i tuoi record includono le date di consegna concordate e le date di ricezione effettive, prova:

> Quali fornitori hanno consegnato dopo la data concordata? Mostra le consegne in ritardo in un grafico. Elenca i record in cui mancano le date, così so cosa non hai potuto verificare.

## Infor insights e briefing mattutini: video esplicativo

*Lingua del video · inglese*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.mp4" %}

[Apri il player video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.html)

## Prova questa domanda

> Quali problemi di Export con Infor dovrei esaminare per primo? Raggruppa per motivo le risposte archiviate in DocBits e mostrale in un grafico. Dimmi cosa fare dopo e indica quando sono stati registrati i dati.

Controlla quando i dati sono stati registrati o sincronizzati l'ultima volta prima di agire sul risultato.

## Trasforma il briefing in una routine

Una volta ottenuto un report che ti piace, puoi usare le stesse domande per un briefing quotidiano:

> Prepara un briefing nei giorni feriali alle 08:00 in [timezone]. Includi le differenze di quantità, le consegne in ritardo che puoi verificare e le fatture che dovrei esaminare per prime. Aggiungi grafici ed elenca i documenti alla base di ogni problema.

Usa le [attività pianificate di Claude](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) in un account Cowork o Claude supportato per impostarlo. Esamina la pianificazione proposta, il fuso orario e l'accesso a DocBits prima di salvarla. Le 08:00 sono l'orario di avvio previsto; il report finito potrebbe arrivare più tardi.

## Continua nella documentazione

- [Prompt per analisi e report](../examples.md#analytics-and-reporting)
- [Connetti DocBits MCP](../setup-and-configuration.md)
- [Vedi tutti gli esempi video](README.md)
