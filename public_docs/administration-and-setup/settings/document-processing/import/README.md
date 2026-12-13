# Importeren

## Overzicht

Gebruik **Importeren** om in te stellen hoe documenten automatisch, zonder handmatige upload, in DocBits terechtkomen: vanaf een FTP/SFTP-server, vanuit een gekoppeld postvak of per e-mail naar het inkomende DocBits-adres. U hebt een beheerdersaccount nodig om een verbinding te maken. Controleer de huidige organisatie en omgeving voordat u verbindingsgegevens invoert.

| Als uw documenten... | Gebruik |
| --- | --- |
| als bestanden op een FTP-, FTPS- of SFTP-server worden geplaatst | [FTP Import](#ftp-import) |
| aankomen in een postvak dat u beheert (IMAP of Microsoft 365) | [Email Import](#email-import) |
| eenvoudig naar een DocBits-adres kunnen worden gestuurd door goedgekeurde afzenders | [Inbound Emails](#inbound-emails) |

<figure><img src="../../../../.gitbook/assets/import-overview-20261207-nl.png" alt="Pagina Importeren met de knop Importproces bekijken, de kaart FTP-import en de kaart E-mail importeren, elk met Nieuw en een logboekknop"><figcaption><p>De pagina Importeren: de kaarten <strong>FTP-import</strong> en <strong>E-mail importeren</strong>, elk met <strong>Nieuw</strong> en een logboekknop, en <strong>Importproces bekijken</strong> rechtsboven. Server- en postvaknamen zijn vervangen door voorbeeldwaarden.</p></figcaption></figure>

## Toegang

1. Navigeer naar **Instellingen** → **Documentverwerking** → **Importeren**.
2. Vouw de gewenste sectie uit. **FTP-import** en **E-mail importeren** hebben elk een eigen knop **Nieuw**. De sectie **Inkomende e-mails** wordt alleen getoond wanneer de optie Inbound Emails voor uw organisatie is ingeschakeld (zie [Inbound Emails](#inbound-emails)).

## View import flow

De knop **Importproces bekijken** rechtsboven opent **Instellingen** → **Systeem & beheer** → **Infrastructuur** op het tabblad **Import channels**. Daar vindt u een alleen-lezen overzicht van uw geconfigureerde FTP-mappen en e-mailinboxen, inclusief de vermelding of ze actief zijn. Met de knop **Edit** daar keert u terug naar deze pagina. Zie [Infrastructuur](../../infrastructure.md#import-channels).

## FTP Import

<figure><img src="../../../../.gitbook/assets/import-ftp-list-20261207-nl.png" alt="Kaart FTP-import met de knoppen Nieuw en Importlogboek en de kolommen Type, Server-URL, Gebruikersnaam, Port, Suborganisaties, Primaire Map en Acties"><figcaption><p>De kaart <strong>FTP-import</strong>: <strong>Nieuw</strong> start de wizard, de logboekknop ernaast opent het importlogboek. Server en gebruiker zijn voorbeeldwaarden.</p></figcaption></figure>

### Vereisten

* Een FTP-, FTPS- of SFTP-server die bereikbaar is voor de importdienst.
* Het serveradres, protocol, de poort, gebruikersnaam en het wachtwoord zoals verstrekt door uw beheerder.
* Een importmap en, als archivering nodig is, een goedgekeurde archiveringsmap.

### Nieuwe verbinding toevoegen

Klik op **Nieuw** in **FTP-import**. De verbinding wordt aangemaakt in een wizard met drie stappen (**Serverconfiguratie**, **Opties**, **Configuratie**). Gebruik **Volgende** en **Terug** om tussen de stappen te wisselen; **Opslaan** is alleen in de laatste stap beschikbaar. Verplichte velden zijn gemarkeerd met een sterretje. **Annuleren** of het sluitpictogram verlaat de wizard zonder op te slaan.

**Stap 1: Serverconfiguratie**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-server-20261207-nl.png" alt="Stap 1 Serverconfiguratie van de FTP-wizard met Type SFTP, Port 22, Servernaam, Gebruikersnaam, Wachtwoord en de Verbindingstip"><figcaption><p>Stap 1: <strong>Serverconfiguratie</strong>. Voorbeeldwaarden; de wizard is niet opgeslagen.</p></figcaption></figure>

* **Type**: het overdrachtsprotocol (**FTP**, **FTPS** of **SFTP**). Standaard: **SFTP**. Kies het protocol dat uw serverprovider vereist. Gewoon FTP verstuurt gegevens onversleuteld; gebruik dus SFTP of FTPS wanneer de server dat ondersteunt.
* **Port**: standaard **22** (de standaardpoort voor SFTP). Wijzig dit wanneer uw server een andere poort gebruikt, bijvoorbeeld de gebruikelijke FTP-poort 21 of de FTPS-poort 990. De wizard toont hierover een **Verbindingstip**.
* **Servernaam**: hostnaam of adres van de server.
* **Gebruikersnaam** en **Wachtwoord**: de inloggegevens van het technische account op de server. Gebruik een apart account dat alleen de importmap kan zien.
* **Ignore certificate** (alleen voor **FTP** en **FTPS**): slaat de controle van het beveiligingscertificaat van de server over. Standaard: uit. Schakel dit alleen in voor een server met een zelfondertekend certificaat dat u vertrouwt; het verwijdert de bescherming tegen een vervalste server.

**Stap 2: Opties**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-options-20261207-nl.png" alt="Stap 2 Opties van de FTP-wizard met Primaire map, Importeer directory, Inclusief submapbestanden, Archiveren na importeren, Verwijderen na importeren, Documenttype, patronen voor bestandsnamen en Verbinding opnieuw proberen"><figcaption><p>Stap 2: <strong>Opties</strong> met de importmappen, de twee elkaar uitsluitende schakelaars onder <strong>Na import</strong> en de instellingen voor opnieuw proberen.</p></figcaption></figure>

* **Primaire map**: de basismap op de server.
* **Importeer directory**: de map die DocBits leest. De lijst met mappen wordt van de server geladen en is daarom pas beschikbaar nadat de verbinding is opgeslagen. Sla de verbinding op en open daarna **Edit** om de map te selecteren.
* **Inclusief submapbestanden**: leest ook bestanden in submappen. Standaard: uit.
* **Na import** bepaalt wat er met een bestand gebeurt nadat het is geïmporteerd. De twee opties sluiten elkaar uit:
  * **Archiveren na importeren** verplaatst het bestand naar een **Archive directory** die u selecteert. Aanbevolen, omdat u het origineel altijd kunt controleren. Is **Inclusief submapbestanden** ingeschakeld, dan mag de archiefmap niet binnen de importmap liggen; anders toont de wizard een fout.
  * **Verwijderen na importeren** verwijdert het bestand van de server en toont een waarschuwing. Gebruik dit alleen wanneer het bronsysteem zelf een kopie bewaart, omdat het bestand daarna niet meer van de server kan worden hersteld.
  * Is geen van beide ingeschakeld, dan blijven de bestanden waar ze zijn.
* **Documenttype**: het documenttype dat aan geïmporteerde bestanden wordt toegewezen.
* **Patronen voor het matchen van bestandsnamen**: beperkt welke bestandsnamen worden geïmporteerd. Laat het veld leeg om alle bestanden te beschouwen.
* **Interval tussen herhalingen (min)** en **Herhalingsduur (uren)**: hoe vaak DocBits een mislukte verbinding opnieuw probeert en gedurende hoe lang. Standaard: **60** minuten en **48** uur. Toegestane waarden: 5 tot 1440 minuten en 1 tot 168 uur. Is de duur van het opnieuw proberen verstreken zonder succes, dan deactiveert DocBits de verbinding automatisch en toont het bij het opnieuw openen een melding met de laatste verbindingsfout.
* **E-mailnotificaties (gescheiden door komma's)**: adressen die worden gewaarschuwd bij verbindingsproblemen, bijvoorbeeld bij de automatische deactivering. Ongeldige adressen worden bij het opslaan geweigerd.

**Stap 3: Configuratie**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-config-20261207-nl.png" alt="Stap 3 Configuratie van de FTP-wizard met Suborganisaties, de verborgen API-sleutel met oogpictogram en Kopiëren, Terug en Opslaan"><figcaption><p>Stap 3: <strong>Configuratie</strong> met de suborganisatie en de bestaande API-sleutel (verborgen).</p></figcaption></figure>

* **Suborganisaties**: wijst geïmporteerde documenten aan een suborganisatie toe.
* **API-sleutel**: de bestaande app-subscription-sleutel van uw organisatie. Het oogpictogram toont of verbergt de sleutel; **Kopiëren** kopieert deze naar het klembord. Deze bedieningselementen maken geen nieuwe sleutel aan. Houd de sleutel vertrouwelijk; neem deze niet op in schermafbeeldingen of supportberichten.
* Voor een reeds opgeslagen verbinding biedt stap 3 ook **Test connection** (controleert nu de aanmelding) en **Import** (start direct een import; gebruik dit bewust).

Klik op **Opslaan** om de verbinding aan te maken. Kies in het menu **Actions** van de opgeslagen rij **Activate** wanneer imports mogen worden uitgevoerd.

### FTP Import Log

De logboekknop naast **Nieuw** in **FTP-import** opent het **Importlogboek** voor alle FTP-verbindingen. Het toont elk bestand met zijn status (**Voltooid**, **Mislukt** of in uitvoering), de bereikte stap, bestandsnaam, bron- en doelpad, de verbinding (configuratie) waartoe het behoort, het tijdstip van aanmaken en de eventuele fout. Gebruik het statusfilter en het zoekveld om de lijst te beperken. Controleer de kolom met fouten voordat u een import opnieuw probeert.

<figure><img src="../../../../.gitbook/assets/import-ftp-log-20261207-nl.png" alt="Importlogboek van FTP-import met de filters Alle, Voltooid en Mislukt en de kolommen Status, Stap, Documentnaam, Bronpad, Bestemmingspad, Configuratie, Gemaakt en Fout"><figcaption><p>Het FTP-<strong>importlogboek</strong> met de filters <strong>Alle</strong>, <strong>Voltooid</strong> en <strong>Mislukt</strong>. Mappen zijn vervangen door voorbeeldpaden.</p></figcaption></figure>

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

De lijst toont per verbinding de gebruikersnaam, het e-mailadres, het gedeelde e-mailadres, het protocol, de encryptie, de suborganisaties, de map, de documentroutering, wie de verbinding het laatst heeft gewijzigd (**Bijgewerkt Door**) en wanneer (**Laatst Gewijzigd Op**). De inleidende tekst bevat een link naar meer informatie op de DocBits-website.

<figure><img src="../../../../.gitbook/assets/import-email-list-20261207-nl.png" alt="Kaart E-mail importeren met Nieuw, de logboekknop en de kolommen van Gebruikersnaam tot Laatst Gewijzigd Op"><figcaption><p>De kaart <strong>E-mail importeren</strong> met <strong>Nieuw</strong>, de logboekknop en de verbindingslijst met <strong>Bijgewerkt Door</strong> en <strong>Laatst Gewijzigd Op</strong>. Postvaknamen, adressen en gebruikersnamen zijn voorbeeldwaarden.</p></figcaption></figure>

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

Als een bijlage niet kan worden geïmporteerd en de optie **“Beantwoord deze e-mail als de import niet kan worden uitgevoerd”** is ingeschakeld voor het inkomende adres, wordt het geconfigureerde antwoordadres op de hoogte gesteld.
{% endhint %}

### Nieuwe IMAP-verbinding toevoegen

1. Klik op **Nieuw** in **E-mail importeren** en selecteer **IMAP** onder **Protocol**.
2. Voer in **Email Server Setup** de servernaam, poort, encryptie (**SSL** of **TLS**), gebruikersnaam, het e-mailadres en het wachtwoord in. Gebruik de waarden die uw mailprovider vereist; poort 993 is de gebruikelijke poort voor IMAP via SSL, maar moet overeenkomen met uw provider.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-step1-en-20261030.png" alt="IMAP Email Server Setup met protocol, server, poort, encryptie, accountgegevens en Next"><figcaption><p><em>Afbeelding · Engels</em> — Vul de vereiste server- en accountvelden in voordat u op Next klikt. Het wachtwoordgedeelte is afgeschermd; in dit voorbeeld zijn geen mailboxgegevens verzonden.</p></figcaption></figure>

Het kopieerpictogram naast **Password** kopieert het ingevoerde wachtwoord naar het klembord. Met **Annuleren** of het sluitpictogram verlaat u deze wizard voor een nieuwe verbinding zonder op te slaan.

3. Klik op **Volgende** om **Options** te openen. Kies of u **Merge attached documents** of **Block duplicate filename import** wilt gebruiken. Met **Email Notification** schakelt u een bevestigingsmail na de import in; schakel dit alleen in wanneer dat gedrag bedoeld is.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-options-en-20261030.png" alt="Stap IMAP Options met samenvoegen van bijlagen, filteren op dubbele bestandsnamen, e-mailmelding, Back en Next"><figcaption><p><em>Afbeelding · Engels</em> — Options scheidt het importgedrag van de e-mailmelding. Beide selectievakjes en de meldingsschakelaar staan uit in dit niet-opgeslagen voorbeeld.</p></figcaption></figure>

4. Klik op **Volgende** om **Config** te openen. Selecteer de vereiste **Suborganisaties**, controleer de bestaande **API-sleutel**, stel de ontvanger voor importfouten in en controleer **Document Routing**. Vouw **Advanced Settings** alleen uit wanneer het proces extra opties nodig heeft.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-config-en-20261030.png" alt="Stap IMAP Config met organisatie, afgeschermde API Key, foutmeldingen, Document Routing, Advanced Settings en Save"><figcaption><p><em>Afbeelding · Engels</em> — Config brengt de organisatietoewijzing, de bestaande sleutel, foutmeldingen en de routering samen. De sleutel is afgeschermd en Save is niet gebruikt.</p></figcaption></figure>

In **Config** toont het oogpictogram de bestaande **API-sleutel** of verbergt deze, en **Kopiëren** kopieert de sleutel naar het klembord. Geen van beide bedieningselementen genereert een nieuwe sleutel.

5. Klik op **Opslaan** wanneer de configuratie klaar is. Gebruik daarna **Activate** in het menu **Actions** van de opgeslagen verbinding om automatische verwerking te starten.

Voor een opgeslagen IMAP-verbinding biedt **Edit** opties voor mappen en voor de verwerking na de import. Selecteer de bronmap en de doelmap voor verplaatste e-mails pas nadat de verbinding is aangemaakt en de beschikbare mappen kunnen worden geladen.

### Acties voor IMAP

Het menu **Actions** van de opgeslagen verbinding biedt **Test Connection**, **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** en **Delete**. Bij het testen van de verbinding wordt het geconfigureerde postvak benaderd; activering schakelt de verwerking in. Controleer de logboeken voordat u een mislukte import opnieuw probeert.

### Nieuwe OAuth Office365-verbinding toevoegen

1. Klik op **Nieuw** in **E-mail importeren** en selecteer **OAuth Office365** onder **Protocol**. Selecteer **OAuth Office365 - Tenant** voor een door een beheerder beheerde tenant-applicatie en volg [O365 Tenant](o365-tenant.md).
2. Controleer **Document Routing** vóór de authenticatie.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-oauth-before-authentication-en-20261030.png" alt="OAuth Office365-configuratie met Document Routing en de knop Authenticate vóór de Microsoft-authenticatie"><figcaption><p><em>Afbeelding · Engels</em> — Selecteer de route vóór Authenticate. Deze weergave is van vóór de aanmelding; er is geen Microsoft-authenticatie gestart.</p></figcaption></figure>

3. Klik op **Authenticate** wanneer de postvakverbinding is geautoriseerd. Rond de Microsoft-aanmelding met apparaatcode af met de code die DocBits toont, ga daarna terug en selecteer **Finish Authentication**.
4. Controleer na de authenticatie de opties voor organisatie, map, gedeeld postvak, verplaatsmap en foutmeldingen die voor de verbinding worden aangeboden. Gebruik **Volgende** om verder te gaan naar **Config** zodra dit beschikbaar is en sla daarna de gewenste instellingen op.
5. Activeer de opgeslagen verbinding wanneer automatische imports moeten worden uitgevoerd. **Import** start, waar dit voor een opgeslagen verbinding beschikbaar is, een daadwerkelijke import; gebruik dit bewust.

### Acties voor OAuth Office365

Het menu **Actions** van de opgeslagen verbinding biedt **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** en **Delete**. Deactivering stopt de automatische verwerking; verwijdering verwijdert de configuratie.

### Import Log

Gebruik het logboekpictogram rechtsboven in **E-mail importeren** om imports over de geconfigureerde postvakverbindingen te bekijken. Gebruik de actie **Import Log** van een opgeslagen rij voor die verbinding. Controleer het onderwerp, de afzender, de status en de beschikbare foutdetails voordat u besluit of u het opnieuw probeert.

## Inbound Emails

Inbound Emails is de eenvoudigste manier om documenten te ontvangen: elke organisatie heeft een eigen DocBits-ontvangstadres en iedereen die u goedkeurt, kan er documenten naartoe sturen. Aanmelden bij een postvak is niet nodig. Dit staat los van de hierboven beschreven postvakverbindingen.

De sectie **Inkomende e-mails** wordt alleen getoond wanneer de optie Inbound Emails voor uw organisatie is ingeschakeld. Een beheerder kan die inschakelen in de moduleinstellingen van de organisatie (**Document Integration**); ziet u de sectie niet, vraag het dan uw beheerder of DocBits-support.

* **Informatie** / **E-mail**: het ontvangstadres van de huidige organisatie en omgeving. Het kopieerpictogram kopieert het adres. Gebruik precies het hier getoonde adres.
* **Document alleen importeren vanuit vooraf gedefinieerde e-mailadressen** (afzenders): schakel in om het adres tot goedgekeurde afzenders te beperken. Berichten van een niet-goedgekeurde afzender worden geweigerd en verschijnen als fouten in het logboek. Gebruik **Toevoegen** om nog een goedgekeurde afzender toe te voegen en eventueel een suborganisatie toe te wijzen. Verwijder een rij met de verwijderknop.
* **Beantwoord deze e-mail als de import niet kan worden uitgevoerd** (ontvanger): schakel in om voor deze organisatie een ontvangeradres in te voeren. Het adresveld mag niet leeg zijn wanneer de schakelaar aan staat.
* **Stel de afzender op de hoogte als de import mislukt.** en **Beantwoord de afzender dat de e-mail is ontvangen.**: schakelaars voor automatische berichten aan de afzender (de tweede bij ontvangst van het bericht). Beide staan in een nieuwe configuratie standaard uit; schakel ze alleen in wanneer afzenders automatische e-mails moeten ontvangen.
* **Verzend foutmeldingen naar de opgegeven e-mailadressen.**: voer bij inschakeling de adressen in die over mislukte imports worden geïnformeerd.
* **Opslaan** slaat de configuratie op. Alleen een rij toevoegen of een schakelaar wijzigen slaat niets op. **Logboeken** opent het logboek voor inkomende e-mail.

In het logboek toont **Fouten** alleen mislukte berichten, selecteren **Inkomend** en **Uitgaande** de berichtrichting en beperkt het zoekveld de lijst. Vouw een rij uit met de chevron om elke bijlage met zijn status, het aangemaakte document en de reden van een mislukking te zien. Het kopieerpictogram naast de trace-ID kopieert die ID voor probleemoplossing. **Original email** downloadt, waar beschikbaar voor een inkomende rij, het geselecteerde oorspronkelijke bericht als `.eml`-bestand; de import wordt niet opnieuw geprobeerd.

<figure><img src="../../../../.gitbook/assets/import-inbound-emails-20261207-nl.png" alt="Kaart Inkomende e-mails met het ontvangstadres, de ingeschakelde schakelaar voor vooraf gedefinieerde e-mailadressen met een afzenderrij, Toevoegen en de meldingsschakelaars"><figcaption><p>De kaart <strong>Inkomende e-mails</strong> met de afzenderbeperking ingeschakeld en een goedgekeurde afzender ingevoerd. Adres en afzender zijn voorbeeldwaarden; er is niets opgeslagen.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/import-inbound-log-errors-20261207-nl.png" alt="Importlogboek voor inkomende e-mail met het filter Fouten en mislukte rijen met reden en mislukte bestandsnamen"><figcaption><p>Het <strong>importlogboek</strong> voor inkomende e-mail met het filter <strong>Fouten</strong>: elke mislukte rij toont de reden en de mislukte bestandsnamen. De redenen worden door de server in het Engels gemeld.</p></figcaption></figure>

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

**Welke e-mails worden geïmporteerd?** · [Verbindingen en rechten](../../../../practice/50-cases.md#set-4) · Waar controleer ik de FTP-map? [Klant · facturen ontbreken](../../../../practice/50-cases.md#chat-1)
