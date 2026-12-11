# Gravità delle regole

Ogni regola di validazione ha una gravità. Puoi cambiare la gravità di ogni regola per la tua organizzazione, ad esempio per tollerare un problema di formattazione minore di un buon fornitore. Questa pagina fa parte di [Validazione delle fatture elettroniche](./). Solo gli amministratori dell'organizzazione possono cambiare le gravità.

<figure><img src="../../../../../.gitbook/assets/einvoice-severity-legend-20261207-it.png" alt="La scheda Che cosa significano questi livelli di gravità seguita dalla tabella delle regole con i filtri, il link di ripristino e il menu a discesa Gravità per ogni regola"><figcaption><p>La spiegazione dei livelli di gravità e la tabella delle regole con un menu a discesa Gravità per ogni regola.</p></figcaption></figure>

## La tabella delle regole

La tabella delle regole in fondo alla scheda **Regole e politiche** elenca tutte le regole di validazione (più di 1.600). Restringila con i filtri:

| Filtro | Utilizzo |
| --- | --- |
| **Strato** | Il gruppo di controlli a cui appartiene una regola, ad esempio _PDF format L0_. |
| **Profilo** | Il profilo di fattura elettronica a cui si applica la regola. |
| **Versione** | La versione dello standard a cui si applica la regola. |
| **Cerca codice o campo** | Trova una regola tramite il suo codice o il campo della fattura che controlla. |

Ogni riga mostra **Strato**, **Codice**, **Profilo**, **Versione**, **Campo** e la **Gravità**. Apri la freccia **Dettagli** all'inizio della riga per leggere cosa controlla la regola.

## Cambiare una gravità

Seleziona un nuovo valore nel menu a discesa **Gravità** della regola. Le opzioni sono **Errore fatale**, **Errore**, **Avvertimento** e **Informazioni**. Sotto il menu a discesa la tabella mostra la gravità **Default** della regola, così vedi sempre a cosa puoi tornare.

* **Scopo:** adattare il rigore delle singole regole al tuo processo e ai tuoi fornitori.
* **Effetto:** la modifica vale solo per la tua organizzazione e per i nuovi controlli. Ad esempio, riducendo una regola da **Errore** a **Avvertimento**, un risultato di questa regola non ferma più il documento; compare solo nel rapporto di convalida. I rapporti già salvati non cambiano.
* **Livello minimo:** alcune regole non possono scendere sotto **Errore fatale** o **Errore**. La tabella mostra allora l'indicazione «Livello minimo Errore fatale: un livello inferiore consentirebbe di considerare valido un documento non controllato.». Queste regole interrompono il controllo stesso, quindi un livello inferiore lascerebbe passare un documento non controllato.
* **Default:** le gravità definite dagli standard. Ogni regola modificata viene registrata nel [registro delle modifiche](validation-change-log.md).

## Ripristino

Il link rosso **Reimposta tutte le modifiche alle regole (n)** sopra la tabella riporta ogni regola modificata al suo valore predefinito. `n` è il numero di regole che hai modificato. Usalo se le impostazioni sono diventate confuse. Le modifiche rimosse compaiono nel [registro delle modifiche](validation-change-log.md) con l'azione **Sovrascrittura rimossa**.

{% hint style="warning" %}
Riduci la gravità di una regola solo se sei sicuro che il risultato sia innocuo per il tuo processo. Le regole derivano dagli standard ufficiali. Se abbassi la gravità di una regola, vengono accettate fatture che violano lo standard, il che può contare se la fattura deve essere giuridicamente valida, ad esempio a fini fiscali.
{% endhint %}

## Significato delle gravità

Il significato di **Errore fatale**, **Errore**, **Avvertimento** e **Informazioni** è spiegato in [Configurazione della validazione e versioni accettate](validation-setup.md#gravita) e nella scheda **Che cosa significano questi livelli di gravità?** della pagina. Una gravità modificata compare anche nel [rapporto di convalida](validation-report.md) nella colonna **Your organisation**.

La procedura guidata conserva i livelli di gravità modificati a mano. Prima di salvare, verifica versioni, profili, blocco e notifiche. I rapporti già salvati restano invariati. [Configurazione della validazione e versioni accettate](validation-setup.md)
