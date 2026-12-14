# Agenti

[12 casi pratici con più agenti](multi-agent-use-cases.md)

[Come far collaborare più agenti](multi-agent.md)

Un agente è uno specialista con istruzioni fisse e basi di conoscenza fisse. Lo scegli in **Chat** e lo stesso agente può essere eseguito in un'automazione. Company Brain include agenti integrati, i modelli settoriali ne aggiungono tre ciascuno e puoi crearne di tuoi.

## L'elenco degli agenti

Apri **Company Brain** → **Agents**. Le schede **All**, **Starred**, **Recent** e **Workspace** filtrano l'elenco. Le schede degli agenti sono raggruppate così:

* **Built-in:** gli agenti forniti con Company Brain: **Standard**, **Thorough**, **Wiki Questioner** e **DocBits Data Analyst**. [Scegliere l'agente giusto](choose-the-right-agent.md) spiega come si differenziano.
* **Created by me:** i tuoi agenti.
* **Workspace · Other members:** gli agenti dei tuoi colleghi e dei modelli settoriali.

<figure><img src="../../.gitbook/assets/cb-agents-it.png" alt="Scheda Agents con i pulsanti Create Agent e Create with assistant, i filtri All, Starred, Recent e Workspace e le schede degli agenti integrati"><figcaption><p>L'elenco degli agenti con gli agenti integrati.</p></figcaption></figure>

Ogni scheda mostra il nome, una breve descrizione, chi può usare l'agente (per esempio **Organisation-wide**) e icone che indicano che cosa può usare, come le basi di conoscenza.

## Descrivere un agente in una frase

1. Scegli **Create with assistant**.
2. Scrivi per chi lavora l'agente e che cosa deve fare. Il campo accetta fino a 2000 caratteri. Il suggerimento sullo schermo propone un esempio: un agente di supporto che risponde a domande sul prodotto dalla nostra base di conoscenza, cita le fonti e segnala le informazioni mancanti.
3. Scegli **Continue with assistant**. L'assistente sceglie le risorse e crea l'agente. Con **Configure manually** compili invece tutto da solo.

<figure><img src="../../.gitbook/assets/cb-agent-describe-it.png" alt="Finestra Describe your agent con il campo Task description e i pulsanti Configure manually e Continue with assistant"><figcaption><p>La finestra «Describe your agent».</p></figcaption></figure>

Controlla il risultato prima di affidartici. Apri il nuovo agente e guarda le basi di conoscenza e le istruzioni scelte dall'assistente. Modifica ciò che non va.

## Creare un agente a mano

Scegli **Create Agent**. L'editor ha queste sezioni:

| Sezione | Cosa imposti |
| --- | --- |
| **Basic Info** | **Running Mode** (**Standard** o **Thorough**), **Agent Type** (una preimpostazione che compila le istruzioni, l'elenco degli strumenti e le basi di conoscenza consigliate), **Name**, **Description** e **Long-term Memory**. |
| **Prompts** | Le istruzioni dell'agente. |
| **Conversation** | Come l'agente conduce una conversazione. |
| **Question suggestions** | Domande suggerite all'inizio di una chat. |
| **Knowledge Base** | Da quali basi di conoscenza legge l'agente. |
| **Tools** | Quali strumenti può usare l'agente. |

Scrivi le istruzioni in modo che l'agente indichi la fonte di ogni valore e risponda «non presente nei documenti» quando un valore manca. Gli agenti dei modelli settoriali seguono queste regole e possono servire da esempio.

## Far collaborare più agenti su un compito

In un unico compito puoi nominare più agenti e i loro incarichi. L'assistente DocBits affida ogni parte all'agente indicato e gli agenti lavorano con i propri modelli e le proprie basi di conoscenza. Per esempio: «Chiedi all'agente Clause lookup il periodo di preavviso del contratto X e all'agente Contract parties tutte le parti del contratto. Poi riassumi entrambe le risposte in una sola, con le fonti.»

Funziona in una chat e in un'automazione. In un'automazione non scegli un agente da un campo: lo nomini nel testo del compito. Vedi [Automazioni](automations.md).

<!-- Belegstand: Delegation an benannte Agenten ist im Code und in den Oberflächentexten belegt (agent.ts: "To delegate work, name the agents and their assignments in the task", "Delegated agents use their own models", "Delegated task"). Ein Lauf mit zusammengeführter Antwort ist im Browser noch nicht abgenommen (Gate G3 der Video-Skripte). Vor dem Veröffentlichen von Beispielantworten prüfen. -->

## Chi può usare un agente

Con **Organisation-wide** un agente è visibile a tutti nell'organizzazione. In una sotto-organizzazione vedi gli agenti di quella sotto-organizzazione. Vedi [Amministrazione](administration.md#sotto-organizzazioni).

## Consigli

* Dai all'agente un nome chiaro e una descrizione che indichi per quali documenti è pensato. I colleghi scelgono in base alla descrizione.
* Un agente, un compito. Crea un secondo agente invece di aggiungere un secondo compito al primo.
* Inizia con **Standard**. Passa a **Thorough** quando le risposte richiedono confronti tra più documenti.
