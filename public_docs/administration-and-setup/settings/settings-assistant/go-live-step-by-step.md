---
description: >-
  Mettere in produzione un tipo di documento: controllare la configurazione,
  seguire un documento di prova in DocBits e confermarne l’arrivo nell’ERP.
---

# Go-live passo dopo passo

Prima di mettere in produzione un tipo di documento conta una domanda: un documento arriva davvero nell’ERP? L’Assistente Impostazioni controlla la configurazione, segue un documento di prova in DocBits e Le permette di confermarne l’arrivo.

## Prima di iniziare

* È amministratore della Sua organizzazione.
* Il tipo di documento è attivo.
* Ha un documento di prova che in seguito può eliminare nell’ERP.

{% hint style="warning" %}
Il documento di prova viene esportato realmente nelle destinazioni attive del tipo di documento.
{% endhint %}

## Aprire il go-live

Apra l’Assistente Impostazioni e digiti `/golive`, oppure chieda ad esempio «Che cosa manca prima di andare in produzione?» e faccia clic su **Go-live passo dopo passo**.

L’assistente mostra sei passaggi. Può interrompere in qualsiasi momento. Tutti gli amministratori dell’organizzazione vedono lo stesso stato.

## Esempio: mettere in produzione le fatture

### 1. Controllare la configurazione

Scelga il tipo di documento **Fattura**. L’assistente controlla da solo i primi quattro passaggi:

| Passaggio | Che cosa viene controllato |
|---|---|
| **Tipo di documento con campi** | Il tipo di documento è attivo e ha dei campi. |
| **Canale di importazione** | Una casella di posta o una connessione FTP funziona. Questo passaggio è facoltativo, perché può anche caricare i documenti. |
| **Connessione ERP** | L’ultimo test della connessione Infor. Il passaggio non è necessario se nessuna esportazione la usa. |
| **Esportazione** | Almeno un’esportazione è attiva e ha i file necessari. |

Se manca qualcosa, faccia clic su **Apri impostazioni** in quel passaggio.

### 2. Seguire un documento di prova

Carichi un documento di prova o scelga uno degli ultimi documenti. L’assistente mostra dove si trova: in lettura, in attesa di una persona, in viaggio verso la destinazione o esportato. Faccia clic su **Controlla di nuovo** per vedere lo stato attuale.

Se il documento è in attesa di una persona, faccia clic su **Apri documento**, controlli i valori e lo rilasci.

<figure><img src="../../../.gitbook/assets/flow-golive-document-20261224-it.png" alt="Go-live con i sei passaggi per il tipo di documento Fattura, il documento di prova è in attesa di una persona"><figcaption><p>La configurazione è controllata, il documento di prova è in attesa di una persona.</p></figcaption></figure>

Se il documento si ferma, l’assistente ne indica il motivo, ad esempio un campo obbligatorio vuoto o un’esportazione non riuscita. Per le esportazioni non riuscite, vedere [Recuperare le esportazioni non riuscite](rescue-failed-exports.md).

### 3. Confermare l’arrivo nell’ERP

DocBits sa che cosa ha inviato, ma non che cosa ha registrato l’ERP. Cerchi il documento nell’ERP, inserisca il suo numero se lo desidera e faccia clic su **Sì, è nell’ERP**.

<figure><img src="../../../.gitbook/assets/flow-golive-finished-20261224-it.png" alt="Tutti i passaggi sono completati, la prima fattura è arrivata nell’ERP con il numero 4500012345"><figcaption><p>La prima fattura è arrivata. Le fatture possono andare in produzione.</p></figcaption></figure>

Se il documento non è nell’ERP, corregga la causa lì o nelle impostazioni di esportazione. Poi carichi o scelga un altro documento di prova nel passaggio 5.

Se ha confermato il documento sbagliato, faccia clic su **Ritira la conferma**.

## Se il documento non va avanti

| Che cosa vede | Che cosa fare |
|---|---|
| Non succede nulla da più di 15 minuti | Apra il documento o lo riavvii dalla dashboard. |
| DocBits ha assegnato un altro tipo di documento | Scelga un documento del tipo corretto. |
| Per questo documento non è stata trovata alcuna destinazione di esportazione attiva | Controlli se l’esportazione del tipo di documento è attiva. |

## Pagine correlate

* [Recuperare le esportazioni non riuscite](rescue-failed-exports.md)
* [Assistente Impostazioni: cosa può fare la chat](settings-assistant-chat.md)
