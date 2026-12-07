# Scripts maken en bewerken

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits-scripts uitgelegd: eigen logica automatiseren in uw documentworkflow
{% endembed %}

Maak een script wanneer u wilt dat DocBits uw eigen regel toepast op elk document van een documenttype. Scripts zijn in Python geschreven; de editor heeft geen taalkeuze. U hebt de module **Document Script** nodig (anders ontbreekt de link **Scripts**) en een beheerdersaccount (anders toont de editor een kaart **No access**). Deze pagina legt de editor uit en toont een eerste werkend voorbeeld. Scripts in- en uitschakelen, versies en uitvoeringsvolgorde komen aan bod in [Scripts activeren en beheren](script-activation-and-management.md).

## Een script aanmaken

1. Open **Instellingen → Documentverwerking → Documenttypen** en selecteer **Scripts** op de kaart van het documenttype.
2. Klik op **New**. De scripteditor opent.
3. Vul de velden boven in de editor in:

| Veld | Betekenis |
| --- | --- |
| **Name** | Een betekenisvolle naam die het doel van het script beschrijft. |
| **Document Type** | Het documenttype waarop het script van toepassing is. |
| **Sub Document Type** | Optioneel. Beperkt het script tot een subdocumenttype. |
| **Trigger On** | Wanneer het script draait, bijvoorbeeld **After Extraction** of **Before Validation**. Zie de lijst in [Script](README.md). |
| **Execution order** | Een geheel getal vanaf 0. Bij scripts met **dezelfde trigger** draaien lagere nummers eerst; scripts met verschillende triggers draaien in de volgorde van de verwerkingsstappen en **All** draait als laatste. |

4. Schrijf de code. Elk script ontvangt het document als `document_data`; de beschikbare functies staan beschreven onder [Scripting in DocBits](scripting-in-docbits/README.md). Een nieuw script begint met een sjabloon. De werkbalk van de editor biedt **Format**, **Undo Unsaved Changes**, **Save**, de AI-chat ([AI-assistent in de scripteditor](script-ai-assistant.md)) en **Show Version History**.
5. Klik op **Save**.

<figure><img src="../../../../../.gitbook/assets/s150-bildschirmfoto-2024-05-08-um-09-43-37-nl.png" alt="Editor voor een nieuw script met het meegeleverde startsjabloon"><figcaption><p>Editor voor een nieuw script met het meegeleverde startsjabloon.</p></figcaption></figure>

## Een eerste voorbeeld

Dit script zet valutasymbolen en -woorden om naar ISO-codes. Stel **Trigger On** in op **After Extraction** en het documenttype op **Invoice**.

```python
currency_map = {
    "€": "EUR",
    "EURO": "EUR",
    "$": "USD",
    "£": "GBP"
}
currency_value = get_field_value(document_data, "currency", None)
if currency_value:
    currency_value = currency_value.upper()
    if currency_value in currency_map:
        currency_value = currency_map[currency_value]
    set_field_value(document_data, "currency", currency_value)
```

Meer voorbeelden staan bij de [voorbeeldscripts](scripting-in-docbits/sample-scripts/README.md).

## Voordat u op een script vertrouwt

Een actief script draait op elk nieuw document van het documenttype. Controleer na het opslaan de status **Active/Inactive**, test het script door representatieve documenten te verwerken (de editor heeft geen knop **Test**) en houd het inactief totdat het resultaat klopt. Zie [Scripts testen](testing-scripts.md).

Om een script te wijzigen dat al is gepubliceerd, maakt u een concept aan vanuit de versiegeschiedenis; zie [Scripts activeren en beheren](script-activation-and-management.md).
