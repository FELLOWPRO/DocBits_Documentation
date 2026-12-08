# Accessi (Attività e audit)

La scheda **Accessi** mostra agli amministratori quando le persone hanno effettuato l'accesso a DocBits, come lo hanno fatto e quali tentativi sono falliti. Sostituisce la precedente pagina Analisi degli accessi; il vecchio indirizzo `/settings/login-analytics` apre questa scheda.

> **Accesso:** apri **Impostazioni → Sistema e amministrazione → Attività e audit** con un account amministratore e scegli la scheda **Accesso**. Per l'ultimo accesso di un singolo utente è sufficiente la pagina [Utenti](README.md).

<figure><img src="../../../../../.gitbook/assets/users-signins-20261207-it.png" alt="Pagina Attività e audit con la scheda Accesso aperta, con il grafico Accessi giornalieri e la tabella degli accessi; i nomi utente sono segnaposto"><figcaption><p>La scheda Accesso con il grafico e la tabella. I nomi utente sono segnaposto.</p></figcaption></figure>

## Trovare gli accessi

| Controllo | Che cosa fa |
|---|---|
| **Cerca** | Trova gli accessi di una persona. Inserisci almeno due caratteri. |
| **Periodo** | Limita l'elenco agli ultimi 7, 30 o 90 giorni (predefinito: 30). Periodi più lunghi sono offerti solo se l'ambiente conserva uno storico così ampio. |
| **Risultato** | Mostra solo gli accessi **Riusciti** o solo quelli **Falliti**; senza una scelta vengono mostrati entrambi. |
| **Aggiorna** | Ricarica l'elenco. |

## Grafico e riepilogo

Sopra la tabella un grafico mostra gli accessi riusciti e falliti nel periodo selezionato, con una frase che riassume il periodo (numero di accessi e di persone distinte). Se esistono tentativi falliti, la frase rimanda a essi, così puoi filtrare l'elenco con un clic.

## Tabella

| Colonna | Significato |
|---|---|
| **Utente** | La persona che ha effettuato l'accesso. |
| **Quando** | Data e ora del tentativo. |
| **Metodo** | Come la persona ha effettuato l'accesso: password, SAML, Microsoft, Google o altro. |
| **Risultato** | **Riuscito** o **Fallito**. Più tentativi falliti consecutivi vengono mostrati come un'unica voce con il loro numero. |
| **Motivo** | Per i tentativi falliti il motivo, per esempio una password errata. |
| **Browser · Dispositivo** | Il browser e il tipo di dispositivo (desktop, tablet o mobile). |

Utente, Quando, Metodo e Risultato si possono ordinare facendo clic sull'intestazione. La tabella mostra 10, 25 o 50 voci per pagina.

Gli account e i relativi diritti si modificano nella pagina [Utenti](README.md). Per sapere chi ha creato, modificato o eliminato risorse, vedi [Audit degli accessi](../../../log-settings/access-audit.md).
