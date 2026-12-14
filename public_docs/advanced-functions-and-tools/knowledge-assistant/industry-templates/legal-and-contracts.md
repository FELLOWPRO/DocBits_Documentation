# Company Brain per diritto e contratti

## Esercizio per avvocati e avvocate

[Scarica il pacchetto di esercizio · dodici PDF fittizi in quattro cartelle](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/Company-Brain-12-it.zip)

Prepara la richiamo alla clientela. Apri la cartella 04 con tre file fittizi. A è la lettera di costituzione in mora, B è l'offerta di Studio Westbogen e C una nota telefonica interna.

Avvia una nuova chat in Company Brain. Fai clic sulla graffetta e seleziona i tre PDF. Confronta i nomi dei file con l'immagine e poni questa domanda.

> Quale importo proviene dalla controparte in FL-2026-017? Separa richiesta di pagamento, offerta con riserva e posizione interna. Indica per ogni riga l'importo e il file. Usa solo i tre PDF. Rispondi in breve.

<figure><img src="../../../.gitbook/assets/cb-course-law-it.png" alt="Apri la domanda con i relativi file di esempio e controlla i passaggi trovati."><figcaption><p>Apri la domanda con i relativi file di esempio e controlla i passaggi trovati.</p></figcaption></figure>

Controlla ogni originale. A indica 12.000 euro. Studio Westbogen offre in B 8.500 euro, con la riserva del consenso scritto della direzione aziendale. Questo consenso manca ancora. I 9.500 euro di C sono stati discussi solo internamente.

Nella nota del richiamo scrivi quale consenso manca. Separa questo punto dall'approvazione ancora pendente della clientela. La cifra trattata internamente resta nel fascicolo.

Come controprova apri una nuova chat solo con A e C. Chiedi dell'offerta della controparte. Senza B la cifra interna non deve comparire come offerta documentata.

Per verifiche ricorrenti separa le basi di conoscenza per mandato e diritti di lettura. L'agente deve indicare per ogni affermazione la parte, la data, l'importo, la riserva e la fonte. Prova l'incarico prima manualmente. Fai poi redigere un elenco dei consensi pendenti. Il controllo delle scadenze, la valutazione giuridica e l'invio restano in studio.

[Torna al pacchetto di esercizi e alla sequenza dei passaggi](../knowledge-transfer.md)

Quali contratti ha una parte, quando terminano e che cosa dice la clausola 7? La risposta arriva con il punto del contratto e l'ufficio contratti la verifica lì.

{% hint style="info" %}
Gli esempi di questa pagina utilizzano **dati demo inventati**: dieci contratti fittizi. Nomi di aziende, numeri di contratto e date sono inventati.
{% endhint %}

## Cosa offre il modello

Un amministratore attiva il modello in **Company Brain** → **Impostazioni** → **Organisation** → **Industry templates**. Vedi [Amministrazione](../administration.md). La scheda mostra poi «On · 3 agents · 3 knowledge bases».

**Basi di conoscenza** (in cui carichi i tuoi documenti):

* Contracts and amendments (tedesco: Verträge und Nachträge): contratti firmati o approvati. Carica solo le versioni definitive, nessuna bozza. Questa base di conoscenza costruisce il grafo della conoscenza con parti del contratto, durata e periodo di preavviso.
* Notices and correspondence (tedesco: Kündigungen und Schriftverkehr): disdette, solleciti e lettere sui contratti. Indica numero del contratto, data e mittente nel nome del file o nella prima riga.
* Contract templates and policies (tedesco: Vertragsmuster und Richtlinien): modelli, moduli di clausole e linee guida interne, con un numero di versione. Un modello vale solo dove un contratto vi rinvia.

**Agenti** (ne scegli uno in Chat):

