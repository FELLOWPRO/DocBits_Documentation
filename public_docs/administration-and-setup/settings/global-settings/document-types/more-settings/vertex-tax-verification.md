# Vertex belastingverificatie

De Vertex belastingverificatie vergelijkt de belasting die een leverancier op een factuur in rekening heeft gebracht met de belasting die Vertex voor dezelfde regels berekent. DocBits vraagt Vertex om de berekening, toont beide bedragen aan de gebruiker en stopt het document wanneer de belasting van de verkoper te hoog is.

## Hoe het werkt

1. Het document bereikt het triggerpunt. Je kiest het in de module-instellingen: **Vóór export** (standaard) of **Voor goedkeuring**.
2. DocBits stuurt de factuurregels naar Vertex en ontvangt de berekende belasting.
3. DocBits schrijft het resultaat terug naar het document: het **Vertex belastingbedrag** en het **Vertex-belastingtarief** per regel, en de totalen in de kop **Verkopersbelasting** (de belasting die op de factuur in rekening is gebracht), **Vertex-belasting**, het subtotaal en de **Variantie**.
4. DocBits vergelijkt de belasting van de verkoper met de Vertex-belasting:

| Situatie | Resultaat |
| -------- | --------- |
| De belasting van de verkoper is hoger dan de Vertex-belasting met **meer dan de variantiedrempel** | Het document wordt afgewezen. De status wordt **Vertex-belasting afgewezen**. |
| De belasting van de verkoper is hoger, maar **binnen de drempel** | Het document wordt geaccepteerd. |
| De belasting van de verkoper is gelijk aan de Vertex-belasting | Het document wordt geaccepteerd. |
| De belasting van de verkoper is **lager** dan de Vertex-belasting | Het document wordt geaccepteerd en het ontbrekende bedrag wordt toegerekend. |

Het resultaatbericht noemt de bedragen, bijvoorbeeld: *Rejected: vendor tax $380.00 exceeds Vertex calculated tax $140.00 by $240.00 (171.4%), above configured threshold of $25.00.*

Gebruikers openen het resultaat via het Vertex-pictogram in de dashboardrij van het document. Het scherm **Vertex belastingverificatie** toont een banner (**Verificatie mislukt** met het bericht, of **Verificatie succesvol**), de velden van de lay-out die je hebt ontworpen en de Vertex-tabellen met de belasting per regel.

Het scherm verwerkt ook de twee lay-outknoppen waarmee het document verdergaat of terugkeert:

* Een knop **Approve** start de normale vrijgave: het document gaat naar goedkeuring als goedkeuring voor het documenttype is ingeschakeld, anders wordt het geëxporteerd.
* Een knop **Restart workflow** stuurt het document terug naar validatie. Openstaande goedkeuringstaken voor het document worden afgewezen en het validatiescherm voor velden opent, zodat een gebruiker de factuur kan corrigeren voordat ze opnieuw wordt gecontroleerd.

Welke van de twee knoppen een gebruiker ziet, hangt af van de lay-out die je voor het documenttype hebt ontworpen.

{% hint style="info" %}
De verificatie wordt alleen uitgevoerd voor documenttypen die een exportconfiguratie van het type **Vertex** hebben. Zonder deze configuratie gaat het document verder zonder verificatie.
{% endhint %}

## De integratie instellen

Open **Settings** → **Third-party integrations** → **Vertex Tax** (zijbalkgroep **System & Administration**). Je kunt ook op **Open Vertex Tax** klikken op de kaart **Vertex Tax Integration** onder **Instellingen** → **Module** → **Bestellen & Financiering**; die kaart toont alleen deze verwijzing en bevat zelf geen instellingen.

1. Schakel **Vertex Tax Integration** in. De functie vereist het Vertex-belastingabonnement.
2. Voer de **Base URL** van je Vertex-tokenendpoint, je **Client ID** en je **Client Secret** in.
3. Klik op **Test connection** en daarna op **Save**.
4. Stel de tolerantie en de trigger in:
   * **Variance Type:** **Fixed Amount** of **Percent**.
   * **Variance Threshold:** De afwijking die nog wordt geaccepteerd. De standaard is een vast bedrag van 25. In de percentagemodus voer je de waarde in als decimaal getal, bijvoorbeeld 0,05 voor 5 %.
   * **Variance Mode:** Bepaalt welke afwijkingen kunnen worden afgewezen. De standaard wijst alleen een belasting van de verkoper af die **hoger** is dan de Vertex-belasting (te veel in rekening gebracht); een lagere belasting van de verkoper wordt geaccepteerd en het ontbrekende bedrag wordt toegerekend. Het alternatief, **Reject over- and under-charges**, past de drempel in beide richtingen toe, zodat ook een te lage belasting van de verkoper wordt afgewezen. Kies dit alleen als je belastingteam ook te lage bedragen wil opsporen.
   * **Verification trigger:** **Before Export** of **Before Approval**. Bij **Before Approval** wordt de controle uitgevoerd terwijl het document wordt verwerkt, voordat het naar goedkeuring gaat. Als de controle zelf mislukt, krijgt het document de status **Exportfout**.

Voeg daarna een exportconfiguratie van het type **Vertex** toe voor het documenttype (**Instellingen** → **Exporteren**). Deze gebruikt een TOML-mappingbestand.

<figure><img src="../../../../../.gitbook/assets/vertex-third-party-integration-20261207-nl.png" alt="De pagina Integraties met externe partijen met de kaart Vertex-belasting met status en hostnaam, en de kaart Integratie toevoegen. De hostnaam is een plaatsvervanger."><figcaption><p>De verbinding met Vertex staat onder <strong>Instellingen → Integraties met externe partijen</strong> (de hostnaam is een plaatsvervanger).</p></figcaption></figure>

## Het verificatieformulier ontwerpen

De velden die gebruikers op het verificatiescherm zien, worden per documenttype ontworpen.

1. Open **Instellingen** → **Documentverwerking** → **Documenttypen**, selecteer het documenttype en klik op het tandwielpictogram (**Meer instellingen**).
2. Open de kaart **Vertex belastingverificatie** en klik op **Ontwerp Vertex Belastingverificatie**.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-vertex-tax-verification-nl.png" alt="De kaart Vertex belastingverificatie in de documenttype-instellingen"><figcaption><p>De kaart Vertex belastingverificatie.</p></figcaption></figure>

De Lay-outbouwer opent met het lay-outtype **Vertex belastingverificatie**. Sleep groepen en velden naar het formulier, bijvoorbeeld **Factuurgegevens** met factuurnummer, datum en leveringsdatum. Het **Paneel met hoekpuntentabellen** toont de belastingvergelijking en de factuurregels met de Vertex-belasting per regel. Het maakt deel uit van de lay-out.

<figure><img src="../../../../../.gitbook/assets/vertex-layout-builder-nl.png" alt="De Lay-outbouwer voor de lay-out Vertex belastingverificatie met een groep en het Paneel met hoekpuntentabellen"><figcaption><p>Een lay-out voor Vertex belastingverificatie met de groep Factuurgegevens en het Paneel met hoekpuntentabellen.</p></figcaption></figure>

Voor hoe de Lay-outbouwer werkt zie de [Layout Manager](../layout-manager/README.md).
