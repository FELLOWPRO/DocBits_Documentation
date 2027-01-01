# Instellingen

[Inrichting en acceptatie](../../practice/implementation.md) · [Factuurautomatiseringstest met DocBits](../../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md)

[Infor LN](../../practice/erp-ln.md) · [Infor M3](../../practice/erp-m3.md) · [Infor CSD](../../practice/erp-csd.md) · [SAP](../../practice/erp-sap.md)

Controleer dagelijks openstaande imports en exports. Groepeer fouten wekelijks per bron en regel. Controleer maandelijks groepsrechten en vervanging. Noteer bij elke wijziging de organisatie, de oude waarde en het verwachte effect.

[Wat wilt u doen in DocBits?](../../practice/README.md) · [Instellingenassistent](settings-assistant/README.md) · [50 praktijkvoorbeelden per taak](../../practice/50-cases.md)

Hulp nodig bij een instelling? Vraag het de [Settings Assistant](settings-assistant/README.md).

## Videotutorial: Instellingenoverzicht en modules

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/nl.mp4" %}
Instellingenoverzicht en modules in DocBits
{% endembed %}

De video toont de vijf groepen van het Instellingenoverzicht, de zoekfunctie en snelkoppelingen en wat de drie modulepagina's regelen.

<figure><img src="../../.gitbook/assets/site-extra-settings-overview-nl.png" alt="Instellingenoverzicht met de vijf groepen, het zoekveld en de snelkoppelingen"><figcaption><p>Het instellingenoverzicht met de vijf groepen en snelkoppelingen.</p></figcaption></figure>

**Settings** is waar beheerders DocBits voor hun organisatie configureren: wie erin mag werken, hoe documenten worden geïmporteerd, verwerkt en geëxporteerd, welke berichten worden verzonden en hoe DocBits verbinding maakt met andere systemen. Settings is bedoeld voor beheerders. Een wijziging werkt direct door op actieve documenten en andere gebruikers zodra ze is opgeslagen; probeer nieuwe configuraties daarom eerst uit in een testorganisatie.

## Waar begin ik?

| Ik wil... | Open Settings → | Pagina |
|---|---|---|
| De bedrijfsnaam, het adres of juridische identificatiegegevens wijzigen | Organization & Access → Company Information | [Company Information](global-settings/company-information/README.md) |
| Een gebruiker toevoegen of een rol wijzigen | Organization & Access → Users | [Users](global-settings/groups-users-and-permissions/users/README.md) |
| Beperken wie welke documenten ziet | Organization & Access → Groups and Permissions | [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md) |
| De app de kleuren van mijn bedrijf geven | Organization & Access → Appearance | [Appearance](appearance.md) |
| Een nieuw type document instellen (velden, tabellen, scripts) | Document Processing → Document Types | [Document Types](global-settings/document-types/README.md) |
| Documenten ontvangen via e-mail, FTP of upload | Document Processing → Import | [Import](document-processing/import/README.md) |
| Verwerkte documenten naar het ERP sturen | Document Processing → Export | [Export](document-processing/export/README.md) |
| Een API-sleutel krijgen of single sign-on instellen | System & Administration → Integration & SSO | [Integration](global-settings/integration/README.md) |
| Infor ION of Vertex Tax koppelen | Systeem & beheer → Integraties met externe partijen | [Integraties met externe partijen](third-party-integrations.md) |
| Wijzigen wie e-mailmeldingen ontvangt | Communication & Notifications → Email Notification | [Email Notification](global-settings/email-notification/README.md) |

Gebruik het zoekveld bovenaan het instellingenoverzicht om elke pagina op naam te vinden; de snelkoppelingen (Quick Links) springen naar de meest gebruikte pagina's.

## De vijf groepen

Het linkermenu en het overzicht groeperen de pagina's op doel. Sommige pagina's hebben subpagina's; Document Types bevat bijvoorbeeld Classification and Extraction en OCR Settings.

## 1. Organisatie & Toegang

Beheer het profiel van uw bedrijf en bepaal wie waartoe toegang heeft.

* **Company Information**: bedrijfsnaam, adres, btw-nummer en andere juridische identificatiegegevens. Zie [Company Information](global-settings/company-information/README.md).
* **Users**: gebruikersaccounts toevoegen, bewerken of deactiveren en rollen toewijzen (Admin, System Admin). Zie [Users](global-settings/groups-users-and-permissions/users/README.md).
* **Sub-Organizations**: suborganisaties maken en beheren voor opstellingen met meerdere entiteiten. Zie [Sub-Organizations](global-settings/groups-users-and-permissions/sub-organizations/README.md).
* **Groups and Permissions**: gebruikersgroepen definiëren en fijnmazige machtigingen per groep instellen. Zie [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md).
* **Subscription Plan**: uw abonnement, de apps die erbij horen en uw verbruik. Zie [Subscription Plan](global-settings/subscription-plan/README.md).
* **Infrastructure**: de DocBits-componenten en de regio waarin uw organisatie draait. Zie [Infrastructure](infrastructure.md).
* **Appearance**: de kleuren, hoekradius, dichtheid en het lettertype van de organisatie; de hele app volgt dit thema in lichte en donkere modus. Zie [Appearance](appearance.md).

## 2. Documentverwerking

Stel in hoe documenten worden geïmporteerd, verwerkt en geëxporteerd.

