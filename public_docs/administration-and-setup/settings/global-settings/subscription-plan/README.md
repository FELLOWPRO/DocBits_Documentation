# Abonnement

<figure><img src="../../../../.gitbook/assets/subscriptions_overview.png" alt="Abonnement"><figcaption><p>Pagina Abonnement</p></figcaption></figure>

De pagina **Subscription Plan** biedt beheerders een volledig overzicht van het DocBits-abonnement op één plek: het abonnement zelf, de voor uw organisatie ingeschakelde app- en functie-abonnementen en uw tokengebruik. Open de pagina via **Settings → Organization & Access → Subscription Plan**.

> **Toegang:** De pagina is alleen beschikbaar voor beheerders.

De pagina heeft vier inklapbare secties. **Feature Subscriptions** en **Usage analytics** zijn open wanneer u de pagina opent; **Subscription Plan** en **Subscription Usage** zijn standaard ingeklapt. Twee secties tonen verbruik: **Usage analytics** vergelijkt uw verbruik met de inbegrepen hoeveelheid en waarschuwt u voordat die op is, en **Subscription Usage** toont het verbruik per periode in detail.

## Subscription Plan

Deze sectie is standaard ingeklapt. Ze toont één kaart per kernabonnement. De kop van de kaart is de planaam van het abonnement (bijvoorbeeld **DocBits**) met het aantal resterende dagen en de begin- en einddatum. Zonder abonnement staat op de kaart **No Subscription**. Daaronder staan drie kaarten met live cijfers voor uw organisatie, elk met een rij **Count**:

| Kaart | Beschrijving |
| ----- | ------------ |
| **Users** | Het aantal gebruikers in uw organisatie. |
| **Sub Organization** | Het aantal suborganisaties. |
| **Suppliers** | Het aantal leveranciers (leveranciersorganisaties die voor u zijn vrijgegeven). |

## Feature Subscriptions

<figure><img src="../../../../.gitbook/assets/subscriptions_feature_subscriptions.png" alt="Functie-abonnementen"><figcaption></figcaption></figure>

Deze sectie is standaard open. Ze toont een vaste set van 11 DocBits-apps en -functies en laat zien of elk ervan voor uw organisatie is afgenomen: AI Workforce, Operator, DocFlow, DocFlow Advanced, AI Search, AI Warehouse, BOD Ingestion, Integration 3rd Party, Supplier Portal, SQL BI Connector en DocScan.

| Kolom | Beschrijving |
| ----- | ------------ |
| **App** | De DocBits-app of -functie. |
| **Subscription** | Het afgenomen abonnement voor die app, of **Not subscribed**. |
| **Status** | Zie de statustabel hieronder. |
| **Start Date / End Date** | De abonnementsperiode (twee kolommen). |
| **Days Left** | Resterende dagen tot de einddatum. |
| **Actions** | Rijmenu (drie puntjes). De items hangen af van de status van de app, zie hieronder. |

| Status | Betekenis |
| ------ | --------- |
| **Active** | Het abonnement loopt en wordt automatisch verlengd. |
| **Cancelling** | Het abonnement is nog actief, maar de automatische verlenging is uitgeschakeld, dus het eindigt op de einddatum. |
| **Expired** | Het abonnement is niet meer actief. |
| **None** | De app is nooit afgenomen. |

### Acties per app

| Actie | Getoond wanneer | Wat het doet |
|---|---|---|
| **Subscribe** | De status is **None** of **Expired** | Opent het venster **Choose your plan**. |
| **Manage** | De status is **Active** | Opent hetzelfde venster om het plan van deze app te wijzigen. |
| **Resume subscription** | De status is **Cancelling** | Activeert het abonnement direct opnieuw, zodat het doorloopt in plaats van te eindigen. |
| **Change contract start** | De app heeft een abonnement, en alleen voor DocBits-globale beheerders | Wijzigt de datum vanaf welke resterende tokens per contractjaar worden geteld. |

Het venster **Choose your plan** toont één kaart per beschikbaar plan met de naam en looptijd in dagen. Een badge markeert het plan dat momenteel **Active** is en het plan dat **Recommended** is. Gebruik **Cancel** om te sluiten zonder wijzigingen.

