# Le dodici domande della procedura guidata

In **Configurazione della convalida**, scegli **Modifica risposte** e poi **Personalizzato**. La procedura parte dal profilo B2B nazionale. Le domande seguenti riassumono le opzioni.

[Configurazione della validazione e versioni accettate](validation-setup.md)

## Formati accettati

| Domanda | Effetto della scelta |
| --- | --- |
| 1. Quali versioni di XRechnung accetti? | Seleziona le versioni usate dai fornitori. Una versione esclusa interrompe la convalida prima della verifica dello schema. |
| 2. Quali profili accetti? | MINIMUM e BASIC WL non includono le righe della fattura. Verifica se il tuo ERP le richiede. |
| 3. Ammetti anche PDF/A-1 e PDF/A-2? | DocBits si aspetta PDF/A-3. Se ammetti le versioni precedenti, `PDFA-NOT-A3` diventa un avviso e il controllo del file XML prosegue. |

## Dati bancari

| Domanda | Effetto della scelta |
| --- | --- |
| 4. Accetti fatture senza IBAN? | L’assenza di alcuni dati di pagamento (`BR-50`) genera un avviso. Se l’IBAN è presente, DocBits ne verifica le cifre di controllo. |
| 5. Accetti solo IBAN tedeschi? | Con questo vincolo, un prefisso diverso da DE genera un errore. |
| 6. Il BIC è obbligatorio per i bonifici? | Se è obbligatorio, un BIC assente o errato genera un errore. Se è facoltativo, un formato errato genera un avviso. |

## IVA e arrotondamenti

| Domanda | Effetto della scelta |
| --- | --- |
| 7. Accetti l’inversione contabile? | Se rispondi no, la categoria IVA `AE` genera un errore. |
| 8. Accetti le cessioni intracomunitarie? | Se rispondi no, la categoria `K` genera un errore. DocBits associa il codice ERP al momento dell’esportazione. |
| 9. Quale arrotondamento ammetti? | Con 0,00 € valgono le regole standard. Con 0,01 € o 0,05 € DocBits applica la tolleranza ai totali che può ricalcolare per IVA, importo lordo e saldo da pagare. |

Se il totale calcolato è 119,00 € e la tolleranza è 0,01 €, 119,01 € rientra nel limite. A 119,02 € compare `VAL-AMOUNT-SUM-MISMATCH`. Le regole `BR-CO-14`, `BR-CO-15` e `BR-CO-16` diventano avvisi solo per i totali che DocBits può ricalcolare.

[Associare categorie IVA delle fatture elettroniche ai codici ERP](../tax-code-mapping.md)

## Riferimento e gestione degli errori

| Domanda | Effetto della scelta |
| --- | --- |
| 10. Quando richiedi il riferimento dell’acquirente (BT-10)? | Se è facoltativo, `BR-DE-15` diventa un avviso. Per impostazione predefinita è obbligatorio per XRechnung. Puoi richiederlo per tutti i formati controllati. Gli enti pubblici tedeschi usano spesso la Leitweg-ID. |
| 11. Cosa succede in caso di errore? | Il rifiuto attiva il blocco. Se prosegui, il rapporto conserva gli errori. La sola registrazione li converte in avvisi salvo quando il controllo si interrompe. In questa modalità DocBits non blocca la fattura e non avvisa il fornitore. |
| 12. Vuoi avvisare il fornitore? | Verifica questa opzione anche se il blocco è disattivato. In **Azioni** scegli l’agente che gestisce ogni segnalazione. |

La procedura guidata conserva i livelli di gravità modificati a mano. Prima di salvare, verifica versioni, profili, blocco e notifiche. I rapporti già salvati restano invariati.

[Gravità delle regole](validation-rule-severities.md) · [Instradamento delle notifiche](../notification-routing.md)
