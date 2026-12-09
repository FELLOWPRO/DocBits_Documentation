# Gegevens importeren en exporteren met de DocBits API

Gebruik de DocBits API om stamgegevens te importeren en na een melding gegevens van verwerkte documenten op te halen. Uw integratie verstuurt de API-aanvragen en draagt de resultaten over aan uw doelsysteem. De interactieve Swagger-documentatie van de API beschrijft de bewerkingen die in uw DocBits-omgeving beschikbaar zijn.

## Checklist voor beheerder en integrator <a id="admin-and-integrator-checklist"></a>

**DocBits-beheerder**

- Bepaal de productie- of Sandbox-omgeving, organisatie en eventuele suborganisatie, documenttypen en stamgegevensdatasets binnen de scope. Verstrek een aparte API-sleutel met de vereiste toegang tot documenten en stamgegevens via een goedgekeurd veilig kanaal. Plan eigenaarschap, rotatie en intrekking.
- Spreek het webhookcontract en ontvangende endpoint af, inclusief authenticatie, payload, gebeurtenistrigger en foutafhandeling. Test eerst met gegevens buiten productie. Configureer alleen de integratie die voor de afgesproken stroom nodig is.
- Bepaal het bedoelde oorspronkelijke of verwerkte bestand en de bijlagen, de mapping voor het ontvangende systeem en wie fouten bewaakt en oplost.

**Integrator van de klant**

- Bewaar de sleutel veilig; beperk het gebruik en vermijd het loggen van inloggegevens of documentinhoud. Bevestig verbinding en toegang tot de bedoelde organisatie en suborganisatie.
- Implementeer de ontvanger, API-aanvragen, mapping, verdere overdracht, duplicaatverwerking, foutbewaking en herstel. Registreer document-ID’s en overdrachtsresultaten voor reconciliatie.
- Verifieer de afgesproken trigger en payload in een testomgeving en test vervolgens upload, status, ophalen, bestandstoegang, stamgegevensimport, teruglezen en overdracht naar de bestemming met representatieve records.

![Verantwoordelijkheden bij het instellen van de DocBits API-integratie](../../.gitbook/assets/api-integration-setup-nl.png)

## Voordat u begint <a id="before-you-start"></a>

