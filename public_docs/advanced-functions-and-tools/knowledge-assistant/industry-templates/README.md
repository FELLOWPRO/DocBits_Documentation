# Modelli settoriali

**Possiamo confermare l’intervento per venerdì?** La macchina è ferma. Per lo stesso ricambio, la copia del listino indica tre giorni di consegna e l’originale ne indica diciotto. Prima di fissare la data, l’ufficio acquisti deve chiarire la differenza.

## Dalla prima domanda al controllo settimanale

1. **Raccogli i documenti.** [Crea una base di conoscenza](../set-up-a-knowledge-base.md) per il progetto, assegnale un nome e scegli **Document-based** in **Advanced**. Aggiungi i due listini, i piani di manutenzione e i rapporti di intervento. Attendi che l’elaborazione sia completa.
2. **Confronta le versioni.** Nella [chat](../chat-with-sources.md) seleziona la base e chiedi «Quali tempi di consegna indicano i due listini per il ricambio ET-2607-2048? Cita entrambe le fonti». La ricerca recupera i passaggi pertinenti e il modello li usa per formulare la risposta. È il principio del **RAG**. Apri le fonti e verifica codice, data e versione.
3. **Individua la macchina.** Il **wiki** raccoglie le informazioni in pagine collegate. Il [grafo della conoscenza](../knowledge-graph.md), da attivare separatamente, può collegare il ricambio del listino alla macchina citata nel piano di manutenzione. Controlla il collegamento nei documenti originali.
4. **Riutilizza il confronto.** Collega un [agente personalizzato](../agents.md) alla base e dagli questa istruzione «Confronta i tempi per codice, cita le fonti e segnala i dati mancanti». Per un altro ricambio, seleziona l’agente nella chat e inserisci il nuovo codice.
5. **Programma i controlli.** Per individuare ogni settimana i contratti di manutenzione in scadenza, aggiungili alla base. Prova l’[automazione](../automations.md) in pausa con scadenze note e verifica i risultati nella cronologia prima di attivare la pianificazione.

[Prova Company Brain con tre documenti di esempio sui certificati di una pompa](../README.md)

## Scegli un modello e guarda la dimostrazione

Un modello settoriale ti offre un punto di partenza: tre basi di conoscenza e tre agenti adatti alle attività tipiche del tuo settore. Un amministratore lo attiva con un clic in **Company Brain** → **Impostazioni** → **Organisation** → **Industry templates**. Poi carichi i tuoi documenti e inizi a fare domande. Vedi [Attività e dove trovarle](../tasks-and-where-to-find-them.md#attivare-un-modello-settoriale-amministratore).

{% hint style="info" %}
Tutti gli esempi nelle pagine dei settori utilizzano **dati demo inventati**: 30 documenti fittizi, brevi e puliti, per ogni settore. Aziende, numeri di documento, importi e valori sono inventati. Ogni pagina indica anche che cosa non abbiamo testato.
{% endhint %}

<figure><img src="../../../.gitbook/assets/cb-templates-it.png" alt="Sezione Industry templates con nove schede di modelli, ciascuna con tre agenti e tre basi di conoscenza"><figcaption><p>I nove modelli settoriali in Company Brain, Impostazioni, Organisation.</p></figcaption></figure>

| Settore | Documenti tipici | Video in italiano |
| --- | --- | --- |
| [Edilizia, costruzioni ed energia](construction.md) | Contratti di costruzione, ordini di modifica, diari di cantiere, certificati energetici | [Quale penale si applica per ogni giorno lavorativo?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/it/af2a7ad2f3e5fcb2/index.html?v=company-brain-construction) |
| [Commercio e ingrosso](trade.md) | Contratti di fornitura, anagrafiche articoli, reclami, certificati dei fornitori | [Perché con dieci scatole mancano 390 pezzi?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/it/af2a7ad2f3e5fcb2/index.html?v=company-brain-trade) |
| [Alimenti e bevande](food.md) | Certificati dei fornitori, specifiche, registrazioni CCP, entrate merci | [Quale punteggio vale, 97,5% o 78,6%?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/it/af2a7ad2f3e5fcb2/index.html?v=company-brain-food) |
| [Trasporti, dogana e ricambi aeronautici](transport.md) | Lettere di vettura, dichiarazioni doganali, certificati di rilascio | [Che cosa dimostra la nota sul danno?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/it/af2a7ad2f3e5fcb2/index.html?v=company-brain-transport) |
| [Ingegneria meccanica e impiantistica](mechanical-engineering.md) | Piani di manutenzione, distinte dei ricambi, accordi con i fornitori | [Il ricambio arriva in tre o diciotto giorni?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/it/af2a7ad2f3e5fcb2/index.html?v=company-brain-mechanical-engineering) |
| [Prodotti elettrici e industriali](electrical.md) | Certificati di collaudo, condizioni di garanzia, rapporti di assistenza | [Perché ci sono due misure per lo stesso numero di colata?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/it/af2a7ad2f3e5fcb2/index.html?v=company-brain-electrical) |
| [Diritto e contratti](legal-and-contracts.md) | Contratti e addendum, disdette, modelli di contratto, linee guida | [Quando va lasciata vuota la data di scadenza?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/it/af2a7ad2f3e5fcb2/index.html?v=company-brain-legal-and-contracts) |
| [Chimica](chemicals.md) | Schede di sicurezza, certificati di lotto, rapporti di ispezione, specifiche | [Perché lo stesso lotto ha due valori di umidità?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/it/af2a7ad2f3e5fcb2/index.html?v=company-brain-chemicals) |
| [Scienze della vita](life-sciences.md) | Rapporti di audit, accordi di qualità, estratti di linee guida, documenti dei fornitori | [Il rapporto è ancora valido?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/it/af2a7ad2f3e5fcb2/index.html?v=company-brain-life-sciences) |

## Cosa hanno in comune tutti i modelli

* **Disattivati finché non li attivi.** Solo gli amministratori vedono la scheda **Organisation** con **Industry templates**. Disattivando un modello gli agenti vengono rimossi; le basi di conoscenza e i documenti restano e, riattivandolo, non vengono creati duplicati.
* **Risposte con prove.** Ogni risposta indica il proprio documento e l'anteprima mostra il passaggio. Se un'informazione manca, la risposta è «non presente nei documenti».
* **I tuoi documenti.** I modelli includono basi di conoscenza vuote. Nulla viene riempito al posto tuo.
* **Panoramica settimanale.** Un assistente per modello può compilare ciò che sta per scadere. È disattivato per impostazione predefinita e consegna il risultato nella cronologia dell'assistente, non via e-mail. Vedi [Attività e dove trovarle](../tasks-and-where-to-find-them.md#panoramica-settimanale-automations).

## Pianificare un progetto pilota

Per scoprire quanto bene funziona un modello per te, carica da 30 a 50 dei tuoi documenti relativi a un processo in cui un record mancante o errato costa denaro, una scadenza o un audit. Poni dieci domande di cui conosci la risposta e due su informazioni che non esistono. Poi confronta quanto tempo serve per ottenere una risposta con prove e quante risposte confermi dopo aver aperto la fonte.
