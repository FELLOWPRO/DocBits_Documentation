# Dashboard

## Overzicht

Met de dashboardinstellingen bepalen beheerders hoe het DocBits-dashboard zich gedraagt voor de organisatie: wanneer filters worden gewist, wie documenten mag toewijzen of opnieuw mag starten, welke statusfilters worden aangeboden en hoe lang geleverde bestellingen zichtbaar blijven. Wijzigingen gelden voor alle gebruikers van de organisatie; stem ze dus af met de mensen die dagelijks met het dashboard werken.

<figure><img src="../../../../.gitbook/assets/dbdc-121-dashboard-general-history-action-en-20261101.png" alt="Algemene dashboardbesturing voor het resetten van filters, automatisch vernieuwen en dashboardexport, gevolgd door actiemachtigingen en documentbesturing"><figcaption><p>De secties Algemeen en Actie van de dashboardinstellingen (Engelstalige interface).</p></figcaption></figure>

## Toegang tot de Dashboard Instellingen

Om toegang te krijgen tot de dashboardinstellingen, navigeer naar:\
**Instellingen → Systeem & Beheer → Dashboard**

Klap een sectie uit om de bijbehorende instellingen te bekijken. Instellingen worden opgeslagen zodra u een schakelaar, selectie of getalwaarde wijzigt; **Toepassen** slaat de aangepaste statusselectie op.

## **Algemeen**

* **Filters resetten**: Drie schakelaars (**Na het uploaden van het document**, **Na het opnieuw opstarten van het document**, **Na het exporteren van het document**) bepalen wanneer de filters die een gebruiker op het dashboard heeft ingesteld worden gewist. Alle drie staan standaard uit, zodat filters blijven staan zoals de gebruiker ze heeft achtergelaten. Schakel er een in als gebruikers na die stap weer de volledige lijst moeten zien.
* **Dashboardgegevens**:
  * **Dashboard automatisch vernieuwen bij documentupdates**: Een schakelaar die bepaalt of het dashboard zijn gegevens automatisch opnieuw laadt wanneer documenten worden bijgewerkt. Als deze is ingeschakeld, worden wijzigingen aan documenten, bijvoorbeeld een statuswijziging door een andere gebruiker, automatisch overgenomen, zodat de lijst altijd de actuele toestand toont zonder handmatig vernieuwen.
  * **Dashboardgegevens exporteren**: Deze functie voegt een nieuwe knop **Exporteren** toe aan de dashboardwerkbalk, waarmee u de huidige dashboardweergave kunt exporteren als **.csv**- of **.xlsx**-bestand. Zie [Dashboardgegevens exporteren](../../document-processing/module/export-dashboard-data.md) voor een stapsgewijze handleiding.

## **Exportgeschiedenis**

In de **Exportgeschiedenis** ziet u een tabel met alle eerdere exports, samen met belangrijke informatie over elk verzoek.

<figure><img src="../../../../.gitbook/assets/core-6845-export-history-compact-nl.png" alt="Tabel Exportgeschiedenis met filterchips op één regel"><figcaption><p>Rijen van de Exportgeschiedenis met filterchips en +N-tellers voor extra filters. Ontvangeradressen zijn verborgen.</p></figcaption></figure>

De volgende details zijn inbegrepen:

* **E-mail**: Het ontvangersadres dat voor de export is vastgelegd.
* **Status**: De huidige status van de export (In afwachting, Voltooid of Mislukt).
* **Aangevraagd op**: De datum en tijd waarop de export is gestart.
* **Voltooid op**: De datum en tijd waarop de export is voltooid.
* **Formaat**: Het bestandsformaat dat is gebruikt voor de export (CSV, XLSX).
* **Gebruikte filters**: Maximaal drie actieve filters verschijnen als chips op één regel. Zijn er meer filters toegepast, dan toont een **+N**-chip hoeveel extra er zijn. Wijs de filtercel aan om de volledige lijst in een tooltip te zien. Filters met de waarde **None** worden niet weergegeven.

