# Scadenza dei documenti

**Scadenza dei documenti** (Documents Expiry) controlla per quanto tempo DocBits conserva i tuoi documenti. Trascorso il periodo scelto, DocBits elimina automaticamente i documenti. Le impostazioni valgono per l'intera organizzazione e solo gli amministratori possono modificarle. Usale per rispettare le tue regole di conservazione e i requisiti di protezione dei dati e per tenere sotto controllo la quantità di dati archiviati.

{% hint style="warning" %}
L'eliminazione avviene automaticamente e riguarda ogni documento più vecchio del periodo scelto. Vale anche **retroattivamente**: quando salvi un periodo, i documenti già più vecchi di quel periodo vengono eliminati alla successiva esecuzione della pulizia, che segue entro pochi minuti e non dà alcun preavviso. Con **Delete document after** questo include i documenti ancora in elaborazione, ad esempio in revisione, in approvazione o in attesa di esportazione.

I documenti eliminati vengono contrassegnati come eliminati (soft delete). L'applicazione non offre alcun modo per ripristinarli. Concorda i periodi con i reparti che hanno bisogno dei documenti e assicurati che la copia esportata nel tuo ERP o archivio sia completa prima che i documenti scadano.
{% endhint %}

## Dove trovarla

**Settings → Document Processing → Documents Expiry**. La pagina ha il titolo **General Document Settings** e contiene una scheda comprimibile, **Documents Expiry**, aperta per impostazione predefinita. È disponibile solo per gli amministratori.

Non c'è alcun pulsante **Save**. Modificando un menu a discesa il valore viene salvato subito e compare il messaggio *Saved Successfully!*.

<figure><img src="../../../.gitbook/assets/documents-expiry-full-20261207-it.png" alt="La pagina Impostazioni generali del documento con la scheda Scadenza dei documenti e le sue due impostazioni, Eliminare il documento dopo (48 ore) ed Eliminare il documento finito dopo (4 settimane)"><figcaption><p>Le due impostazioni di conservazione di Documents Expiry.</p></figcaption></figure>

## Le due impostazioni

| Impostazione | Si applica a |
| --- | --- |
| **Delete document after** | Documenti in generale, in qualsiasi stato. |
| **Delete finished document after** | Documenti conclusi: quelli con stato classified, error, export error, e-invoice validation failed o finished. I documenti con stato **exported** **non** sono coperti da questa impostazione. |

Entrambi i periodi decorrono dal **caricamento** del documento, non dalla sua ultima modifica né dal suo completamento. Le due impostazioni sono indipendenti: se sono impostate entrambe, un documento concluso viene eliminato non appena è più vecchio del più breve dei due periodi.

Usa la seconda impostazione se i documenti conclusi devono essere rimossi prima di quelli ancora in elaborazione. Per ogni impostazione scegli un periodo dal menu a discesa:

<figure><img src="../../../.gitbook/assets/documents-expiry-dropdown-20261207-it.png" alt="L’elenco aperto di Eliminare il documento finito dopo con le voci (vuota), Predefinito, 48 ore, 1 settimana, 2 settimane e 4 settimane"><figcaption><p>I periodi di conservazione disponibili.</p></figcaption></figure>

| Opzione | Significato |
| --- | --- |
| *(vuoto)* | Nessuna eliminazione automatica da parte di questa impostazione. |
| **Default** | Nessuna eliminazione automatica da parte di questa impostazione. |
| **48 Hours** | I documenti vengono eliminati dopo 48 ore. |
| **1 Week** | I documenti vengono eliminati dopo una settimana. |
| **2 Weeks** | I documenti vengono eliminati dopo due settimane. |
| **4 Weeks** | I documenti vengono eliminati dopo quattro settimane. |

## Cosa considerare

* **L'esportazione non è conservazione.** Un'esportazione riuscita non significa che il documento sia già stato eliminato in DocBits. L'eliminazione di un documento in DocBits non rimuove la copia nel tuo ERP o archivio.
* **I backup hanno una pianificazione propria.** L'eliminazione di un documento in DocBits non rimuove nello stesso momento le copie di backup. Scadono quando termina il periodo di conservazione del rispettivo backup.
* **Altri dati seguono altre regole.** File OCR temporanei, log e backup non sono controllati da questa impostazione. La pagina [Archiviazione, conservazione e cancellazione dei dati](../../../security/data-storage-and-retention.md) spiega le differenze.
* **Il periodo più breve è 48 ore.** Il menu a discesa non offre periodi più brevi.
* **Controlla i valori effettivi.** **Default** e l'opzione vuota non eliminano nulla da soli. Scegli uno dei periodi se i documenti devono essere eliminati.
* **Prova prima.** Scegli prima un periodo lungo e accorcialo solo quando sei sicuro che nessuno abbia più bisogno dei documenti.
