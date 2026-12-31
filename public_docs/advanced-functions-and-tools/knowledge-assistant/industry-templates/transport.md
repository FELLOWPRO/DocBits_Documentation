# Company Brain per trasporti, dogana e ricambi aeronautici

Il trasportatore chiede quando qualcuno ha notato il danno. Chiedi la nota sulla spedizione CMR-2602-1062. Apri la lettera di vettura e trova «pallet tipped». La registrazione documenta il danno. La responsabilità è ancora aperta.

[Dalla chat a una lista di controllo settimanale con RAG, wiki, graph e un agente personalizzato – video e tre file di esercizio](../README.md)

## Due parole sulla lettera di vettura

**Che cosa dimostra la nota sulla lettera di vettura?**

Nel video compare la dicitura «Pallet ribaltato». Prima di rispondere al trasportatore, verifica il testo originale sulla lettera di vettura. La nota da sola non indica chi sia responsabile.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/industry-transport/1cc9fdffc747/it.mp4" %}

[Guarda con i sottotitoli in italiano](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/it/41cfc83637771a5a/index.html?v=company-brain-transport) · [Scarica il video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/industry-transport/1cc9fdffc747/it.mp4)

[Crea una base di conoscenza](../set-up-a-knowledge-base.md) · [Configura un agente](../agents.md) · [Tutti e nove i video di settore](README.md)

## Altri esempi dai documenti demo

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4" %}

_Demo con dati inventati · Inglese · 1:32 min · Full HD_

[Video con sottotitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.html) · [Scarica il video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4)

{% hint style="info" %}
Gli esempi in questa pagina utilizzano **dati demo inventati**: 30 documenti fittizi per questo settore. Nomi di aziende, numeri di documento e valori sono inventati.
{% endhint %}

## Cosa offre il modello

Un amministratore attiva il modello per questo settore in **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Vedi [Attività e dove trovarle](../tasks-and-where-to-find-them.md#switch-on-an-industry-template-administrator). La scheda mostra poi «On · 3 agents · 3 knowledge bases».

**Basi di conoscenza** (in cui carichi i tuoi documenti):

* Freight contracts and damage claims (tedesco: Frachtverträge und Schadensfälle)
* Customs and dangerous goods (tedesco: Zoll und Gefahrgut)
* Aviation: parts and releases (tedesco: Luftfahrt: Teile und Freigaben)

**Agenti** (ne scegli uno in Chat):

* Freight damage assistant CMR (tedesco: Frachtschaden-Assistent CMR)
* Evidence watch (tedesco: Nachweis-Wächter)
* Parts provenance checker (tedesco: Teile-Herkunftsprüfer)

I nomi e le descrizioni sono forniti con il modello. Vengono creati nella lingua della persona che lo attiva; qui il nome tedesco è indicato tra parentesi. Gli stessi nomi compaiono in **Knowledge Base** e nella selezione dell'agente in Chat.

## Domande di esempio dal set demo

| Domanda | Risposta |
| --- | --- |
| Quale targa del veicolo e quale nota di danno sono registrate per la spedizione CMR-2602-1062? | Targa XX-NR 4471, nota di danno «pallet tipped», con la lettera di vettura come fonte. |
| Ci sono dichiarazioni contraddittorie sulla massa lorda della dichiarazione doganale ZA-2609-9833? | Sì: 17.478 kg nell'originale e 8.194 kg nella copia. L'assistente indica entrambi i file e dice che si contraddicono. |
| Il certificato di rilascio PN-2607-5726 è ancora valido oggi (23 novembre 2026)? | Il documento indica una validità fino all'8 giugno 2025. L'assistente riporta la data, segnala il conflitto con lo stato e lascia a te la decisione. |

Puoi fare domande in tedesco, inglese o francese. Nei nostri test la risposta ha seguito la lingua della domanda, qualunque fosse la lingua del documento.

## Cosa resta a te

* **Verifica:** ogni risposta indica la propria fonte. Aprila e leggi il passaggio prima di agire. Se un'informazione non è presente nei tuoi documenti, l'assistente dice «non presente nei documenti».
* **Controllo:** il modello è disattivato finché il tuo amministratore non lo attiva. Disattivandolo si rimuovono gli assistenti; i tuoi documenti restano.
* **Separazione:** documenti e risposte sono separati per organizzazione.
* **Decisione:** l'assistente consulta e confronta. Approvare, pagare e valutare restano compito dei tuoi specialisti. Non fornisce consulenza legale.

## Non testato con il set demo

La redazione di una lettera di richiesta di risarcimento e il confronto tra ordine, bolla di consegna e certificato di rilascio per i ricambi non sono stati testati con il set demo. L'assistente non fornisce consulenza legale, non si assume alcuna responsabilità e non rilascia alcun ricambio.

Quanto bene funzioni l'assistente con i tuoi documenti, per esempio contratti lunghi, scrittura a mano, timbri o copie di scarsa qualità, può mostrarlo solo un progetto pilota con i tuoi documenti. Vedi [Cosa può e cosa non può fare](../what-it-can-and-cannot-do.md).