{% hint style="info" %}
Om dashboardgegevens te exporteren, moet de optie **Dashboardgegevens exporteren** in de sectie [Algemeen](./#algemeen) actief zijn.
{% endhint %}

## **Actie**

* **Toewijzen aan**: Bepaalt wie documenten mag toewijzen. De standaardwaarde is **Alleen voor Admin**.
  * **Alleen voor Admin**: Alleen admin-gebruikers kunnen documenten toewijzen, ongeacht de machtigingen die aan niet-admin gebruikers zijn verleend.
  * **Alle gebruikers**: Alle gebruikers die de nodige [machtigingen](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md) hebben gekregen, kunnen documenten toewijzen.
* **Opnieuw starten**: Bepaalt wie documenten opnieuw mag starten. De standaardwaarde is **Alleen Admin en Toegewezen**.
  * **Alleen voor Admin**: Alleen gebruikers met Admin-rechten kunnen documenten opnieuw starten, ongeacht de machtigingen die aan niet-admin gebruikers zijn verleend.
  * **Alleen Admin en Toegewezen**: Alleen gebruikers met Admin-rechten en de toegewezen gebruiker kunnen het document opnieuw starten.
  * **Alle gebruikers**: Alle gebruikers die de nodige [machtigingen](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md) hebben gekregen, kunnen documenten opnieuw starten.
  * Wat een herstart verwijdert en wanneer de optie wordt aangeboden, staat beschreven in [Rijacties](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md#opnieuw-starten).

* **In afwachting van invoertoegang (dagen)**: stelt in hoeveel dagen iemand die in het activiteitenlogboek om invoer is gevraagd het document alleen-lezen kan openen; daarna werkt de link niet meer. De standaardwaarde is 14 dagen en de toegang eindigt ook zodra het document verdergaat. Zie [Pending Input](../../../../end-user-and-partner-section/end-user-section/pending-input.md).
* **Terug naar validatie (geëxporteerde documenten)**: Een schakelaar waarmee geëxporteerde documenten naar de validatie kunnen worden teruggestuurd, bijvoorbeeld om na de export een waarde te corrigeren. Standaard staat deze uit.
* **Voltooide documenten vergrendelen**: De helptekst legt uit dat voltooide documenten, zodra ze vergrendeld zijn, alleen nog kunnen worden gearchiveerd of op een foutstatus kunnen worden gezet. Workflows die na de export moeten doorgaan, gebruiken de status **Geëxporteerd**.
* **Keep failed exports as error until repeated**: Houdt voor een inactieve exportconfiguratie die door een workflow is gestart de **exportfout** vast totdat die configuratie weer met succes exporteert. Alleen de export opnieuw starten wist de fout niet, zoals de helptekst van de instelling uitlegt.

## **Filters**

**Statusfilterstijl** bepaalt welke statusfilters het dashboard aanbiedt: **Alle**, **Static** (een kortere, vooraf gedefinieerde lijst) of **Aangepast** (de statussen die u kiest en met **Toepassen** opslaat). De stappen worden beschreven op [Statusfilter van het dashboard](status-filter.md).

<figure><img src="../../../../.gitbook/assets/dbdc-121-dashboard-filters-advance-shipment-en-20261101.png" alt="Dashboardfilters met de stijl Aangepast, statusselectie en Toepassen, gevolgd door Inzicht in geleverde bestellingen"><figcaption><p>De sectie Filters en de instelling voor het Dashboard voor geavanceerde verzending (Engelstalige interface).</p></figcaption></figure>

## Dashboard voor geavanceerde verzending

* **Inzicht in geleverde bestellingen**: Het aantal dagen dat geleverde bestellingen zichtbaar blijven op het dashboard voor geavanceerde verzending. Voer een geheel aantal dagen in. Deze instelling is alleen van belang als uw organisatie het dashboard voor geavanceerde verzending gebruikt.