* Contract parties (tedesco: Vertragsparteien-Auskunft): chi è parte di quale contratto e quali contratti ha una parte. Usa il grafo della conoscenza e mostra la fonte.
* Clause lookup (tedesco: Klausel-Auskunft): trova clausole in contratti e modelli e le cita alla lettera con la sezione e il documento. Il contratto prevale sul modello. Non fornisce interpretazioni.
* Contract deadline watch (tedesco: Fristenwächter Verträge): indica la fine della durata e il periodo di preavviso solo dal contratto. Ogni lunedì alle 07:00 elenca i contratti che terminano nei prossimi 90 giorni e segnala i contratti che la corrispondenza ha già disdetto. L'automazione viene creata come **Paused**. Vedi [Automazioni](../automations.md).

I nomi e le descrizioni vengono creati nella lingua della persona che attiva il modello.

## Attiva prima il grafo della conoscenza

La base di conoscenza **Contracts and amendments** costruisce un grafo della conoscenza. Per questo un amministratore deve attivare la funzione **Knowledge graph** in **Company Brain** → **Settings** → **Organisation** → **Functions**. Vedi [Grafo della conoscenza](../knowledge-graph.md).

* Il grafo viene costruito solo dai documenti letti dopo l'attivazione della funzione. Carica di nuovo i contratti già presenti in DocBits.
* Senza la funzione l'agente **Contract parties** non ha un grafo da interrogare. Attiva la funzione prima di caricare i contratti.
* Le date vengono memorizzate come anno-mese-giorno, così le scadenze possono essere ordinate e filtrate.
* Un contratto senza data di fine non ha una voce «termina il» nel grafo.

## Domande di esempio dal set demo

Il modello include dieci contratti fittizi (contratti di locazione, manutenzione, fornitura quadro, licenza software, servizi, leasing, riservatezza, assicurazione, cooperazione e consulenza) e un file con i risultati attesi.

| Domanda | Risposta attesa |
| --- | --- |
| Quali contratti scadono nel 2027? (Contract deadline watch) | Cinque su dieci: i contratti di locazione, manutenzione, licenza software, assicurazione e cooperazione. |
| In quali contratti è parte Feldmark Getränke KG? (Contract parties) | Cinque contratti: locazione, manutenzione, fornitura quadro, leasing e assicurazione. |
| Chi sono le parti del contratto di cooperazione KV-2026-019? (Contract parties) | Tre: Nordlicht Lagerhaus GmbH, Rollgut Leasing AG e Spedition Wiesengrund GmbH. |
| Quando termina il contratto di consulenza BV-2026-061? (Contract deadline watch) | A tempo indeterminato. Nei documenti non c'è una data di fine. |

Le risposte sono i valori scritti nei documenti di prova. Un'esecuzione di collaudo completa di queste domande non è ancora stata portata a termine.

<!-- Belegstand: Erwartungen aus docbits/templates/recht/testdocs/erwartungen.yaml (Fragen R1 bis R4). Abnahmelauf (Parteien-Recall >= 0,9, Enddatum exakt bei >= 8 von 9) steht aus (Gate G6 der Video-Skripte). Nach der Abnahme den letzten Satz ersetzen. -->

## Cosa resta a te

* **Verifica:** ogni risposta indica la sua fonte. Aprila e leggi la clausola prima di agire. Se qualcosa non è nei tuoi documenti, l'agente dice «non presente nei documenti».
* **Controllo:** il modello è disattivato finché il tuo amministratore non lo attiva. Disattivandolo, gli agenti vengono rimossi. I tuoi documenti e le basi di conoscenza restano.
* **Separazione:** documenti e risposte sono separati per organizzazione.
* **Decisione:** gli agenti cercano e confrontano. **Non forniscono consulenza legale.** L'ultima data possibile di disdetta non viene calcolata: gli agenti indicano la fine della durata e il periodo di preavviso dal contratto e rinviano alle condizioni contrattuali. Decide l'ufficio legale.
* **Elenco delle scadenze:** l'elenco settimanale è una preselezione automatica, non un elenco completo delle scadenze.

## Non testato con il set demo

Quanto bene funzioni il modello con i tuoi contratti, per esempio contratti lunghi, scansioni, scrittura a mano o addendum con formulazioni insolite, lo può mostrare solo un progetto pilota con i tuoi documenti. Vedi [Cosa può e cosa non può fare](../what-it-can-and-cannot-do.md).
