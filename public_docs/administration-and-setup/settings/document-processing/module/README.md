# Module

<figure><img src="../../../../.gitbook/assets/site-extra-modules-order-finance-nl.png" alt="Modules voor orders en financiën, weergegeven in hun bestaande instelling."><figcaption><p>Modules voor orders en financiën, weergegeven in hun bestaande instelling.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/site-extra-modules-document-integration-nl.png" alt="Modules voor documentintegratie, waaronder documentscripts, barcode-extractie en aangepaste stamgegevens. De ingestelde schakelaars zijn niet gewijzigd."><figcaption><p>Modules voor documentintegratie, waaronder documentscripts, barcode-extractie en aangepaste stamgegevens. De ingestelde schakelaars zijn niet gewijzigd.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/module-dashboards-card-en-20261109.png" alt="De kaart Dashboards van Settings → Document Processing → Module → Dashboards &amp; Analytics: de schakelaars Advance Shipment Dashboard, Invoice Dashboard met Invoice Date Limit, Fact Sheet PDF, Invoice Document, Full text search, Analytics dashboard, Change log en Touchless Intelligence, en onder de laatste schakelaar de vier velden van het Touchless-rapport."><figcaption><p>De kaart Dashboards met de schakelaars en de velden van het Touchless-rapport.</p></figcaption></figure>

Modules zijn optionele functies die u voor uw organisatie in- of uitschakelt. Het inschakelen van een module maakt de functie beschikbaar voor gebruikers; sommige modules vragen ook extra configuratie of een extra abonnement, zoals hieronder aangegeven.

Open ze via **Settings → Document Processing → Module** (zijbalkgroep **Documentverwerking**). De modules zijn verdeeld over drie pagina's: **Order & Finance**, **Dashboards & Analytics** en **Document Integration**. Waar een module een eigen handleiding heeft, is die in de tabellen gelinkt.

## Inkooporder

Instellingen voor PO Matching & Validatie.

| Instelling | Beschrijving |
|---------|-------------|
| **Auto Export if PO matched 100%** | Exporteert het document automatisch wanneer de PO-matching 100% bereikt. Zie [Automatisch exporteren bij een PO-overeenkomst van 100%](auto-export-if-po-matched-100.md). |
| **PO Dashboard** | Schakelt het Purchase Order-dashboard in. Bevat een veld **PO Date Limit** om PO-gegevens op datum te beperken. |
| **PO Shipment Order** | Schakelt de verwerking van verzendorders in die aan inkooporders zijn gekoppeld. Zie [PO Shipment Order](po-shipment-order-setting.md). |
| **Dashboard voor verzendingsorders** | Schakelt een speciaal dashboard voor verzendorders in. |

## Automatische boeking

| Instelling | Beschrijving |
|---------|-------------|
| **Auto Accounting** | Schakelt automatische boekhouding voor documenten in. Selecteer het ERP-type (bijvoorbeeld Infor ERP / SAP of M3). |

## Dashboards

| Instelling | Beschrijving |
|---------|-------------|
| **Advance Shipment Dashboard** | Dashboard voor het monitoren van geavanceerde verzendactiviteiten. |
| **Invoice Dashboard** | Dashboard voor factuurmonitoring en -analyses. Bij ingeschakelde schakelaar beperkt **Invoice Date Limit** de facturen die het dashboard laadt tot die vanaf die datum. |
| **Full Text Search** | Schakelt full-text zoeken in alle documenten in. Zie [Fulltext Search](fulltext-search.md). |
| **Analytics Dashboard** | Schakelt het analyseoverzichtsdashboard en het bijbehorende Touchless Intelligence-rapport in. |
| **Change log** | Schakelt het wijzigingslogboek (Change Log) in. |
| **Touchless Intelligence** | Schakelt het Touchless Intelligence-rapport in. De doel- en kostenwaarden van het rapport stelt u in via de velden onder de schakelaar. |

### Instellingen van het Touchless-rapport

Het Touchless-rapport toont hoeveel documenten zonder verwerkingsingreep zijn doorgekomen en wat een ingreep kost. Het heeft twee groepen waarden nodig: het doel waartegen wordt gemeten en de kostenweergave. Beide zijn organisatie-instellingen.

De vier velden onder de schakelaar **Touchless Intelligence** worden getoond zolang **Analytics dashboard** aan staat. Laat een veld leeg om de standaardwaarde uit de plaatsaanduiding te gebruiken: 70 %, 6 min, 40 per uur, EUR. DocBits slaat een veld op zodra u het verlaat en slaat geen waarde op die het niet kan gebruiken.

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="De schakelaar Touchless Intelligence van de kaart Dashboards met de hint “Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)” en de velden Touchless target (pure rate) met een procentteken, Minutes per AP intervention met het achtervoegsel min, Cost per AP hour en Currency (ISO code)."><figcaption><p>De velden van het Touchless-rapport staan onder de schakelaar Touchless Intelligence.</p></figcaption></figure>

