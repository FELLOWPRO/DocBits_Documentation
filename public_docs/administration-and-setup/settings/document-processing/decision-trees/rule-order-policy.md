# Ordine della regola

Questo criterio controlla ogni regola e restituisce i risultati di **tutte** le regole che corrispondono, come elenco nell'ordine in cui le regole compaiono nell'albero decisionale. A differenza del [criterio Primo](first-policy.md), non si ferma alla prima corrispondenza.

Usalo quando un documento può legittimamente qualificarsi per più risultati contemporaneamente, ad esempio quando vuoi raccogliere ogni gruppo applicabile e lasciare a un passaggio successivo la scelta di come usare l'elenco.

**Esempio:**

| Regola | Condizione           | Gruppo restituito |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Dato che il valore di input è **Total Amount = 2500**, la valutazione delle regole sarebbe:

* **Regola 1**: Total Amount <= 1000 (non corrisponde)
* **Regola 2**: Total Amount <= 2000 (non corrisponde)
* **Regola 3**: Total Amount <= 3000 (corrisponde)
* **Regola 4**: Total Amount <= 4000 (corrisponde)
* **Regola 5**: Total Amount <= 5000 (corrisponde)

Con **Ordine della regola**, tutte le regole corrispondenti vengono restituite nell'ordine in cui sono elencate:

* **Regola 3**: GROUP_3
* **Regola 4**: GROUP_4
* **Regola 5**: GROUP_5

**Risultato**: **GROUP_3**, **GROUP_4**, **GROUP_5**

Se nessuna regola corrisponde, non viene restituito alcun risultato.
