# Cosa vuoi fare in DocBits?

[Verificare una fattura in 5 minuti](invoice-check.md) · [20 esempi di ricerca](search-examples.md) · [Diagnosi per sintomo](diagnosis.md) · [Configurazione e collaudo](implementation.md)

[La prima fattura in 15 minuti](first-invoice.md) · [50 casi pratici per attività](50-cases.md) · [Esempi](../advanced-functions-and-tools/docbits-mcp/examples.md)

## Qual è il problema?

**Fattura mancante** · Controlla i filtri e l’ultima importazione riuscita prima di ricaricare il file. [Importazione](../administration-and-setup/settings/document-processing/import/README.md)

**Campo in rosso** · Confronta il testo OCR con l’originale e individua la regola che ha segnalato il campo. [Log di esecuzione delle regole](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

**Ordine non corrispondente** · Verifica numero, fornitore e unità. Se abbini 50 EUR su 118 EUR, restano 68 EUR. [Schermata di Abbinamento Ordini di Acquisto](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

**Approvazione in attesa** · Controlla la fase attuale nella cronologia e separatamente la delega, se disponibile. [Storia dell'approvazione](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

**Esportazione da verificare** · Confronta destinazione, ora e ID esterno prima di ripetere l’esportazione. [Checklist delle integrazioni LN e CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

## Accesso e modifiche

La mansione non conferisce permessi. Servono l’accesso alle impostazioni e l’assistente abilitato. Nel documento, l’assistente di convalida spiega i campi bloccanti. MCP usa i permessi dell’account collegato.

[Controllo Accessi](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Assistente impostazioni](../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../advanced-functions-and-tools/docbits-mcp/README.md)

## Cliente · Trovare e verificare una fattura <a href="#role-1" id="role-1"></a>

Controlla l’organizzazione e lo stato della fattura. Apri il documento e confronta l’area evidenziata con l’originale. Se non puoi accedere alle impostazioni, comunica all’amministratore l’ID del documento e l’ora.

[La prima fattura in 15 minuti](first-invoice.md) · [Ricerca Rapida Globale](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Schermo di validazione](../end-user-and-partner-section/end-user-section/validation-screen/README.md) · [Schermata di Abbinamento Ordini di Acquisto](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

[Cliente · mancano delle fatture](50-cases.md#chat-1)

## Consulente junior · Configurare un tipo di documento <a href="#role-2" id="role-2"></a>

Per una nota di credito controlla il tipo attivo, il gruppo di campi e i dati anagrafici. Prova il campo obbligatorio con e senza ordine e con il numero di fattura vuoto. Lascia la bozza inattiva fino al collaudo.

[Attivazione](../administration-and-setup/settings/global-settings/document-types/activation.md) · [Aggiungere e modificare i campi](../administration-and-setup/settings/global-settings/document-types/fields/adding-and-editing-fields.md) · [Impostazioni dei dati master](../administration-and-setup/settings/global-settings/document-types/fields/master-data-settings.md) · [Regole di convalida personalizzate](../administration-and-setup/settings/global-settings/document-types/custom-validation-rules.md) · [Importazione](../administration-and-setup/settings/document-processing/import/README.md)

[Consulente junior · configurare le note di credito](50-cases.md#chat-2)

## Consulente senior · Individuare un errore <a href="#role-3" id="role-3"></a>

Individua il primo passaggio inatteso tramite ID, ora e versione della regola. Confronta una fattura corretta dello stesso fornitore. Controlla separatamente unità, quantità e prezzo.

[Log di esecuzione delle regole](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md) · [Quale percorso di estrazione è stato usato?](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) · [Guida diagnostica all'esportazione dell'API M3](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md) · [Checklist delle integrazioni LN e CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

[Consulente senior · verificare una regola](50-cases.md#chat-3)

## Amministratore dell’organizzazione · Controllare accessi e operazioni <a href="#role-4" id="role-4"></a>

Verifica ogni giorno importazioni ed esportazioni in sospeso. Ogni settimana raggruppa gli errori per origine e regola. Ogni mese controlla i permessi dei gruppi e le deleghe. Registra organizzazione, valore iniziale ed effetto previsto di ogni modifica.

[Assistente impostazioni: cosa può fare la chat](../administration-and-setup/settings/settings-assistant/settings-assistant-chat.md) · [Controllo Accessi](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Delega delle approvazioni](../end-user-and-partner-section/end-user-section/approval-delegation.md) · [Log e cronologia](../administration-and-setup/setup/testing/testing-module/logs.md)

[Amministratore dell’organizzazione · modificare l’estrazione dei codici QR](50-cases.md#chat-5)

Chiedi di mostrare cosa cambierebbe disattivando l’estrazione dei codici QR. Il nome tecnico nell’immagine è facoltativo. Il collegamento apre la pagina delle impostazioni. **Applicare** apre l’anteprima.

<figure><img src="../.gitbook/assets/mcp-assistant-confirm-20261212-it.png" alt="Anteprima dell’estrazione dei codici QR per tutta l’organizzazione" width="375"><figcaption><p>Anteprima dell’estrazione dei codici QR per tutta l’organizzazione</p></figcaption></figure>

Verifica l’organizzazione e il passaggio da **Attivo** a **Spento**. Se annulli, come in questo esempio, il valore resta invariato. Conferma solo dopo aver verificato e approvato la modifica. Rileggi il valore e controlla il tempo per annullare la modifica, se l’opzione è disponibile.

## Partner · Preparare il collaudo con il cliente <a href="#role-5" id="role-5"></a>

Controlla ambiente, organizzazione e moduli attivi. Usa documenti fittizi. Registra risultato atteso, risultato effettivo, versione e responsabile. Verifica gruppi e riferimenti per ciascuna organizzazione.

[Automazione dei Test delle Fatture con DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Modelli](../administration-and-setup/setup/testing/testing-module/templates.md) · [Input](../administration-and-setup/setup/testing/testing-module/inputs.md) · [Log e cronologia](../administration-and-setup/setup/testing/testing-module/logs.md)

## Tre scenari di approvazione da provare

Prova la soglia esatta e l’importo minimo superiore. [Caso Advanced: instradamento delle fatture](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md)

Se è disponibile la delega, prova prima, durante e dopo l’assenza. [Delega delle approvazioni](../end-user-and-partner-section/end-user-section/approval-delegation.md)

Per due livelli verifica i destinatari per centro di costo e il loro ordine. Se manca un’assegnazione, segnala il problema al responsabile e blocca l’esportazione. [Configurare e testare le approvazioni delle fatture](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)

[Approvazione in due passi con tabelle decisionali](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/it/d6b72f78d768a04b/index.html?v=short-workflow-two-step)

Nessun risultato? Indica nel ticket termine cercato, pagina, lingua e risultato atteso. Rimuovi dati dei clienti e credenziali dalle schermate. [Crea un ticket](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md)
