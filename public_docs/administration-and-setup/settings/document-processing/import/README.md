# Importeren

## Overzicht

Gebruik **Import** om in te stellen hoe documenten automatisch, zonder handmatige upload, in DocBits terechtkomen: vanaf een FTP/SFTP-server, vanuit een gekoppeld postvak of per e-mail naar het inkomende DocBits-adres. U hebt een beheerdersaccount nodig om een verbinding te maken. Controleer de huidige organisatie en omgeving voordat u verbindingsgegevens invoert.

| Als uw documenten... | Gebruik |
| --- | --- |
| als bestanden op een FTP-, FTPS- of SFTP-server worden geplaatst | [FTP Import](#ftp-import) |
| aankomen in een postvak dat u beheert (IMAP of Microsoft 365) | [Email Import](#email-import) |
| eenvoudig naar een DocBits-adres kunnen worden gestuurd door goedgekeurde afzenders | [Inbound Emails](#inbound-emails) |

<figure><img src="../../../../.gitbook/assets/import-settings-overview-nl-20261109.png" alt="Pagina Import-instellingen met de lijst FTP Import en de lijst Email Import, elk met een eigen knop New"><figcaption><p>De pagina Import: de lijst FTP Import en de lijst Email Import, elk met een eigen knop <strong>New</strong>.</p></figcaption></figure>

## Toegang

1. Navigeer naar **Instellingen** → **Documentverwerking** → **Importeren**.
2. Vouw de gewenste sectie uit. **FTP Import** en **Email Import** hebben elk een eigen knop **New**. De sectie **Inbound Emails** wordt alleen getoond wanneer de optie Inbound Emails voor uw organisatie is ingeschakeld (zie [Inbound Emails](#inbound-emails)).

## View import flow

De knop **View import flow** rechtsboven opent **Settings** → **System & Administration** → **Infrastructure** op het tabblad **Import channels**. Daar vindt u een alleen-lezen overzicht van uw geconfigureerde FTP-mappen en e-mailinboxen, inclusief de vermelding of ze actief zijn. Met de knop **Edit** daar keert u terug naar deze pagina. Zie [Infrastructuur](../../infrastructure.md#import-channels).

## FTP Import

<figure><img src="../../../../.gitbook/assets/dbdc-179-ftp-overview-en-20261030.png" alt="Tabel FTP Import met de knop New en kolommen voor type, server, gebruikersnaam, poort, suborganisatie en map"><figcaption><p>Gebruik New in FTP Import om een serververbinding toe te voegen. Bestaande verbindingsregels zijn in dit voorbeeld afgeschermd.</p></figcaption></figure>

### Vereisten

* Een FTP-, FTPS- of SFTP-server die bereikbaar is voor de importdienst.
* Het serveradres, protocol, de poort, gebruikersnaam en het wachtwoord zoals verstrekt door uw beheerder.
* Een importmap en, als archivering nodig is, een goedgekeurde archiveringsmap.

### Nieuwe verbinding toevoegen

Klik op **New** in **FTP Import**. De verbinding wordt aangemaakt in een wizard met drie stappen (**Server Configuration**, **Options**, **Config**). Gebruik **Next** en **Back** om tussen de stappen te wisselen; **Save** is alleen in de laatste stap beschikbaar. Verplichte velden zijn gemarkeerd met een sterretje. **Cancel** of het sluitpictogram verlaat de wizard zonder op te slaan.

<figure><img src="../../../../.gitbook/assets/dbdc-179-ftp-blank-form-en-20261030.png" alt="Wizard voor een nieuwe FTP-verbinding met SFTP, poort 22 en mapvelden"><figcaption><p>De wizard voor een FTP-verbinding. De velden voor wachtwoord en API-sleutel zijn afgeschermd; dit voorbeeld is niet opgeslagen.</p></figcaption></figure>

**Stap 1: Server Configuration**

* **Type**: het overdrachtsprotocol (**FTP**, **FTPS** of **SFTP**). Standaard: **SFTP**. Kies het protocol dat uw serverprovider vereist. Gewoon FTP verstuurt gegevens onversleuteld; gebruik dus SFTP of FTPS wanneer de server dat ondersteunt.
* **Port**: standaard **22** (de standaardpoort voor SFTP). Wijzig dit wanneer uw server een andere poort gebruikt, bijvoorbeeld de gebruikelijke FTP-poort 21 of de FTPS-poort 990. De wizard toont hierover een **Connection Tip**.
* **Server name**: hostnaam of adres van de server.
* **Username** en **Password**: de inloggegevens van het technische account op de server. Gebruik een apart account dat alleen de importmap kan zien.
* **Ignore certificate** (alleen voor **FTP** en **FTPS**): slaat de controle van het beveiligingscertificaat van de server over. Standaard: uit. Schakel dit alleen in voor een server met een zelfondertekend certificaat dat u vertrouwt; het verwijdert de bescherming tegen een vervalste server.

**Stap 2: Options**

* **Primary Directory**: de basismap op de server.
* **Import Directory**: de map die DocBits leest. De lijst met mappen wordt van de server geladen en is daarom pas beschikbaar nadat de verbinding is opgeslagen. Sla de verbinding op en open daarna **Edit** om de map te selecteren.
* **Include Subfolder Files**: leest ook bestanden in submappen. Standaard: uit.
* **After Import** bepaalt wat er met een bestand gebeurt nadat het is geïmporteerd. De twee opties sluiten elkaar uit:
  * **Archive after Import** verplaatst het bestand naar een **Archive directory** die u selecteert. Aanbevolen, omdat u het origineel altijd kunt controleren. Is **Include Subfolder Files** ingeschakeld, dan mag de archiefmap niet binnen de importmap liggen; anders toont de wizard een fout.
  * **Delete after Import** verwijdert het bestand van de server en toont een waarschuwing. Gebruik dit alleen wanneer het bronsysteem zelf een kopie bewaart, omdat het bestand daarna niet meer van de server kan worden hersteld.
  * Is geen van beide ingeschakeld, dan blijven de bestanden waar ze zijn.
* **Document Type**: het documenttype dat aan geïmporteerde bestanden wordt toegewezen.
* **File name matching patterns**: beperkt welke bestandsnamen worden geïmporteerd. Laat het veld leeg om alle bestanden te beschouwen.
* **Retry interval (min)** en **Retry duration (hours)**: hoe vaak DocBits een mislukte verbinding opnieuw probeert en gedurende hoe lang. Standaard: **60** minuten en **48** uur. Toegestane waarden: 5 tot 1440 minuten en 1 tot 168 uur. Is de duur van het opnieuw proberen verstreken zonder succes, dan deactiveert DocBits de verbinding automatisch en toont het bij het opnieuw openen een melding met de laatste verbindingsfout.
* **Notification emails (comma-separated)**: adressen die worden gewaarschuwd bij verbindingsproblemen, bijvoorbeeld bij de automatische deactivering. Ongeldige adressen worden bij het opslaan geweigerd.

**Stap 3: Config**

* **Sub-Organizations**: wijst geïmporteerde documenten aan een suborganisatie toe.
* **API Key**: de bestaande app-subscription-sleutel van uw organisatie. Het oogpictogram toont of verbergt de sleutel; **Copy** kopieert deze naar het klembord. Deze bedieningselementen maken geen nieuwe sleutel aan. Houd de sleutel vertrouwelijk; neem deze niet op in schermafbeeldingen of supportberichten.
* Voor een reeds opgeslagen verbinding biedt stap 3 ook **Test connection** (controleert nu de aanmelding) en **Import** (start direct een import; gebruik dit bewust).

Klik op **Save** om de verbinding aan te maken. Kies in het menu **Actions** van de opgeslagen rij **Activate** wanneer imports mogen worden uitgevoerd.

### FTP Import Log

De logboekknop naast **New** in **FTP Import** opent het **Import Log** voor alle FTP-verbindingen. Het toont elk bestand met zijn status (**Completed**, **Failed** of in uitvoering), de bereikte stap, bestandsnaam, bron- en doelpad, de verbinding (configuratie) waartoe het behoort, het tijdstip van aanmaken en de eventuele fout. Gebruik het statusfilter en het zoekveld om de lijst te beperken. Controleer de kolom met fouten voordat u een import opnieuw probeert.

### Acties voor FTP

Het menu **Actions** van de opgeslagen verbinding biedt:

* **Test connection**: de geconfigureerde server benaderen om de verbinding te controleren.
* **Connection Logs**: verbindingspogingen en fouten bekijken.
* **Import Log**: de geïmporteerde bestanden van deze verbinding tonen.
* **Activate/Deactivate**: automatische verwerking voor deze verbinding inschakelen of stoppen.
* **Edit**: de configuratie wijzigen.
* **Delete**: de verbinding verwijderen.

Testen, activeren, bewerken en verwijderen hebben invloed op een echte verbinding. Controleer de geselecteerde rij en organisatie voordat u deze gebruikt.

## Email Import

Een gekoppeld postvak staat los van het inkomende DocBits-e-mailadres dat onder [Inbound Emails](#inbound-emails) wordt beschreven. Kies de methode die bij uw proces past.

De lijst toont per verbinding de gebruikersnaam, het e-mailadres, het gedeelde e-mailadres, het protocol, de encryptie, de suborganisaties, de map, de documentroutering, wie de verbinding het laatst heeft gewijzigd (**Updated By**) en wanneer (**Last Modified On**). De inleidende tekst bevat een link naar meer informatie op de DocBits-website.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-overview-en-20261030.png" alt="Tabel Email Import met New, het pictogram voor het importlogboek en kolommen voor de mailboxconfiguratie"><figcaption><p>Gebruik New voor een postvakverbinding of het logboekpictogram om imports te bekijken. Bestaande verbindingsregels en de informatieve link zijn afgeschermd.</p></figcaption></figure>

{% hint style="warning" %}
**Note**: Alleen documenten met de volgende bestandstypen worden geïmporteerd.
{% endhint %}

* `.pdf`
* `.tiff` / `.tif`
* `.eml`
* `.dat`
* `.xml`
* `.edi`
* `.purchaseorder`

{% hint style="info" %}
**Hoe bijlagen worden herkend**

Naast de hierboven genoemde bestandsextensies identificeert DocBits een document ook op basis van de **werkelijke bestandsinhoud** (bestandssignatuur), niet alleen op basis van het inhoudstype dat het verzendende mailsysteem opgeeft. Dit is van belang bij **doorgestuurde** e-mails: tussenliggende mailservers en gateways voorzien een bijlage vaak van een generiek type (`application/octet-stream`) in plaats van bijvoorbeeld `application/pdf` of `application/xml`. DocBits herkent en importeert dergelijke bijlagen toch correct.

* **Doorgestuurde `.eml`**-berichten en Outlook-bijlagen **`winmail.dat`** (TNEF) worden uitgepakt en de documenten daarin worden geïmporteerd.
* **XML-codering:** wanneer een XML-factuur opnieuw wordt gelabeld met een generiek type (`application/octet-stream`), herkent DocBits deze aan de declaratie `<?xml` en tolereert daarbij een voorafgaande bytevolgordemarkering (BOM) in **UTF-8** of **UTF-16** (LE/BE) — momenteel worden alleen deze BOM-coderingen automatisch op basis van de inhoud gedetecteerd. Een bijlage die een `.xml`-bestandsnaam behoudt, wordt ongeacht de codering geïmporteerd.
* **Genegeerd:** inline-afbeeldingen die met een e-mail meekomen (handtekeninglogo's en ingesloten afbeeldingen — PNG, JPG, GIF, BMP) worden stilzwijgend overgeslagen en **niet** als mislukte import geteld.

Als een bijlage niet kan worden geïmporteerd en de optie **“Reply to this email if import can not be done”** is ingeschakeld voor het inkomende adres, wordt het geconfigureerde antwoordadres op de hoogte gesteld.
{% endhint %}

### Nieuwe IMAP-verbinding toevoegen

1. Klik op **New** in **Email Import** en selecteer **IMAP** onder **Protocol**.
2. Voer in **Email Server Setup** de servernaam, poort, encryptie (**SSL** of **TLS**), gebruikersnaam, het e-mailadres en het wachtwoord in. Gebruik de waarden die uw mailprovider vereist; poort 993 is de gebruikelijke poort voor IMAP via SSL, maar moet overeenkomen met uw provider.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-step1-en-20261030.png" alt="IMAP Email Server Setup met protocol, server, poort, encryptie, accountgegevens en Next"><figcaption><p>Vul de vereiste server- en accountvelden in voordat u op Next klikt. Het wachtwoordgedeelte is afgeschermd; in dit voorbeeld zijn geen mailboxgegevens verzonden.</p></figcaption></figure>

Het kopieerpictogram naast **Password** kopieert het ingevoerde wachtwoord naar het klembord. Met **Cancel** of het sluitpictogram verlaat u deze wizard voor een nieuwe verbinding zonder op te slaan.

3. Klik op **Next** om **Options** te openen. Kies of u **Merge attached documents** of **Block duplicate filename import** wilt gebruiken. Met **Email Notification** schakelt u een bevestigingsmail na de import in; schakel dit alleen in wanneer dat gedrag bedoeld is.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-options-en-20261030.png" alt="Stap IMAP Options met samenvoegen van bijlagen, filteren op dubbele bestandsnamen, e-mailmelding, Back en Next"><figcaption><p>Options scheidt het importgedrag van de e-mailmelding. Beide selectievakjes en de meldingsschakelaar staan uit in dit niet-opgeslagen voorbeeld.</p></figcaption></figure>

4. Klik op **Next** om **Config** te openen. Selecteer de vereiste **Sub-Organizations**, controleer de bestaande **API Key**, stel de ontvanger voor importfouten in en controleer **Document Routing**. Vouw **Advanced Settings** alleen uit wanneer het proces extra opties nodig heeft.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-config-en-20261030.png" alt="Stap IMAP Config met organisatie, afgeschermde API Key, foutmeldingen, Document Routing, Advanced Settings en Save"><figcaption><p>Config brengt de organisatietoewijzing, de bestaande sleutel, foutmeldingen en de routering samen. De sleutel is afgeschermd en Save is niet gebruikt.</p></figcaption></figure>

In **Config** toont het oogpictogram de bestaande **API Key** of verbergt deze, en **Copy** kopieert de sleutel naar het klembord. Geen van beide bedieningselementen genereert een nieuwe sleutel.

5. Klik op **Save** wanneer de configuratie klaar is. Gebruik daarna **Activate** in het menu **Actions** van de opgeslagen verbinding om automatische verwerking te starten.

Voor een opgeslagen IMAP-verbinding biedt **Edit** opties voor mappen en voor de verwerking na de import. Selecteer de bronmap en de doelmap voor verplaatste e-mails pas nadat de verbinding is aangemaakt en de beschikbare mappen kunnen worden geladen.

### Acties voor IMAP

Het menu **Actions** van de opgeslagen verbinding biedt **Test Connection**, **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** en **Delete**. Bij het testen van de verbinding wordt het geconfigureerde postvak benaderd; activering schakelt de verwerking in. Controleer de logboeken voordat u een mislukte import opnieuw probeert.

### Nieuwe OAuth Office365-verbinding toevoegen

1. Klik op **New** in **Email Import** en selecteer **OAuth Office365** onder **Protocol**. Selecteer **OAuth Office365 - Tenant** voor een door een beheerder beheerde tenant-applicatie en volg [O365 Tenant](o365-tenant.md).
2. Controleer **Document Routing** vóór de authenticatie.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-oauth-before-authentication-en-20261030.png" alt="OAuth Office365-configuratie met Document Routing en de knop Authenticate vóór de Microsoft-authenticatie"><figcaption><p>Selecteer de route vóór Authenticate. Deze weergave is van vóór de aanmelding; er is geen Microsoft-authenticatie gestart.</p></figcaption></figure>

3. Klik op **Authenticate** wanneer de postvakverbinding is geautoriseerd. Rond de Microsoft-aanmelding met apparaatcode af met de code die DocBits toont, ga daarna terug en selecteer **Finish Authentication**.
4. Controleer na de authenticatie de opties voor organisatie, map, gedeeld postvak, verplaatsmap en foutmeldingen die voor de verbinding worden aangeboden. Gebruik **Next** om verder te gaan naar **Config** zodra dit beschikbaar is en sla daarna de gewenste instellingen op.
5. Activeer de opgeslagen verbinding wanneer automatische imports moeten worden uitgevoerd. **Import** start, waar dit voor een opgeslagen verbinding beschikbaar is, een daadwerkelijke import; gebruik dit bewust.

### Acties voor OAuth Office365

Het menu **Actions** van de opgeslagen verbinding biedt **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** en **Delete**. Deactivering stopt de automatische verwerking; verwijdering verwijdert de configuratie.

### Import Log

Gebruik het logboekpictogram rechtsboven in **Email Import** om imports over de geconfigureerde postvakverbindingen te bekijken. Gebruik de actie **Import Log** van een opgeslagen rij voor die verbinding. Controleer het onderwerp, de afzender, de status en de beschikbare foutdetails voordat u besluit of u het opnieuw probeert.

## Inbound Emails

Inbound Emails is de eenvoudigste manier om documenten te ontvangen: elke organisatie heeft een eigen DocBits-ontvangstadres en iedereen die u goedkeurt, kan er documenten naartoe sturen. Aanmelden bij een postvak is niet nodig. Dit staat los van de hierboven beschreven postvakverbindingen.

De sectie **Inbound Emails** wordt alleen getoond wanneer de optie Inbound Emails voor uw organisatie is ingeschakeld. Een beheerder kan die inschakelen in de moduleinstellingen van de organisatie (**Document Integration**); ziet u de sectie niet, vraag het dan uw beheerder of DocBits-support.

* **Info / E-Mail**: het ontvangstadres van de huidige organisatie en omgeving. Het kopieerpictogram kopieert het adres. Gebruik precies het hier getoonde adres.
* **Senders**: schakel in om het adres tot goedgekeurde afzenders te beperken. Berichten van een niet-goedgekeurde afzender worden geweigerd en verschijnen als fouten in het logboek. Gebruik **Add new** om nog een goedgekeurde afzender toe te voegen en eventueel een suborganisatie toe te wijzen. Verwijder een rij met de verwijderknop.
* **Receiver**: schakel in om voor deze organisatie een ontvangeradres in te voeren. Het adresveld mag niet leeg zijn wanneer de schakelaar aan staat.
* **Notify sender** en **Notify sender on receipt**: schakelaars voor automatische berichten aan de afzender (de tweede bij ontvangst van het bericht). Beide staan in een nieuwe configuratie standaard uit; schakel ze alleen in wanneer afzenders automatische e-mails moeten ontvangen.
* **Notify error recipients**: voer bij inschakeling de adressen in die over mislukte imports worden geïnformeerd.
* **Save** slaat de configuratie op. Alleen een rij toevoegen of een schakelaar wijzigen slaat niets op. **Logs** opent het logboek voor inkomende e-mail.

In het logboek toont **Errors** alleen mislukte berichten, selecteren **Inbound** en **Outbound** de berichtrichting en beperkt het zoekveld de lijst. Vouw een rij uit met de chevron om elke bijlage met zijn status, het aangemaakte document en de reden van een mislukking te zien. Het kopieerpictogram naast de trace-ID kopieert die ID voor probleemoplossing. **Original email** downloadt, waar beschikbaar voor een inkomende rij, het geselecteerde oorspronkelijke bericht als `.eml`-bestand; de import wordt niet opnieuw geprobeerd.

<figure><img src="../../../../.gitbook/assets/admin-save-en-accounting-email-v1.png" alt="Toegestane afzender opgeslagen met meldingen uitgeschakeld"><figcaption><p>Toegestane afzender opgeslagen met meldingen uitgeschakeld</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/admin-error-en-accounting-email-v1.png" alt="Mislukte import met bijlage, reden en trace"><figcaption><p>Mislukte import met bijlage, reden en trace</p></figcaption></figure>

## Videotutorial: E-mailinbox en foutopsporing

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/nl.mp4" %}
E-mailinbox en foutopsporing
{% endembed %}

[Bekijken met ondertiteling en hoofdstukken](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/nl.html)

De video toont het inkomende DocBits-adres (los van een gekoppeld postvak). Belangrijkste punten:

* Controleer het weergegeven ontvangstadres. Het hoort bij precies deze organisatie en omgeving; gebruik het adres dat daar wordt weergegeven.
* Beperk de inbox tot goedgekeurde afzenders, sla op en open de instelling opnieuw om te bevestigen dat de afzenderlijst is behouden.
* Controleer in het logboek onderwerp, afzender en bijlage, open daarna het aangemaakte document en vergelijk bestandsnaam, factuurnummer, leverancier en bedrag. Een geslaagde import zegt niets over een goedkeuring of een ERP-boeking.
* Zoek bij een geweigerd bericht in het inkomende logboek met het foutenfilter. De details noemen de oorzaak (bijvoorbeeld een niet-goedgekeurde afzender). Controleer de afzenderlijst en geef bij technische fouten de trace-ID en de foutmelding door aan support, in plaats van de import herhaaldelijk te starten.
