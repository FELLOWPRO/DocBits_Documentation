# Elaborazione documenti

Le impostazioni di **Elaborazione Documenti** controllano come DocBits legge, classifica, arricchisce, convalida ed esporta i documenti e per quanto tempo li conserva. Le trovi in **Impostazioni**, nel gruppo **Elaborazione Documenti**.

La maggior parte delle aree modifica il comportamento per **ogni nuovo documento** dell'organizzazione. Verifica una modifica prima con un documento di prova e cambia una sola area alla volta, per capire quale modifica ha prodotto quale effetto.

| Area | A cosa serve | Quando modificarla |
| --- | --- | --- |
| [Tipi di documento](../global-settings/document-types/README.md) | Campi, tabelle e opzioni per tipo di documento. | Quando un tipo di documento richiede altri campi o un altro comportamento. |
| [Importazione](import/README.md) | Importazione automatica tramite FTP/SFTP ed email. | Quando i documenti devono arrivare automaticamente. |
| [Impostazioni OCR](ocr-settings.md) | Come viene letto il testo dei documenti. | Quando il testo manca o viene letto in modo errato. |
| [Classificazione ed estrazione](classification-and-extraction/README.md) | Come viene riconosciuto il tipo di documento e come vengono estratti i valori. | Quando i documenti vengono assegnati al tipo sbagliato o mancano valori. |
| [Ricerca dei dati anagrafici](master-data-lookup.md) | Confronta i valori estratti con i tuoi dati anagrafici. | Quando i valori devono essere completati o controllati rispetto a dati di riferimento. |
| [Elenchi di valori](list-of-values.md) | Elenchi di valori consentiti per i campi. | Quando un campo deve accettare solo valori definiti. |
| [Gestione delle regole](rule-manager/README.md) | Regole per risolvere le differenze tra i dati della fattura e dell'ordine di acquisto. | Quando l'abbinamento degli ordini o l'esportazione richiedono regole di risoluzione proprie. |
| [Alberi decisionali](decision-trees/README.md) | Instradamento e decisioni basati su regole. | Quando i documenti devono essere instradati o valorizzati in base a condizioni. |
| [E-Documents](e-documents/README.md) | Convalida delle fatture elettroniche (ad esempio XRechnung, ZUGFeRD). | Quando le fatture elettroniche in arrivo devono essere controllate rispetto agli standard. |
| [Calcolo della data di scadenza](due-date-calculation.md) | Come le date di scadenza e di sconto derivano dalle condizioni di pagamento. | Quando le date di scadenza differiscono dalle tue condizioni di pagamento. |
| [Esportazione](export/README.md) | Dove e come vengono esportati i documenti elaborati. | Quando i documenti devono lasciare DocBits in un altro modo. |
| [Modulo](module/README.md) | Interruttori per i moduli opzionali, ad esempio ordini e finanza. | Quando un modulo deve essere attivato o disattivato. |
| [Scadenza dei documenti](documents-expiry.md) | Per quanto tempo i documenti vengono conservati prima di essere eliminati. | Quando cambiano le regole di conservazione. |

## Da dove iniziare quando qualcosa non va

| Cosa vuoi verificare | Guida |
| --- | --- |
| Il testo manca o viene letto in modo errato | [Impostazioni OCR](ocr-settings.md) |
| Un valore deve essere confrontato con dati di riferimento | [Ricerca dei dati anagrafici](master-data-lookup.md) o [Elenchi di valori](list-of-values.md) |
| Una data di scadenza è inattesa | [Calcolo della data di scadenza](due-date-calculation.md) |
| Un documento deve lasciare DocBits | [Esportazione](export/README.md) |
| Una regola deve instradare o modificare un documento | [Alberi decisionali](decision-trees/README.md) |
