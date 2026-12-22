# Export niet gematchte PO-regels

Standaard worden alleen inkooporderregels geëxporteerd die zijn gematcht met een regel van het document. Schakel **Export Not Matched PO Lines** in wanneer de export **alle** regels van de inkooporder moet bevatten, ook regels die de leverancier niet heeft bevestigd of gefactureerd. De optie maakt geen extra matches aan. Als u hem inschakelt, worden niet-gematchte regels ook naar de Infor ERP / SAP-export gestuurd; controleer daarom het ontvangende proces voordat u hem activeert.

## Waar te vinden

Ga naar **Instellingen → Documentverwerking → Documenttypen**, selecteer het tandwielpictogram (**Meer Instellingen**) op de kaart van het documenttype, open de sectie **Inkooporder** en schakel **Export Not Matched PO Lines** in.

<figure><img src="../../../../../../.gitbook/assets/image (39).png" alt="De instelling Export not matched PO lines als schakelaar in de uit-stand, met een pijl die ernaar wijst"><figcaption><p>De schakelaar <strong>Export Not Matched PO Lines</strong> (uitgeschakeld weergegeven).</p></figcaption></figure>

## Hoe het werkt

* **Wanneer uitgeschakeld**, worden alleen inkooporderregels geëxporteerd die zijn gematcht met een regel van het document.
* **Wanneer ingeschakeld**, worden alle inkooporderregels geëxporteerd, ook als ze niet zijn gematcht.

## Voorbeeld

Een inkooporder heeft drie regels, maar de leverancier stuurt een orderbevestiging met slechts één regel en u matcht die regel met een inkooporderregel. De overige twee inkooporderregels zijn:

* **uitgesloten van de export** als de instelling is uitgeschakeld,
* **opgenomen in de export** als de instelling is ingeschakeld.

<figure><picture><source srcset="../../../../../../.gitbook/assets/intro-process-03-po-export-nl-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../../.gitbook/assets/intro-process-03-po-export-nl-light-20261029.png" alt="Begrijp het exportbereik met drie inkooporderregels"></picture><figcaption><p>Het exportbereik met drie inkooporderregels, waarvan er één is gematcht.</p></figcaption></figure>

**Gerelateerde handleidingen** · [Regels voor het matchen van inkooporders](purchase-order-matching-rules.md) · [Referentie voor toleranties en PO-vergelijkingen vastleggen](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
