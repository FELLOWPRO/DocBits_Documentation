# Validazione dell'importo totale

La **Validazione dell'importo totale** (**Total Amount Validation**) stabilisce quanto rigorosamente DocBits confronta l'importo totale **calcolato** di un documento con l'importo totale **estratto**. Se i due valori differiscono più di quanto consentito, il campo viene contrassegnato in rosso nella schermata di validazione. Usa questa impostazione per accettare piccole differenze di arrotondamento oppure per pretendere una corrispondenza esatta.

L'impostazione vale per un tipo di documento alla volta. La scheda viene mostrata solo per questi tipi di documento: **Fattura**, **Conferma d'ordine**, **Nota di credito** e **Ordini cliente**.

## Aprire l'impostazione

1. Apri **Impostazioni → Elaborazione documenti → Tipi di documento**.
2. Sulla scheda del tipo di documento, seleziona l'icona a ingranaggio (**Altre impostazioni**).
3. Espandi **Validazione dell'importo totale**. Il sottotitolo recita *Verifica dell'importo totale calcolato rispetto a quello estratto*.

## L'interruttore della tolleranza

La scheda ha un solo interruttore, **Consenti una tolleranza per l'importo totale**. Ha tre stati:

| Stato | Effetto |
| --- | --- |
| Mai salvato per questo tipo di documento | La scheda mostra una nota che si applica la tolleranza di arrotondamento predefinita dell'organizzazione. È lo stato di un tipo di documento prima che qualcuno abbia usato l'interruttore. |
| **Disattivato** (salvato) | Ogni differenza tra il totale calcolato e quello estratto contrassegna il campo in rosso, anche una differenza di 0,01. |
| **Attivato** | Vengono accettate differenze fino al massimo che imposti. |

Per pretendere una corrispondenza esatta su un tipo di documento che non è mai stato salvato, attiva la tolleranza e poi disattivala di nuovo.

Quando l'interruttore è attivo, compaiono due campi:

| Campo | Significato |
| --- | --- |
| **Differenza max.** | La differenza massima accettata. Inserisci un numero pari o superiore a 0. Il valore predefinito è **0,1**. |
| Unità | **Valore** per un importo assoluto, oppure **%** per una percentuale del totale calcolato. Una percentuale deve essere compresa tra 0 e 100. |

Ogni modifica viene salvata quando la effettui, con il messaggio *Saved Successfully!*.

{% hint style="info" %}
Una tolleranza rende il controllo più permissivo. Mantienila il più bassa possibile compatibilmente con il tuo processo, perché una tolleranza più alta lascia passare inosservati veri errori di estrazione nel totale.
{% endhint %}

## Pagine correlate

* [Altre impostazioni](README.md)
* [Regole di validazione personalizzate](../custom-validation-rules.md)
