# Regelbeheer

Regelbeheer bepaalt wat DocBits doet wanneer een factuur niet overeenkomt met de bijbehorende inkooporder (PO): bijvoorbeeld wanneer hoeveelheid, eenheidsprijs, extra kosten of belasting afwijken. Een regelset beschrijft per soort afwijking of de factuurwaarden worden geaccepteerd, of in plaats daarvan de PO-waarden worden gebruikt, en hoe een resterend verschil in de export wordt doorgegeven (bijvoorbeeld als regelkosten of als debet-/creditnota).

Gebruik het wanneer u naar een ERP exporteert en uw proces een gedefinieerde afhandeling van PO-afwijkingen vereist. Regelsets worden bewerkt door beheerders, meestal samen met degene die verantwoordelijk is voor de mapping van de ERP-export.

## Waar vindt u het

**Settings** → **Document Processing** → **Lookup Master Data** → **Rule Management**. Als het item niet zichtbaar is, kan een beheerder onder **Settings** → **Module** controleren of de module Rule Management is ingeschakeld.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-nl.png" alt="Lijst van Rule Management met de knop New; namen van regelsets zijn afgeschermd"><figcaption><p>Lijst van Rule Management. Geconfigureerde namen zijn in dit voorbeeld afgeschermd.</p></figcaption></figure>

## De lijst met regelsets

| Kolom | Betekenis |
| --- | --- |
| **Name** | Naam van de regelset. Items met het label **default** zijn sjablonen die met DocBits worden meegeleverd. |
| **Description** | Korte samenvatting van wat de regelset afhandelt. |
| **Last Modified By** | Gebruiker die de regelset het laatst heeft gewijzigd. |
| **Last Modified At** | Tijdstip van de laatste wijziging. |
| **Actions** | Een regelset bewerken, dupliceren of verwijderen. |

Klik op **New** om een regelset aan te maken. Een nieuwe regelset begint met het standaardsjabloon wanneer dat beschikbaar is. Klik op een naam (of kies bewerken) om de editor te openen.

{% hint style="info" %}
**default**-sjablonen zijn alleen-lezen: u kunt er geen wijzigingen in opslaan en ze niet verwijderen. Om er een aan te passen, dupliceert u het. De kopie krijgt het achtervoegsel "(Copy)" en kan vrij worden bewerkt.
{% endhint %}

## De editor

<figure><img src="../../../../.gitbook/assets/s150-rule_detailed_editing-nl.png" alt="Regeleditor met de velden Name en Description, een rij Add Rule met een keuzelijst Section, de regeltabel met de kolommen Active, Name en Section en het TOML-bestand rechts"><figcaption><p>Regeleditor: de regels links, het onderliggende TOML-bestand rechts.</p></figcaption></figure>

* **Name** en **Description** identificeren de regelset in de lijst.
* **Add Rule**: voer een regelnaam in, kies de **Section** waarop de regel van toepassing is (**Cost Lines**, **Tax Lines**, **Position Lines**, **Line Charges** of **Header Charges**) en klik op **Add Rule**.
* De regeltabel toont elke regel met de schakelaar **Active**, de **Name** en de **Section**. Regels die niet actief zijn, worden niet toegepast.
* Het paneel **TOML-File** toont de volledige configuratie van de regelset als tekst. Regels die u toevoegt, worden erin geschreven; gevorderde gebruikers kunnen het bestand rechtstreeks bewerken.
* **Save** slaat de regelset op.
* **Test Export Json** opent een testpaneel: voer een **Document id** in en klik op **Test** om het exportresultaat voor dat document met de huidige regelset te zien.

Test met een document dat de afwijking vertegenwoordigt die u configureert voordat u in productie op een gewijzigde regelset vertrouwt.

## Hoe regels zijn opgebouwd

Elke regel bestaat uit voorwaarden en acties.

* **Voorwaarden** vergelijken de factuurwaarde met de verwachte PO-waarde met een operator (gelijk aan, groter dan, groter dan of gelijk aan, kleiner dan, kleiner dan of gelijk aan, binnen tolerantie, buiten tolerantie) en een goedkeuringsstatus (**approved**, **rejected** of **any**).
* **Acties** geven aan wat er gebeurt wanneer aan de voorwaarden is voldaan: de ontvangstregel, kostenregel, headerkosten, regelkosten of belastingregel gebruiken, of de overeenkomstige debetnota- of creditnotaregel aanmaken (ontvangstregel, kostenregel, headerkosten, regelkosten; bij een creditnota ook de belastingregel).

Het TOML-bestand bevat ook een metadatablok (versie, revisie, auteur, beschrijving, aanmaak- en wijzigingstijd) en een exportconfiguratie die DocBits-velden koppelt aan de velden van de export (header, belastingregels, orderheaderkosten, ontvangstregels, orderregelkosten, kostenregels, debetnota en creditnota). Wijzig de exportconfiguratie alleen samen met de mensen die de ERP-export beheren.

## Voorbeelden

De [TransactionConfig Pro Template](transactionconfig-pro-template/README.md) doorloopt 18 illustratieve gevallen (hoeveelheid, eenheidsprijs, kosten en belasting, telkens binnen of buiten tolerantie, goedgekeurd of afgewezen) met uitgewerkte cijfers.

## Risico's

* Regelsets beïnvloeden de resultaten van PO-matching en wat naar het ERP wordt geëxporteerd. Een onjuiste regel kan leiden tot verkeerde bedragen of documenten in het doelsysteem.
* Of een verschil een debetnota, creditnota, regelkosten of niets wordt, hangt af van de regelset en de exportmapping. Bevestig de beoogde boekhoudkundige verwerking met uw financiële afdeling.
* Het verwijderen van een regelset verwijdert haar configuratie. Dupliceer ze eerst als u ze mogelijk opnieuw nodig hebt.
