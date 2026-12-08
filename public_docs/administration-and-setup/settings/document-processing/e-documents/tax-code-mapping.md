# Associare categorie IVA delle fatture elettroniche ai codici ERP

Le fatture elettroniche possono contenere una categoria IVA come **S** anziché il codice fiscale dell'ERP. La **Mappatura del codice tributario** (eDoc Tax Code Mapping) definisce la conversione prevista. È distinta dalla modifica degli importi fiscali e dalle regole di validazione delle fatture elettroniche.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-form-it.png" alt="Modulo di mappatura fiscale prima di salvare una voce. Alcune descrizioni delle categorie restano in inglese nell'interfaccia attuale; i codici tecnici non cambiano."><figcaption><p>Modulo di mappatura fiscale prima di salvare una voce. Alcune descrizioni delle categorie restano in inglese nell'interfaccia attuale; i codici tecnici non cambiano.</p></figcaption></figure>

## Prima di iniziare

Servono i permessi di amministratore; la pagina non è disponibile per gli altri utenti. Le modifiche valgono solo per l'organizzazione corrente. Tieni pronti il paese fiscale, la categoria IVA e l'aliquota delle fatture interessate, nonché il codice fiscale ERP concordato con l'amministratore dell'ERP.

## Aggiungere una mappatura

1. Apri **Settings → Document Processing → E-Documents → Mappatura del codice tributario**. La tabella elenca le voci esistenti con le colonne **Tax Country**, **E-Invoice VAT Category**, **Tax Rate (%)**, **ERP Tax Code**, **Sub-Organizations** e **Active**. Una tabella vuota mostra solo la riga di intestazione.
2. Scegli **Aggiungi mappatura**.
3. Inserisci il **Tax country** come codice ISO di due lettere, per esempio `DE`. Il campo è obbligatorio.
4. Seleziona la **E-invoice VAT category** (predefinita **S — Standard rate**). L'elenco è fisso e contiene le dieci categorie qui sotto. Hanno significati diversi; non scambiarle per aggirare un errore.
5. Facoltativamente inserisci l'**aliquota (Tax rate %)**. Lascialo vuoto per accettare qualsiasi aliquota di questa categoria.
6. Inserisci il **codice fiscale ERP (ERP tax code)**. Lascialo vuoto per consentire espressamente l'esportazione della categoria originale non convertita; usalo solo se la destinazione accetta la categoria. Tali voci compaiono con un badge arancione **allowed unmapped**.
7. Facoltativamente scegli una **Sub-Organization** (selezione singola). Lascialo vuoto per applicare la mappatura all'intera organizzazione. Per più sotto-organizzazioni, crea una voce per ciascuna.
8. Scegli **Add**. Le nuove voci sono sempre attive; la colonna **Active** serve solo alla visualizzazione (segno di spunta verde).
9. Prova una fattura elettronica rappresentativa verso una destinazione di esportazione controllata e prova anche una mappatura mancante per verificare il percorso di errore.

| Codice | Significato |
|---|---|
| S | Aliquota standard |
| AA | Aliquota ridotta |
| Z | Aliquota zero |
| E | Esente da imposta |
| AE | Inversione contabile IVA |
| K | Esente intracomunitario |
| G | Esportazione fuori dall'UE |
| O | Fuori campo di applicazione dell'imposta |
| L | Isole Canarie (IGIC) |
| M | Ceuta/Melilla (IPSI) |

Le etichette delle categorie sono mostrate in inglese in ogni lingua dell'interfaccia.

Ad esempio, una fattura tedesca con categoria `S` e aliquota `19` richiede il codice ERP configurato per quel caso. Ricava il codice effettivo dalla configurazione del tuo ERP; un codice dimostrativo non è un valore predefinito di produzione.

## Regole di inserimento

* Il paese fiscale deve essere esattamente di due lettere.
* Il codice fiscale ERP può avere al massimo 50 caratteri e non deve contenere un trattino basso (`_`).
* Può esistere una sola voce attiva per la stessa combinazione di paese, categoria, aliquota e sotto-organizzazione. In caso contrario DocBits rifiuta la voce con il messaggio «An active mapping with this key already exists».

## Quale voce viene usata

Quando più voci corrispondono a una riga di fattura, vince la più specifica: una voce per la sotto-organizzazione prevale su una voce valida per l'intera organizzazione, e una voce con un'aliquota esatta prevale su una voce solo per la categoria. Se due voci sono ugualmente specifiche, la corrispondenza è ambigua e l'esportazione si ferma con un errore, quindi evita voci sovrapposte.

## Cosa succede all'esportazione

Prima di un'esportazione, DocBits sostituisce le categorie IVA originali (come `S` o `Z`) nei campi del codice fiscale e nelle colonne fiscali delle tabelle con il codice fiscale ERP associato. Se una categoria non ha alcuna voce, l'esportazione si ferma con un errore invece di inviare all'ERP un codice fiscale non valido. Una voce con codice ERP vuoto lascia passare la categoria originale. Le modifiche valgono solo per le esportazioni successive; le esportazioni precedenti non vengono modificate.

## Modificare o eliminare una mappatura

Le voci non possono essere modificate. Per cambiarne una, eliminala con l'icona rossa del cestino nell'ultima colonna (conferma la finestra di dialogo) e aggiungila di nuovo. L'eliminazione è definitiva e riguarda solo le esportazioni future.

## Risolvere un errore

In caso di errore di mappatura mancante, confronta paese, categoria, aliquota e sotto-organizzazione della fattura con le tue voci. Controlla la risposta dell'integrazione prima di ripetere un'esportazione con un risultato di destinazione incerto.

Vedi [Validazione delle fatture elettroniche](validation-rules/README.md) ed [Esportazione](../export.md).