> **Waarschuwing:** **Confirm** in dit venster maakt of wijzigt een echt abonnement voor uw organisatie. Gebruik het niet om de pagina te verkennen.

Een opzeggend abonnement blijft actief tot de einddatum. Controleer de einddatum voordat u een app opzegt waarvan uw processen afhankelijk zijn.

## Usage analytics

<figure><img src="../../../../.gitbook/assets/subscriptions_usage_analytics.png" alt="Gebruiksanalyse"><figcaption><p>Kaart Usage analytics</p></figcaption></figure>

Deze sectie is standaard open. Ze toont hoeveel van de inbegrepen tokenhoeveelheid uw afgenomen apps in de huidige factureringsperiode hebben gebruikt. De kopregel noemt die periode, bijvoorbeeld `Current billing period: Jan 1, 2026 – Dec 31, 2026`. De periode is uw contractjaar: ze loopt van de ene verjaardag van het begin van het abonnement tot de volgende, dus ze is alleen een kalenderjaar als het contract op 1 januari begint. Alleen de eigen abonnementen van uw organisatie die niet zijn verlopen, worden meegerekend.

Elke app met een tokenhoeveelheid heeft één rij:

| Element | Beschrijving |
| ------- | ------------ |
| **App** en plan | De app en het abonnement waartoe de tokenhoeveelheid behoort (bijv. AI Workforce, DocNet). |
| Voortgangsbalk | Aandeel van de inbegrepen tokens dat al is gebruikt. |
| Gebruikstekst | Gebruikte tokens van de inbegrepen hoeveelheid, met het percentage, bijv. `5,040,000 of 12,000,000 tokens used (42%)`. |
| Status | **Within limit**, **Approaching limit** vanaf 80% van de inbegrepen hoeveelheid, of **Over limit** vanaf 100%. |

Wanneer een rij over de limiet gaat, voegt ze de regel **Over the included amount by N tokens** toe. Is het gebruik voor een abonnement nog niet berekend, dan staat in de rij **Usage is not available yet for this subscription**, en als het laden mislukt toont de kaart **Usage data could not be loaded. Please try again later.** De voetnoot van de kaart vermeldt de drempels: waarschuwing vanaf 80% van de inbegrepen hoeveelheid, over de limiet vanaf 100%.

De pagina rapporteert alleen de status. Deze documentatie doet geen uitspraak over wat er met de verwerking gebeurt zodra een limiet wordt overschreden; vraag uw DocBits-contactpersoon of het contract gevolgen definieert.

### Gebruik over de laatste zes maanden

De grafiek onder de rijen toont het maandelijkse tokenverbruik van één app, voor de huidige maand en de vijf maanden daarvoor. Kies de app in de lijst **App** boven de grafiek.

Als geen enkel abonnement een tokenhoeveelheid heeft, toont de kaart **No active subscription with a token allowance** en toont de grafiek **No usage recorded in the last six months**.

## Subscription Usage

De sectie **Subscription Usage** (ondertitel: Monitor your token and workflow usage) is standaard ingeklapt. Open haar om te zien wat uw organisatie in een periode heeft verbruikt.

| Kolom | Beschrijving |
| --- | --- |
| **Type** | De gebruikscategorie. **Document** staat altijd in de lijst. **Workflow**, **Advanced Workflow** en **DocNet** staan er alleen in wanneer de betreffende functie voor uw organisatie is ingeschakeld. |
| **From / To** | De periode waarvoor het gebruik wordt gerapporteerd. |
| **Tokens Used** | In de periode verbruikte tokens. |
| **Remaining tokens** | Het resterende tegoed van uw actieve abonnement. Deze waarde hangt niet af van de geselecteerde periode en kan negatief zijn wanneer meer tokens zijn gebruikt dan inbegrepen waren. |

Standaard dekt de tabel de huidige kalendermaand. Gebruik **Select** om een kalender te openen en een ander bereik te kiezen, en bevestig met **OK** (of sluit met **Close**). Als u één dag selecteert, wordt alleen die dag gerapporteerd. Om te sorteren klikt u op het kleine pijltje omhoog of omlaag naast het label van **Type**, **From**, **To** of **Remaining tokens**; klikken op het label zelf sorteert niet.

**Gerelateerde handleidingen** · [Algemene instellingen](../README.md)
