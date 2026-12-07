---
description: "Supporto per documenti elettronici MEXICO CFDI 3.3 in DocBits"
---

# 🇲🇽 MEXICO CFDI 3.3

Usate questa pagina per i file CFDI messicani della versione 3.3. Questa versione è stata sostituita dal [CFDI 4.0](mexico-cfdi-4-0.md); la incontrerete soprattutto nelle fatture storiche.

{% hint style="info" %}
Verificate lo spazio dei nomi, la versione e l’attributo `TipoDeComprobante` del file per capire quale tipo di documento e quale versione avete. Una nota di credito non viene riconosciuta solo da un importo negativo. La lettura di un file non invia nulla al SAT e un file letto correttamente non dimostra che il SAT lo abbia accettato.
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Messico |
| **Tipi di documento** | Fattura, nota di credito, ricevuta di pagamento |
| **Formato** | XML |
| **Standard** | CFDI 3.3 (Comprobante Fiscal Digital por Internet) |

CFDI 3.3 è la generazione precedente dello standard messicano di ricevuta fiscale digitale emesso dal SAT (Servicio de Administración Tributaria). Sebbene sia stato sostituito da CFDI 4.0, molte fatture storiche utilizzano ancora questa versione. Include l'UUID (folio fiscal), gli identificativi RFC e i calcoli delle imposte IEPS/IVA.

## Come lo gestisce DocBits

DocBits dispone di una voce di formato dedicata a questo standard (etichetta esatta: `MEXICO CFDI 3.3`). Per le fatture sono disponibili classificazione, trasformazione, anteprima e percorsi di estrazione. I componenti di configurazione esatti sono elencati nella [guida Messico](mexico.md). Potete verificare o sostituire la mappatura in **Impostazioni → Elaborazione Documenti → Tipi di documento → E-Doc**; le impostazioni della vostra organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* Note di credito: nell’elenco delle regole questo formato non ha una voce separata per le note di credito. Una trasformazione può classificare una nota di credito tramite la mappatura delle fatture: provate quindi una nota di credito rappresentativa prima di fare affidamento su di essa.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/mexico-cfdi-3-3-preview.png" alt="Anteprima di una fattura Mexico CFDI 3.3 in DocBits"><figcaption><p>Anteprima predefinita DocBits per una fattura Mexico CFDI 3.3</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Messico](mexico.md)