1. Vraag uw DocBits-beheerder om de API-basis-URL, de Swagger/OpenAPI-URL, een [API-sleutel](../../administration-and-setup/settings/global-settings/integration/api-key-management.md) en de organisatie-ID voor uw **testomgeving**. Gebruik dezelfde omgeving en organisatie voor de webhook en de API-aanvragen.
2. Geef het integratieaccount toegang tot de betreffende documenten en stamgegevens. Bewaar de sleutel in een geheimenbeheerder; zet deze niet in broncode, schermafbeeldingen of logboeken.
3. Open [Swagger voor productie](https://api.docbits.com/docs), selecteer **Authorize**, voer de API-sleutel zelf in onder `X-API-KEY` zonder het voorvoegsel `Bearer` en controleer de parameters en antwoorden van elke bewerking. De DocBits API-voorbeelden gebruiken de header `X-API-KEY`. Als een bewerking of veld afwijkt van onderstaande voorbeelden, is het Swagger-contract van uw geïnstalleerde omgeving leidend.
4. Spreek met uw DocBits-contactpersoon de webhookbestemming en het exacte meldingscontract af. Bevestig voordat u de ontvanger implementeert de trigger bij de status finished, de authenticatie van de binnenkomende melding, het veld met de document-ID en het verwachte antwoord en de foutafhandeling.

De onderstaande voorbeelden gebruiken `DOCBITS_API_BASE_URL`, `DOCBITS_API_KEY` en `DOCBITS_ORG_ID` als omgevingsvariabelen en `DOC_ID` voor de ID uit de melding. Stel deze in op de waarden van uw omgeving. De basis-URL moet een eventueel omgevingsspecifiek padvoorvoegsel bevatten; voeg geen afsluitende slash toe.

Voor productie is de API-basis-URL `https://api.docbits.com/prod-api`; het [OpenAPI-contract voor productie](https://api.docbits.com/prod-api/openapi.json) beschrijft de beschikbare bewerkingen. Gebruik voor andere omgevingen de URL van uw beheerder. Swagger is interactief: **Try it out** schakelt bewerken in en **Execute** verstuurt een echte aanvraag naar de geselecteerde omgeving.

Om de verbinding en rechten met een alleen-lezen-aanvraag te bevestigen:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/document_type/get_document_types" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Een succesvol antwoord bevat `success: true` en een `data`-array met documenttypen; controleer de geretourneerde typen en antwoordinhoud. Een succesvolle verbinding bewijst op zichzelf niet dat u toegang hebt tot elke dataset of elk document.

## De bewerking vinden

Onderstaande paden zijn relatief ten opzichte van de API-basis-URL. Toegang tot datasets en documenten hangt af van uw organisatie en rechten.

| Methode en pad | Vereiste invoer | Gebruik |
| --- | --- | --- |
| `GET /document_type/get_document_types` | Geauthenticeerde sleutel | [Test de verbinding](#before-you-start) en toon typen. |
| `POST /document/process_documents` | Formulier: `org_id`, `files` | [Upload](#upload-a-document-and-check-its-status) een of meer bestanden. |
| `GET /document/status/by-id/{doc_id}` | Pad `doc_id`, query `org_id` | [Controleer de status](#upload-a-document-and-check-its-status). |
| `GET /document/by-id/{doc_id}` | Pad `doc_id`, query `org_id` | [Haal uitgelezen gegevens op](#export-receive-a-notification-and-retrieve-a-document). |
| `GET /master_data_lookup/get_dataset_types` | Geauthenticeerde sleutel | [Toon datasets](#import-send-supplier-and-purchase-order-data). |
| `GET /master_data_lookup/get_dataset_fields` | Query `dataset_name` | [Bekijk velden](#import-send-supplier-and-purchase-order-data). |
| `POST /master_data_lookup/import_data` | Formulier `data_type` en CSV in `file` of `csv_data` | [Importeer stamgegevens](#import-send-supplier-and-purchase-order-data). |
| `GET /master_data_lookup/get_data` | Query `data_type` | [Lees een pagina](#read-back-and-reconcile). |
| `GET /master_data_lookup/download_csv` | Query `data_type`, stel `delimiter` in | [Download CSV](#read-back-and-reconcile). |
| `GET /resource/document/{doc_id}/{filename}` | Pad `doc_id`, `filename`; query `token` voor authenticatie | [Haal een bestand op](#export-receive-a-notification-and-retrieve-a-document). |

## Een document uploaden en de status controleren <a id="upload-a-document-and-check-its-status"></a>

Upload is een afzonderlijke inkomende stroom. Verstuur met een goedgekeurde test-PDF `invoice.pdf` een multipart-aanvraag. Herhaal `files` voor extra bestanden. `org_id` en `files` zijn verplicht; een optionele `sub_org_id` moet bij de organisatie horen.

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/document/process_documents" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "org_id=$DOCBITS_ORG_ID" \
  -F "files=@invoice.pdf;type=application/pdf"
```

Het antwoord is een lijst met resultaten per bestand; bewaar elke geretourneerde `doc_id` en controleer elk resultaat op fouten. Een geretourneerde ID identificeert het ingediende document; dit betekent niet dat verwerking of export is voltooid. Bij herhaalde pogingen biedt `X-Idempotency-Key` **best-effort** bescherming tegen duplicaten, geen exactly-once-garantie: het OpenAPI-contract beschrijft een op Redis gebaseerde implementatie die aanvragen doorlaat wanneer de controle niet beschikbaar is. Houd inzendingen bij en onderzoek onzekere uitkomsten voordat u opnieuw verstuurt.

Om een bekende ID te controleren zonder de volledige extractie op te halen:

```bash
curl --fail-with-body --get \
  "$DOCBITS_API_BASE_URL/document/status/by-id/$DOC_ID" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Een verkort succesvol antwoord heeft deze vorm; de daadwerkelijke status en bestandsnaam hangen af van het document:

```json
{"success": true, "status": "<status>", "name": "<filename>", "is_locked": false}
```

Een ontbrekend document kan `{"success": false, "message": "No record found"}` retourneren. Controleer naast de HTTP-status ook de antwoordinhoud. Poll alleen met een afgesproken frequentie en stop of escaleer bij een fout of time-out. Wijzig de documentstatus niet in finished als ontvangstbevestiging.

## Exporteren: een melding ontvangen en een document ophalen <a id="export-receive-a-notification-and-retrieve-a-document"></a>

![Webhookmelding en het ophalen van documenten](../../.gitbook/assets/api-integration-export-nl.png)

**Maak onderscheid tussen de twee webhookstromen.** Een geconfigureerde DocBits-exportwebhook kan tijdens de export getransformeerde documentgegevens als JSON versturen; dit is niet automatisch een melding van de status finished met alleen een ID. De webhook kan vóór de uiteindelijke status finished worden uitgevoerd. Ontvang en bevestig de aanvraag snel, plaats het werk asynchroon in een wachtrij en wacht binnen de aanvraag niet op finished: de export kan uw antwoord nodig hebben voordat deze kan afronden. Spreek voor een finished-statusmelding met een ID de specifieke trigger en payload af met DocBits en configureer deze. Ga er niet van uit dat de standaardexportwebhook dit contract heeft. De beheerbewerking `POST /export-configurations/webhook` is een afzonderlijk configuratiecontract; bekijk vóór gebruik het schema en de rechten in Swagger.


De melding is een signaal voor uw integratie om het document op te halen. Voor een stroom met documenten met de status finished configureert u de afgesproken webhook en gebruikt u de document-ID uit de melding. De exacte JSON-structuur en het aflevergedrag moeten voor uw configuratie worden bevestigd; ga er niet van uit dat de melding zelf de uitgelezen gegevens of het documentbestand bevat.

1. Ontvang en authenticeer de melding volgens het afgesproken contract. Haal de document-ID op en registreer deze samen met de gebeurtenis voor probleemonderzoek.
2. Haal het document op met de document-ID en organisatie-ID. Gebruik URL-codering voor parameterwaarden wanneer u aanvragen programmatisch samenstelt:

   ```bash
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/document/by-id/$DOC_ID" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     -H "X-API-KEY: $DOCBITS_API_KEY"
   ```

3. Bekijk het antwoord in Swagger van uw omgeving en vergelijk de uitgelezen kopvelden, tabellen, het documenttype en de status met het document in DocBits. Ga alleen verder met de export als de geretourneerde status de verwachte status finished is; onderzoek onverwachte statussen. Koppel de velden die uw ontvangende systeem nodig heeft. Controleer de antwoordinhoud op fouten, waaronder `success: false`, ook bij HTTP-status 200. Een succesvol HTTP-antwoord bewijst op zichzelf niet dat de daaropvolgende overdracht is geslaagd.
4. Bekijk voor het documentbestand `GET /resource/document/{doc_id}/{filename}` in Swagger. Deze accepteert de queryparameters `token`, `org_id` en het optionele `download` en retourneert een bestandsstream. Deze route valideert het querytoken via dezelfde tokenvalidator als de authenticatie met een API-sleutel in de header; alleen de header `X-API-KEY` wordt door deze bestandsroute niet gelezen. Bevestig de geaccepteerde inloggegevens en exacte bestandsnaam voor uw omgeving met DocBits. Stel voor een test met een goedgekeurd token en een goedgekeurde bestandsnaam `DOCBITS_FILE_TOKEN` in en exporteer `DOCBITS_FILENAME` als omgevingsvariabele. Codeer vervolgens de padcomponent voor URL-gebruik voordat u de URL samenstelt:

   ```bash
   ENCODED_FILENAME=$(python3 -c 'import os, urllib.parse; print(urllib.parse.quote(os.environ["DOCBITS_FILENAME"], safe=""))')
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/resource/document/$DOC_ID/$ENCODED_FILENAME" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     --data-urlencode "token=$DOCBITS_FILE_TOKEN" \
     --data-urlencode "download=true" \
     --output downloaded-document
   ```

   Inloggegevens in queryparameters kunnen verschijnen in procesargumenten van clients, proxylogboeken, browsergeschiedenis en monitoring; beperk de toegang en scherm ze af. Bevestig welk bestand het oorspronkelijke of verwerkte document vertegenwoordigt en of bijlagen nodig zijn. De implementatie kan alternatieve bestandspaden proberen; controleer de geretourneerde inhoud in plaats van de herkomst af te leiden uit de gevraagde naam.
5. Draag de gegevens en het bestand over aan uw bestemming en registreer het resultaat bij de DocBits-document-ID. Maak uw ontvanger en de daaropvolgende overdracht bestand tegen dubbele meldingen; controleer voordat u een overdracht herhaalt of de bestemming het document al bevat.

Test de volledige stroom met een bekend document met de status finished. Vergelijk de ID en uitgelezen waarden in DocBits, de webhook, het API-antwoord en de bestemming. Test ook een ontbrekend of niet-toegankelijk document, een tijdelijke fout bij de bestemming en een herhaalde melding. Spreek af hoe ontbrekende of mislukte meldingen worden opgespoord en hersteld; ga niet uit van een bepaald herhaalbeleid van DocBits.

## Importeren: leveranciers- en inkoopordergegevens versturen <a id="import-send-supplier-and-purchase-order-data"></a>

![Stamgegevens importeren en verifiëren](../../.gitbook/assets/api-integration-import-nl.png)

De stamgegevensimport accepteert CSV als multipart-formuliergegevens. Het aanroepende systeem levert de gegevens; DocBits haalt deze in deze stroom niet op uit het bronsysteem. De import gebruikt de organisatie die bij de geauthenticeerde API-sleutel hoort; het optionele `sub_org_id` selecteert een suborganisatie waar dit is toegestaan. Zoek in Swagger naar `POST /master_data_lookup/import_data` en controleer het schema en de ondersteunde typen voor uw omgeving.

| Formulierveld | Doel |
| --- | --- |
| `data_type` | Selecteer `supplier` of `purchase_order`. |
| `file` | Te importeren CSV-bestand. Laat `csv_data` leeg wanneer u een bestand gebruikt: een niet-lege `csv_data` krijgt voorrang. |
| `delimiter` | CSV-scheidingsteken: `,` of `;`. Laat dit overeenkomen met het bestand. |
| `replace_all` | Standaard `false`. `true` verwijdert bestaande gegevens van het geselecteerde type vóór de import; bij leveranciers en inkooporders kan dit bestaande records van de organisatie raken. Gebruik dit niet voor een incrementele import. |
| `on_conflict` | Standaard `REPLACE`; `IGNORE` slaat bestaande records over waar dit wordt ondersteund. Dit voorkomt geen verwijdering wanneer `replace_all=true`. Bevestig het gedrag in uw geïnstalleerde versie. |
| `sub_org_id` | Optionele afbakening tot een suborganisatie. Bevestig de bedoelde afbakening en toegang met uw beheerder. |

Ontdek eerst de beschikbare datasets en velden. Toon bijvoorbeeld de datasets en bekijk vervolgens de leveranciersdataset:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_types" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_fields" \
  --data-urlencode "dataset_name=supplier" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Als een suborganisatie binnen de scope valt, voegt u `--data-urlencode "sub_org_id=$DOCBITS_SUB_ORG_ID"` toe aan toepasselijke GET-aanvragen en neemt u `-F "sub_org_id=$DOCBITS_SUB_ORG_ID"` op in de import. Bevestig datasetnamen, veldmapping en rechten in uw eigen omgeving.

### De leveranciers- en orderstroom ontwerpen <a id="design-the-supplier-and-order-feed"></a>

Definieer eerst stabiele identificaties en hoe elk bronveld naar DocBits wordt gemapt. Importeer leveranciers vóór orders en controleer of de bijbehorende leverancier aanwezig is. Spreek met uw DocBits-beheerder af hoe de `supplier_id` van de order naar de leverancier in uw configuratie verwijst; ga er niet van uit dat een identificatie uit het bron-ERP automatisch overeenkomt. Een gebruikelijk mappingplan is:

| Bronwaarde | Leveranciers-CSV | Inkooporder-CSV | Integratiecontrole |
| --- | --- | --- | --- |
| Leveranciersidentificatie | `supplier_number` | `supplier_id` | Bevestig de relatie tussen identificaties in DocBits voordat u orders importeert. |
| Leveranciersnaam | `supplier_name` | `supplier_name` | Houd namen consistent met de geïdentificeerde leverancier. |
| Bedrijfs-/klantidentificatie | `customer_number` | Zoals afgesproken voor uw mapping | Houd de scope van organisatie en bedrijf consistent. |
| Orderidentificatie | — | `purchase_order_number` | Gebruik een stabiele waarde en herhaal deze voor elke regel. |
| Regelidentificatie | — | `line_number` | Gebruik een stabiele unieke waarde per orderregel. |
| Artikel, hoeveelheid, eenheid en prijs | — | `item_id`, `quantity`, `unit_of_measure`, `unit_price` | Map broneenheden en decimalen en verifieer de matching in DocBits. |

Test voor een eerste lading een kleine batch, valideer records en breid uit in gecontroleerde batches. Verstuur voor terugkerende updates gewijzigde records met `replace_all=false` en kies bewust het conflictgedrag. `REPLACE` is geen gedeeltelijke PATCH: de importfunctie wijst gemapte waarden uit de aangeleverde rij toe, waardoor weggelaten velden bestaande waarden leeg kunnen maken. Verstuur voor updates een volledig afgesproken record en test dit tegen uw geïnstalleerde versie. Bestaande inkooporderregels die in een later CSV-bestand ontbreken, worden niet automatisch verwijderd door deze importfunctie; spreek een afzonderlijke levenscyclusstrategie voor verwijderde of afgesloten regels af en test deze. Vermijd `replace_all=true` voor een delta: het verwijdert de geselecteerde bestaande dataset vóór het laden, zelfs met `IGNORE`.

Begin met een klein, goedgekeurd testbestand. Sla bijvoorbeeld het volgende op als `suppliers.csv` en vervang de fictieve waarden door geschikte testgegevens:

```csv
customer_number,supplier_number,supplier_name,country_code
TEST-CUSTOMER,SUP-001,Example Supplier,DE
```

Verstuur het met een incrementele import:

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=supplier" \
  -F "file=@suppliers.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

Maak voor een inkooporder een afzonderlijk CSV-bestand, bijvoorbeeld `purchase-orders.csv`. Elke rij vertegenwoordigt een orderregel. De eerste rij van een order levert de kopwaarden; herhaal hetzelfde ordernummer en consistente kopwaarden voor elke regel. Dit zijn voorbeeldvelden, geen volledige mapping voor productie:

```csv
purchase_order_number,supplier_id,supplier_name,line_number,item_id,description,quantity,unit_of_measure,unit_price,currency
PO-001,SUP-001,Example Supplier,10,ITEM-001,Example item,2,EA,12.50,EUR
PO-001,SUP-001,Example Supplier,20,ITEM-002,Second item,1,EA,5.00,EUR
```

Verstuur deze inkooporder met:

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=purchase_order" \
  -F "file=@purchase-orders.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

Raadpleeg de [CSV-veldreferentie](../importing-supplier-and-purchase-order-data-into-docbits-from-csv-files.md#csv-specificaties-voor-inkooporder) en vraag de volledige veldmapping voor uw organisatie op, met name leveranciersidentificaties, eenheden, statussen en regelidentificaties. Controleer de aangemaakte kop en elke regel in DocBits voordat u verdere imports automatiseert.

Voor een nieuwe inkooporder met twee regels telt de implementatie de kop en beide regels als drie ingevoegde records. De import retourneert een JSON-succesindicator en bericht, bijvoorbeeld voor één nieuw ingevoegde leverancier: `{"success": true, "message": "Record(s) inserted: 1,  updated: 0 successfully"}`; de aantallen staan in het bericht. Controleer naast de HTTP-status ook de antwoordinhoud, waaronder eventuele succesindicatoren, fouten en aantallen ingevoegde/bijgewerkte records. Controleer de daadwerkelijke leverancier of inkooporder en de bijbehorende regels in DocBits en herhaal vervolgens een gecontroleerde import om het gekozen conflictgedrag te verifiëren. Bewaar bronidentificaties en vergelijk aantallen zodat mislukte of onvolledige batches kunnen worden onderzocht. Plan verdere imports in de klantintegratie pas nadat de mapping en het updategedrag zijn geverifieerd.

### Teruglezen en reconciliëren <a id="read-back-and-reconcile"></a>

Haal de eerste pagina leveranciersrecords op; gebruik `purchase_order` om orders te bekijken. Verhoog `skip` met de paginagrootte totdat alle relevante pagina’s zijn gecontroleerd. Gebruik dezelfde organisatie en, indien van toepassing, suborganisatie als bij de import. Vergelijk stabiele ID’s en daadwerkelijke velden, niet alleen aantallen rijen. Bevestig filtering en antwoordstructuur in Swagger van uw omgeving; stamgegevenslezingen kunnen worden gecachet.

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_data" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "skip=0" \
  --data-urlencode "limit=10" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Voor een CSV-momentopname schrijft de volgende bewerking het antwoord naar een lokaal bestand; selecteer de juiste dataset en het juiste scheidingsteken. De gecontroleerde implementatie beperkt deze export tot 100.000 records. Gebruik gepagineerde `get_data` voor grotere reconciliaties. Controleer inhoud en scope voordat u dit als reconciliatiebewijs gebruikt:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/download_csv" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "delimiter=," \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  --output suppliers-export.csv
```

## Problemen oplossen <a id="troubleshooting"></a>

| Symptoom | Controle |
| --- | --- |
| Authenticatie- of toegangsfout | Basis-URL, omgeving, sleutel, organisatie en rechten; bevestig de authenticatie van de bewerking in Swagger. |
| Document niet gevonden | De ID uit de melding, organisatie, omgeving en documenttoegang. |
| CSV geweigerd of slechts één kolom herkend | Bestandscodering, kolomnamen en geselecteerd scheidingsteken. Laat `csv_data` leeg wanneer u een bestand verstuurt. |
| Import geaccepteerd maar gegevens ontbreken of wijken af | Antwoordinhoud en aantallen, organisatie/suborganisatie, veldmapping en conflictinstelling; controleer de records in DocBits. |
| Melding ontvangen maar bestemming leeg | Correleer op document-ID; controleer ophalen, mapping en overdracht naar de bestemming afzonderlijk. |

Verstrek voor ondersteuning de omgeving, bewerking, het tijdstip, de document- of batchidentificatie en een foutantwoord waaruit gevoelige gegevens zijn verwijderd. Deel geen API-sleutels of ongeanonimiseerde gevoelige documentgegevens. De implementatie van de integratie en ondersteuning vallen onder de afgesproken dienstverlening.

## Reikwijdte van de verificatie

De bewerkingspaden en parameters zijn gecontroleerd tegen het gepubliceerde OpenAPI-contract voor productie en de implementatie. De voorbeelden zijn niet uitgevoerd tegen een klantorganisatie met echte inloggegevens; valideer inloggegevens, rechten, webhookgedrag en bestandsselectie in uw testomgeving.
