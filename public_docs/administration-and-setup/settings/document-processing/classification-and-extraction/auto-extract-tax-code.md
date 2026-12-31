# Estrarre automaticamente il codice d’imposta

Quando questa impostazione è attiva, DocBits compila automaticamente il campo del codice d’imposta nella schermata di convalida, così chi controlla non deve sceglierlo per ogni fattura. Il codice deriva dal tipo di documento (fattura di costo o fattura d’ordine), dal fatto che la fattura riporti o meno un importo dell’imposta, dall’aliquota e dal paese del fornitore rispetto al paese della tua azienda.

## Prerequisiti

* Per il tipo di documento è configurato un **campo per il codice d’imposta**. Senza di esso non c’è nulla da compilare.
* I codici d’imposta nel tuo ERP corrispondono ai codici della tabella sottostante. La tabella mostra i codici usati dalla logica automatica; verificali con la tua configurazione prima di fare affidamento sul risultato.

## Dove attivarla

1. Vai su **Impostazioni → Elaborazione documenti → Classificazione ed estrazione**.
2. Espandi **Estrazione** nella scheda **Generale** e attiva **Estrazione automatica del codice fiscale**.

<figure><img src="../../../../.gitbook/assets/s150-auto_extract_tax_code_1-it.png" alt="Sezione Estrazione con l’opzione per l’estrazione automatica del codice d’imposta disattivata"><figcaption><p>L’opzione «Estrazione automatica del codice fiscale» compila il codice d’imposta della fattura. In questo contesto, la dicitura si riferisce al codice usato dall’ERP per l’imposta.</p></figcaption></figure>

## Come viene determinato il codice d’imposta

* **Fattura di costo** (Cost invoice) indica una fattura senza numero PO. **Fattura d’ordine** (Order invoice) indica una fattura con numero PO.
* Il paese del fornitore deriva dai primi due caratteri della partita IVA o dal paese dell’indirizzo del fornitore.
* «Paese dell’azienda» è il paese della tua azienda; «paese UE» e «paese non UE» vengono verificati rispetto alla tabella dei paesi dell’ERP.
* Il valore di testo («LD», «ED», «ID», «IG») viene combinato con l’aliquota, arrotondata all’importo assoluto più alto della fattura.

| Tipo di fattura | Importo dell’imposta in fattura | Paese del fornitore | Codice d’imposta | Valore di testo |
| --- | --- | --- | --- | --- |
| Cost invoice | Sì | Paese dell’azienda | NAGDH | LD + % |
| Cost invoice | No | Paese dell’azienda | NAGD0 | LD + % |
| Cost invoice | No | Altro paese UE | EUDH | ED 0 % |
| Cost invoice | No | Paese non UE | IMGD | ID 0 % |
| Order invoice | Sì | Paese dell’azienda | NAHGH | IG + % |
| Order invoice | No | Paese dell’azienda | NAHG0 | IG + % |
| Order invoice | Sì | Altro paese UE | EUGH | ED 0 % |
| Order invoice | Sì | Paese non UE | IMHG | IG 0 % |

{% hint style="info" %}
I codici sopra sono quelli usati dalla logica automatica. Se possano essere modificati per singola organizzazione non è descritto qui; contatta il supporto se il tuo ERP usa codici d’imposta diversi.
{% endhint %}

Chi controlla può comunque modificare il codice d’imposta nella schermata di convalida prima di approvare un documento.

**Guide correlate** · [Classificazione ed estrazione](README.md)
