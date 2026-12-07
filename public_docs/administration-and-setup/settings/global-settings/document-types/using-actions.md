# Utilizzo delle azioni

Il menu **Azioni** di un sottotipo offre anche **Copia** ed **Elimina**. Aprilo da **Impostazioni → Elaborazione documenti → Tipi di documento → Sottotipi di documento**, nella riga del sottotipo. Le altre voci (**Campi**, **Layout Builder**, **Script**) sono descritte in [Configurare i sottotipi](configure-subtypes.md).

## Copiare un sottotipo

Usa **Copia** quando un nuovo sottotipo deve partire da uno esistente, per esempio una seconda variante di fornitore con piccole differenze.

1. Nella riga del sottotipo apri **Azioni** e seleziona **Copia**.
2. Nella finestra **Clone Sub Document Type** mantieni il nome proposto (termina con `_copy`) oppure inseriscine uno più chiaro.
3. Seleziona **Salva** per creare la copia, oppure **Annulla** per uscire senza crearla.

La copia parte con i campi, le impostazioni dei campi e i layout dell'originale. Gli script **non** vengono copiati; collegali di nuovo alla copia in **Script**. Il titolo della copia è inizialmente uguale al suo nome, perciò cambialo in **Modifica** se vuoi un nome visualizzato diverso. Le modifiche alla copia non modificano l'originale.

## Eliminare un sottotipo

1. Nella riga del sottotipo apri **Azioni** e seleziona **Elimina**.
2. Conferma il messaggio **Sei sicuro?** con **Elimina**.

{% hint style="warning" %}
L'eliminazione rimuove solo il sottotipo stesso; il tipo di documento principale e i suoi documenti non vengono eliminati. Elimina un sottotipo solo quando non serve più e controlla prima se documenti o fornitori lo usano ancora. Nell'interfaccia non c'è alcun annullamento; se vuoi solo fare una prova, usa **Copia** e lavora sulla copia.
{% endhint %}
