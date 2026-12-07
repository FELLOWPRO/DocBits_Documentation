# Layout per origine

{% embed url="https://youtu.be/-m45XGiIeig" %}
Impostazione Origin di DocBits spiegata: Standard nazionali per formati di data e numero
{% endembed %}

DocBits eccelle nell'adattare i layout dei documenti in base alle loro origini geografiche, standardizzando al contempo elementi come i formati di valuta in base alle impostazioni del browser dell'utente. Esploriamo come puoi sfruttare il Layout Builder per personalizzare i layout per diverse origini, come gli Stati Uniti e la Germania.

{% hint style="info" %}
Questa pagina descrive il builder basato sull'origine. Viene usato per i tipi di documento in cui **Manage Layouts** è disattivato: il link **Layouts** sulla scheda del tipo di documento apre **Layouts & Selection Rules**, e i layout si aprono in questo builder, con un selettore dell'origine in alto a sinistra. Se **Manage Layouts** è attivo, sono le regole di selezione a scegliere il layout e l'origine è solo una condizione tra molte; vedi [Regole di selezione del layout](../../settings/global-settings/document-types/layout-manager/layout-selection-rules.md).
{% endhint %}

<figure><img src="../../../.gitbook/assets/s150-origin_layout_1-it.png" alt="Generatore di layout con i comandi in italiano."><figcaption><p>Generatore di layout con i comandi in italiano.</p></figcaption></figure>

## **Comprendere la personalizzazione basata sull'origine**

* Standardizzazione di valuta e formato: Indipendentemente dalla valuta o dal formato del documento originale, DocBits converte questi elementi in un formato ISO standardizzato sul server, in linea con le impostazioni del browser dell'utente.
* Personalizzazione del layout geografico: Il sistema consente la personalizzazione dei layout dei documenti in base alla loro origine geografica. Ciò significa che puoi definire campi e formati specifici per documenti provenienti da diversi paesi.

## **Esempio: Layout USA vs Germania**

* Layout USA: Per una fattura statunitense, potresti includere campi per la tassa comunale (city tax), in linea con la struttura fiscale comune negli Stati Uniti.
* Layout Germania: Al contrario, un layout di fattura tedesca può omettere il campo della tassa comunale, poiché non è un addebito standard in Germania.

## **Utilizzo del Layout Builder**

* Selezionare l'Origin Layout: Nel Layout Builder, scegli l'origine nel selettore in alto a sinistra. Viene caricato il layout di quell'origine; se non ne esiste ancora uno, DocBits lo crea. Se hai modifiche non salvate, DocBits lo chiede prima.
* Personalizzare i campi: Adatta il layout aggiungendo o rimuovendo campi. Ad esempio, includi 'City Tax' per un layout USA.
* Applicare e testare: Una volta personalizzato, applica il layout ai tuoi documenti e verifica per garantire l'accuratezza.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/origin_layout_2.svg)

## **Suggerimenti per una personalizzazione efficace**

* Comprendere le differenze regionali: Familiarizza con le sfumature fiscali e di formato delle diverse regioni.
* Aggiornamenti coerenti: Aggiorna regolarmente i tuoi layout per riflettere eventuali cambiamenti nelle normative regionali.
* Feedback degli utenti: Utilizza il feedback degli utenti di diverse regioni per perfezionare ulteriormente i layout.

## Applicare il layout predefinito a più Origins

Quando desideri applicare il layout predefinito a più origini, seleziona l'icona **Applica il layout predefinito alle origini** nell'intestazione del builder.

<figure><img src="../../../.gitbook/assets/s150-origin_layout_3-it.png" alt="Selezione dell’origine; i nomi delle origini configurate restano invariati."><figcaption><p>Selezione dell’origine; i nomi delle origini configurate restano invariati.</p></figcaption></figure>

Apparirà un popup dove puoi selezionare le origini a cui desideri applicare il layout predefinito. Puoi usare **Seleziona tutto** o **Deseleziona tutto** per gestire rapidamente la tua selezione. Il popup mostra il numero di origini attualmente selezionate.

<figure><img src="../../../.gitbook/assets/s150-origin_layout_4-it.png" alt="Finestra per applicare il layout predefinito alle origini."><figcaption><p>Finestra per applicare il layout predefinito alle origini.</p></figcaption></figure>

Dopo aver effettuato la selezione, fai clic su **Applica alle origini**. Un messaggio di successo confermerà che le origini sono state aggiornate.
