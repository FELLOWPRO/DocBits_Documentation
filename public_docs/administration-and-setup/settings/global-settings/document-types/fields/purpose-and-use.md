# Scopo e Utilizzo

Le **Impostazioni del campo** controllano, per ogni tipo di documento, come viene trattato ciascun campo durante l’elaborazione e la validazione: se deve essere compilato, se gli utenti possono vederlo o modificarlo, se una persona deve confermarlo e quanta affidabilità deve avere il riconoscimento prima che un valore venga accettato senza avviso.

Apri la pagina in **Impostazioni → Elaborazione dei documenti → Tipi di Documento** e seleziona **Campi** sulla scheda del tipo di documento.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-it.png" alt="Pagina Impostazioni del campo del tipo di documento Fattura: cursori OCR e Punteggio di corrispondenza e pulsante Ripristinare le impostazioni predefinite in alto, poi il gruppo Dettagli della fattura con una riga per campo e le colonne Obbligatorio, Solo lettura, Nascosto, Convalida forzata, Conta come correzione, Utilizzare l’IA, OCR, Punteggio di corrispondenza e Formula"><figcaption><p>La pagina <strong>Impostazioni del campo</strong> del tipo di documento Fattura. Gli interruttori e le soglie di una riga valgono solo per quel campo.</p></figcaption></figure>

## Quando modificare le impostazioni dei campi

* Un valore manca o è errato con regolarità e gli utenti non devono poter completare un documento senza di esso: contrassegna il campo come **Obbligatorio**.
* Un valore deve essere sempre controllato da una persona, ad esempio un importo che viene pagato: usa **Convalida forzata**.
* Un valore viene mostrato solo a scopo informativo o viene compilato da uno script: usa **Solo lettura** o **Nascosto**.
* Troppi campi vengono segnalati con un avviso di bassa affidabilità o di bassa corrispondenza, oppure troppo pochi: regola le soglie **OCR** e **Punteggio di corrispondenza**.

## Che cosa tenere presente

* Una modifica vale solo per il tipo di documento selezionato. Gli altri tipi di documento mantengono le proprie impostazioni.
* Le modifiche nelle righe dei campi vengono applicate quando fai clic su **Salva le impostazioni**. **Ripristinare le impostazioni predefinite**, **Creare un campo** e **Creare un nuovo gruppo** agiscono subito.
* Impostazioni come **Obbligatorio** e **Convalida forzata** cambiano ciò che gli utenti devono fare prima che un documento possa essere validato. Dopo ogni modifica controlla alcuni documenti reali, possibilmente prima in un’organizzazione di test.

I dettagli di ogni colonna sono descritti in [Campi](README.md) e in [Configurazione delle proprietà dei campi](configuring-field-properties-1.md).
