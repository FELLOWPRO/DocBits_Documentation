# Gravità delle regole

> In questa versione alcuni testi dell’interfaccia possono essere ancora in inglese o tradotti in modo errato. La guida ne spiega il significato; le schermate mostrano l’interfaccia originale.

Ogni regola di validazione ha una gravità. Puoi cambiare la gravità di ogni regola per la tua organizzazione. Questa pagina fa parte di [Validazione della fattura elettronica](./). Solo gli amministratori dell'organizzazione possono cambiare le gravità.

<figure><img src="../../../../../.gitbook/assets/einvoice-rule-table-it.png" alt="Tabella delle regole con le etichette effettive dell’interfaccia. In questa versione alcuni testi dell’interfaccia possono essere ancora in inglese o tradotti in modo errato. La guida ne spiega il significato; le schermate mostrano l’interfaccia originale."><figcaption><p>Tabella delle regole con le etichette effettive dell’interfaccia. In questa versione alcuni testi dell’interfaccia possono essere ancora in inglese o tradotti in modo errato. La guida ne spiega il significato; le schermate mostrano l’interfaccia originale.</p></figcaption></figure>

La tabella delle regole elenca tutte le regole di validazione. Filtra per **Layer** (il gruppo di controlli a cui appartiene una regola), **Profile** (il profilo di fattura elettronica) o **Version**, oppure cerca per codice o campo. Per ogni regola puoi sovrascrivere la **Severity** dal menu a discesa per adattarla alla policy della tua organizzazione. Ad esempio, riducendo una regola da `ERROR` a `WARNING`, un risultato di questa regola non ferma più il documento; compare solo nel rapporto di convalida.

Il significato di **FATAL**, **ERROR**, **WARNING** e **INFO** è spiegato in [Configurazione della validazione e versioni accettate](validation-setup.md#gravita). Una gravità modificata compare anche nel [rapporto di convalida](validation-report.md) nella colonna **Your organisation**.

{% hint style="warning" %}
Riduci la gravità di una regola solo se sei sicuro che il risultato sia innocuo per il tuo processo. Le regole derivano dagli standard ufficiali. Se abbassi la gravità di una regola, vengono accettate fatture che violano lo standard, il che può contare se la fattura deve essere giuridicamente valida, ad esempio a fini fiscali.
{% endhint %}

Le gravità definite dagli standard sono i valori predefiniti. Le sovrascritture che imposti valgono solo per la tua organizzazione e ogni modifica viene registrata nel [registro delle modifiche](validation-change-log.md).