* **Documents Expiry**: regels voor het automatisch verwijderen van documenten (bijvoorbeeld verwijderen na 48 uur of 1 week). Zie [Documents Expiry](document-processing/documents-expiry.md).
* **Document Types**: de documenttypen die DocBits verwerkt (Invoices, Orders, Delivery Notes enzovoort) definiëren en configureren, inclusief velden, tabelkolommen en scripts. Zie [Document Types](global-settings/document-types/README.md).
  * **Classification and Extraction**: documentsplitsing, bedragnotatie, methoden voor tabelextractie, classificatieregels en AI-modellen. Zie [Classification and Extraction](document-processing/classification-and-extraction/README.md).
  * **OCR Settings**: kwaliteitsdrempels voor OCR, gebruik van E-Text, de AI-OCR-versie en het gedrag van tabelextractie. Zie [OCR Settings](document-processing/ocr-settings.md).
* **Import**: hoe documenten in DocBits komen, via e-mail (IMAP/Office 365), FTP of bestandsupload, inclusief bestandstypen en paginalimieten. Zie [Import](document-processing/import/README.md).
* **Lookup Master Data**: hoe geëxtraheerde gegevens worden gevalideerd tegen stamgegevens uit uw ERP-systeem (bijvoorbeeld leveranciersrekeningen en bestelorders). Zie [Master Data Lookup](document-processing/master-data-lookup.md).
  * **List of Values**: vooraf gedefinieerde waardelijsten voor dropdowns en gegevensvalidatie. Zie [List of Values](document-processing/list-of-values.md).
  * **Rule Management**: regels voor conflictoplossing bij het afstemmen van facturen op bestelorders, inclusief tolerantie-instellingen en goedkeuringsworkflows. Zie [Rule Manager](document-processing/rule-manager/README.md).
* **E-Documents**: validatieregels, meldingsroutering en btw-codetoewijzing voor elektronische facturen. Zie [E-Documents](document-processing/e-documents/README.md).
* **Export**: hoe en waarheen verwerkte documenten worden gestuurd, via Webhook, SFTP, SMB of de Infor-integraties (IDM, ION, M3). Infor ERP / SAP-doelen worden hier geconfigureerd. Zie [Export](document-processing/export/README.md).
* **Due Date Calculation**: hoe vervaldatums van facturen en kortingen worden berekend. Zie [Due Date Calculation](document-processing/due-date-calculation.md).
* **Module**: optionele functies in- of uitschakelen, zoals PO Dashboard, Auto Accounting, Supplier Portal, Workflow Builder en QR-Code Extraction. Zie [Module](document-processing/module/README.md).
* **Decision Trees**: regelgebaseerde beslissingslogica die in een visuele designer wordt opgebouwd, met meerdere policies (Unique, First, Priority, Collect en andere). Zie [Decision Trees](document-processing/decision-trees/README.md).

## 3. Communicatie & Meldingen

Bepaal hoe DocBits met gebruikers communiceert.

* **Email Notification**: e-mailmeldingen voor gebeurtenissen in de documentverwerking en statuswijzigingen. Zie [Email Notification](global-settings/email-notification/README.md).
* **Email Templates**: herbruikbare e-mailsjablonen voor meldingen, geordend per documenttype. Zie [E-Mail templates](global-settings/e-mail-templates.md).

## 4. Systeem & Beheer

Beheer integraties, bewaak systeemactiviteit en houd de beveiliging op orde.

* **Integration & SSO**: API-sleutels voor externe integraties en Single Sign-On met identiteitsproviders. Zie [Integration](global-settings/integration/README.md).
* **[Integraties met externe partijen](third-party-integrations.md)** – Stel de verbindingen met Infor ION en Vertex Tax in en kies welke gegevens DocBits uit Infor mag lezen.
* **Watchdog**: automatische documentimport uit lokale mappen. Zie [Watchdog](../setup/watchdog/README.md).
* **Dashboard**: dashboardgedrag zoals filters, exportinstellingen, actiemachtigingen en statusweergave. Zie [Dashboard](global-settings/dashboard/README.md).
* **Activity & Audit**: systeemgebeurtenissen en audit trails van aanmeldingen en wijzigingen in uw organisatie. Zie [Access Audit](log-settings/access-audit.md) en [Analytics](log-settings/analytics.md).
* **System Licenses**: informatie over API-licenties en gebruik. Zie [System Licenses](api-licenses.md).
  * **Cache Management**: de cache van de organisatie wissen. Zie [Cache Management](cache-management.md).
  * **Fulltext Search Settings**: volledige-tekstzoekfunctie over uw documenten en gegevens (vereist de module Fulltext Search). Zie [Fulltext Search Settings](log-settings/fulltext-search-settings.md).

## 5. Leveranciersinstellingen

Configureer het Supplier Portal en leveranciersgerelateerde workflows. Zie [Supplier Settings](supplier-setting/README.md).

* **Supplier General Settings**: uitnodigingsvelden, workflowstatussen (Not Invited, Open, Pending Registration, Approved, Rejected) en goedkeuringsinstellingen.
* **Email Templates**: e-mailsjablonen voor communicatie met leveranciers.
* **Supplier Layout**: lay-out en weergave van het Supplier Portal.
* **Export Configuration**: hoe leveranciersgegevens naar externe systemen worden geëxporteerd.
* **Supplier Group**: groepen waarmee u uw leveranciers categoriseert.
* **User and Supplier Group Mapping**: koppel interne gebruikers aan leveranciersgroepen om zichtbaarheid en toegang te sturen.