| Instelling | Standaard | Wat het regelt |
|---------|-----------|----------------|
| **Touchless target (pure rate)** | 70 % | Het aandeel documenten dat zonder verwerkingsingreep moet doorkomen. Het rapport gebruikt het als streefmarkering in de grafiek van het percentage. |
| **Minutes per AP intervention** | 6 min | De tijd die een AP-medewerker nodig heeft om één document te corrigeren en vrij te geven. |
| **Cost per AP hour** | 40 | De kosten van één uur AP-werk, in de hieronder genoemde valuta. |
| **Currency (ISO code)** | EUR | De valuta van de kostenweergave, als ISO 4217-code van drie letters, zoals `EUR`, `CHF` of `USD`. DocBits slaat de code in hoofdletters op en weigert een waarde die geen valutacode is. |

Het rapport en de berekening ervan worden beschreven in de [handleiding Touchless Intelligence](../../../analytics-dashboard/touchless-intelligence/README.md).

## Databasetoegang

| Instelling | Beschrijving |
|---------|-------------|
| **DB Access** | Schakelt directe databasetoegang voor de organisatie in. Zie [Directe databasetoegang](how-to-create-database-access-for-a-specific-organization-user/README.md). |

## AI-dashboard

Deze schakelaars zijn gegroepeerd onder het onderdeel **AI Dashboard** op de pagina **Settings → Document Processing → Module → Dashboards & Analytics**. **AI Document Warehouse** vereist een Clickhouse-abonnement; **Clickhouse Direct Access** en **Supplier Statistics** verschijnen pas nadat **AI Document Warehouse** is ingeschakeld.

| Instelling | Beschrijving |
|---------|-------------|
| **AI Document Warehouse** | AI-gestuurde analyses van het documentmagazijn. |
| **Dashboard v2** | Bijgewerkt dashboard met verbeterde functies. |
| **Clickhouse Direct Access** | Schakelt directe toegang tot de Clickhouse-database in. |
| **Supplier Statistics** | Schakelt statistieken en rapportage op leveranciersniveau in. Zie de gebruikershandleiding [Supplier Statistics](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md). |

## Verzending en leverancier

| Instelling | Beschrijving |
|---------|-------------|
| **Supplier Portal** | Schakelt het leveranciersportaal in voor samenwerking met leveranciers. |

## Documenttype

| Instelling | Beschrijving |
|---------|-------------|
| **Workflow Builder** | Bouw en pas workflows voor documentverwerking aan. |
| **Annotation Mode** | Staat gebruikers toe documenten te annoteren in de validatieweergave. Zie [Annotation Mode](annotation-mode.md). |
| **Show Report** | Schakelt het genereren van rapporten voor documenten in. |
| **Inbound Emails** | Schakelt de verwerking van inkomende e-mails per documenttype in. Zie [Inbound Emails](inbound-emails.md). |
| **Models & Labels** | Beheer AI-modellen en labels voor documentherkenning. |
| **Document Script** | Schakelt aangepaste scripts voor documentverwerking in. |
| **Document Scan** | Schakelt de functie voor het scannen van documenten in. Zie [Doc Scan](doc-scan.md). |
| **Bar-Code/QR Code Extraction** | Extraheert barcode-/QR-codegegevens uit documenten. Selecteer de ondersteunde codetypen. Zie [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md). |
| **Custom Master Data** | Schakelt aangepaste masterdatavelden in. |
| **Tasks & Notifications** | Schakelt taakbeheer en notificatiefuncties in. Bevat de schakelaar **Dashboard Tasks Count**. Zie [Tasks & Notifications](tasks-and-notifications.md). |
| **DocBits Operator** | Schakelt de browserautomatiseringsfunctie DocBits Operator in. |
| **DocNet** | Schakelt DocNet-documentnetwerken in. |
| **IDM ACL Updater** | Werkt de toegangscontrolelijsten (ACL's) van Infor Document Management bij. Upload een ION-Mapping-bestand en configureer de koppelingen van Infor-Doctype naar ACL. Zie [IDM ACL Updater](idm-acl-updater.md). |
| **Barcode Assignment** | Schakelt het toewijzen van barcodes aan documenten in. Zie [Barcode Assignment](barcode-assignment.md). |
| **Negatief teken instellen voor creditnota's** | Past automatisch negatieve tekens toe op bedragen van creditnota's. Zie [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |

## BOD-verbindingsstroom

| Instelling | Beschrijving |
|---------|-------------|
| **BOD Connection Stream** | Schakelt de BOD-integratie (Business Object Document) in. Toont de **Stream Name** die voor de verbinding wordt gebruikt. |

## Analyse

| Instelling | Beschrijving |
|---------|-------------|
| **Use PostgreSQL for Quality Analytics** | Schakel tussen Prometheus (realtime, wordt bij elke deployment gereset) en PostgreSQL (permanent 90 dagen, trendanalyse, slechtst presterende velden). |

## Vertex-belastingintegratie

| Instelling | Beschrijving |
|---------|-------------|
| **Vertex-belastingintegratie** | Schakelt Vertex-belastingberekening in. Configureer **Base URL**, **Client ID** en **Client Secret**. Gebruik **Test Connection** om te verifiëren. |

## Videotutorial: Instellingenoverzicht en modules

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/nl.mp4" %}
Instellingenoverzicht en modules in DocBits
{% endembed %}

De video toont de vijf groepen van het Instellingenoverzicht, de zoekfunctie en snelkoppelingen en wat de drie modulepagina's regelen.
