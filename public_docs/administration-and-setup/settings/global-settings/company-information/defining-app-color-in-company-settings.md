# Definire l'App-Color

## Panoramica

L'impostazione **App-Color** consente a un amministratore di definire il colore principale dell'interfaccia di DocBits per l'organizzazione. Serve soprattutto a distinguere gli ambienti, ad esempio un ambiente di test, sandbox e produzione: se ognuno ha un aspetto diverso, gli utenti si accorgono subito in quale ambiente stanno lavorando e hanno meno probabilità di eseguire un'azione critica in quello sbagliato.

App-Color è una scheda della pagina **Appearance**. Appearance controlla anche il tema colore completo, il raggio degli angoli, la densità, l'ombra e il carattere; vedi [Appearance](../../appearance.md). Questa pagina descrive solo la scheda App-Color. Non fa più parte della pagina Informazioni sulla società.

## Dove si trova

Apri **Impostazioni → Organizzazione e accesso → Aspetto** (solo per gli amministratori dell'organizzazione) e individua la scheda **Colore dell'app** (*Personalizza i colori e il marchio dell'app per diversi ambienti*). La scheda si trova sotto **Modelli** e sopra **Generale**.

## Impostare l'App-Color

<figure><img src="../../../../.gitbook/assets/appearance-app-color-20261207-it.png" alt="Scheda Colore dell'app nella pagina Aspetto, con l'icona del contagocce accanto al campo Colore"><figcaption><p>La scheda Colore dell'app con il campo Colore e l'icona del contagocce, che apre il selettore dei colori.</p></figcaption></figure>

1. Fai clic sull'icona del contagocce a destra del campo **Colore**. Si apre il selettore dei colori. In alternativa, digita un valore esadecimale nel campo: tre o sei cifre, con o senza il `#` iniziale (ad esempio `#2388AE` o `2388ae`); maiuscole e minuscole sono entrambe accettate.
2. Scegli il colore. Il campo **Colore** mostra il valore esadecimale del colore selezionato. Mentre digiti o scegli, DocBits applica il colore dal vivo all'applicazione nella tua sessione del browser, così puoi valutarlo subito. Gli altri utenti non vedono ancora nulla. Se lasci la pagina senza salvare, viene ripristinato il colore precedente.
3. Fai clic sul pulsante **Salva** nella barra di intestazione della pagina Aspetto. Non esiste un salvataggio separato per l'App-Color: lo stesso pulsante salva anche le eventuali modifiche al tema. Dopo il salvataggio, l'interfaccia utilizza il nuovo colore.

Per tornare al colore predefinito **#2388AE**, fai clic su **Reimposta** nella scheda Colore dell'app. Questo inserisce solo il valore predefinito nel campo (il pulsante è disabilitato se il valore predefinito è già impostato); la modifica ha effetto dopo aver fatto clic su **Salva**. Il pulsante **Reset theme** nell'intestazione della pagina non modifica l'App-Color; vedi [Appearance](../../appearance.md#save-and-reset).

Se nella pagina Appearance viene mostrato l'avviso «Organisation themes are not available for this organisation», è bloccata solo la parte relativa al tema. L'App-Color può comunque essere modificato e salvato.

## Scegliere colori che distinguano gli ambienti

* Assegna a ogni ambiente un colore chiaramente diverso, ad esempio un colore caldo come giallo o arancione per un ambiente di test, blu per una sandbox e il colore predefinito per la produzione.
* Scegli colori con un contrasto sufficiente rispetto al testo bianco e agli sfondi bianchi. Un colore molto chiaro (bianco o grigio chiaro) può rendere difficili da leggere pulsanti e testo.
* Concorda lo schema dei colori con il tuo team e mettilo per iscritto, in modo che ogni nuovo ambiente lo rispetti.

## Pagine correlate

* [Appearance](../../appearance.md)
* [Informazioni sulla società](README.md)
