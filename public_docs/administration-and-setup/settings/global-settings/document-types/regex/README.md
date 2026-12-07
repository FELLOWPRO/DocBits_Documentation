# Espressioni regolari (Regex)

Un'espressione regolare (regex) descrive un modello di testo, ad esempio una parola come «Gutschrift» o la forma di un numero d'ordine. DocBits usa le espressioni regolari in due punti: per classificare i documenti con il Regex Manager e negli script per leggere o ripulire valori.

## Classificare i documenti con il Regex Manager

Il Regex Manager classifica un documento cercando un modello nel suo testo. Se il modello corrisponde, il documento riceve il tipo di documento (e, per un modello di origine, l'origine) a cui il modello appartiene. Un modello per «Gutschrift» può ad esempio classificare un documento come nota di credito.

Lo usi quando crei un tipo di documento personalizzato: scegli **Regex** invece di **Auto** nel passaggio di creazione. Sulle schede dei tipi di documento non esiste una voce Regex separata. I passaggi sono descritti in [Regex Manager](../../../../setup/document-types/regex-manager.md).

## Usare le espressioni regolari negli script

Gli script possono cercare e sostituire testo con le funzioni `re_search`, `re_sub` e `re_findall`, ad esempio per estrarre un numero d'ordine dal testo del documento o per rimuovere caratteri indesiderati da un numero di fattura. Vedi [Funzioni di Utilità](../script/scripting-in-docbits/utility-functions.md) e [Script in DocBits](../script/scripting-in-docbits/README.md).

## Scrivere e testare un modello

1. Annota che cosa il modello deve trovare e raccogli esempi reali, compresi i valori che **non** devono corrispondere.
2. Mantieni il modello il più semplice possibile. Usa `\d` per una cifra, `\w` per una lettera, una cifra o un trattino basso, `\s` per uno spazio, `.` per un carattere qualsiasi, `?` per zero o uno, `+` per uno o più e `*` per un numero qualsiasi di ripetizioni. Fai precedere da una barra rovesciata i caratteri speciali come `.` se intendi proprio quel carattere.
3. Sii abbastanza specifico da evitare corrispondenze errate, ad esempio `Order number:\s*(\d+)` invece di `\d+`.
4. Prova con documenti di fornitori e layout diversi prima di affidarti al modello. In un ambiente cliente, prova prima in un'organizzazione di test.
5. Documenta a cosa serve il modello, così che i colleghi possano mantenerlo.

Se un modello corrisponde a troppo, controlla le parti avide come `.*` e rendile più specifiche. Se non corrisponde a nulla, controlla spazi, interruzioni di riga e caratteri speciali nel testo del documento.
