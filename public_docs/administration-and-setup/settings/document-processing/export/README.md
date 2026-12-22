# Exporteren

Voor ERP-specifieke instellingen en acceptatiecontroles, zie [Infor LN Integration](../../../../infor-integration-and-configuration/exporting-to-infor/ln/README.md) en [Infor CSD Integration](../../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md). Deze documentexports staan los van [Supplier Portal export](../../supplier-setting/README.md).

Exports sturen goedgekeurde documenten en de bijbehorende geëxtraheerde gegevens naar een doelsysteem: uw ERP, een archief zoals Infor IDM, een bestandsserver of elk systeem dat een webhook accepteert. Hier definieert u per documenttype een of meer exportconfiguraties. Welke configuratie voor een document wordt uitgevoerd, hangt af van het documenttype en eventueel van de suborganisatie.

## Waar te vinden

**Settings → Document Processing → Export** (zijbalkgroep **Document Processing**).

<figure><img src="../../../../.gitbook/assets/s150-export_settings_menu_access-nl.png" alt="The Export entry in the Document Processing group of the settings sidebar"><figcaption><p>Open de exportconfiguraties via de groep Document Processing in Settings.</p></figcaption></figure>

## De exportlijst

De pagina Export toont alle geconfigureerde exports en of ze actief zijn. Elke rij toont:

* **Status indicator**: groen betekent dat de export actief is, rood dat deze is gedeactiveerd.
* **Name**: de naam van de exportconfiguratie.
* **Document Type**: het documenttype waarvoor de export is geconfigureerd.
* **Sub-Organization**: ingevuld als de export tot een suborganisatie is beperkt.
* **Export Method**: waarheen het document wordt gestuurd (bijvoorbeeld Infor, IDM, SFTP).
* **Actions**: de configuratie bewerken, verwijderen of activeren/deactiveren.

### Regels voor actieve exports

Voor elk documenttype binnen een organisatie of suborganisatie geldt:

* U kunt **maar één actieve Infor-export** hebben.
* U kunt **maar één actieve niet-Infor-export** hebben (bijvoorbeeld Webhook of SFTP).

U kunt voor hetzelfde documenttype tegelijk één actieve Infor-export en één actieve niet-Infor-export hebben. U kunt ook verschillende exports voor verschillende suborganisaties configureren, bijvoorbeeld één Infor-export voor Sub-Org A en een andere voor Sub-Org B.

## Een nieuwe export maken

1. Selecteer **New**.
2. Selecteer het **Export Type** (zie de onderstaande tabel).
3. Vul de gemeenschappelijke velden en de velden voor het exporttype in.
4. Sla de configuratie op.

<figure><img src="../../../../.gitbook/assets/s150-export_create_new_button-nl.png" alt="The New export configuration form with its basic information"><figcaption><p>Het formulier voor een nieuwe exportconfiguratie.</p></figcaption></figure>

## Welk exporttype heb ik nodig?

| Exporttype | Gebruik het wanneer |
| --- | --- |
| **Webhook** | Een systeem van u documenten accepteert via een HTTP-URL. |
| **SFTP** | U bestanden aflevert op een SFTP-server, eventueel getransformeerd met een XSLT-bestand. |
| **SMB** | U bestanden aflevert op een Windows-netwerkshare, eventueel getransformeerd met een JPL-mappingbestand. |
| **Infor Export to SFTP** | U Infor-mappinguitvoer (IDM en BOD) naar een SFTP-map stuurt. |
| **Infor IDM** | U documenten archiveert in Infor IDM. |
| **Infor ION** | U documenten als BOD via ION naar Infor stuurt. |
| **Infor IDM + ION BOD** | U in één configuratie in IDM archiveert en een BOD via ION verstuurt. |
| **Infor IDM + LN** | U in IDM archiveert en boekt in Infor ERP (LN) voor CloudSuite. |
| **Infor IDM + M3** | U in IDM archiveert en boekt in Infor M3 voor CloudSuite. |
| **Infor IDM + M3 (toml)** | Zoals hierboven, maar de M3-mapping is een TOML-bestand (bijvoorbeeld gemaakt met de Rule Manager). |

## Gemeenschappelijke velden

Deze velden bestaan in elk exporttype:

| Veld | Beschrijving |
| --- | --- |
| **Title** | Naam van de exportconfiguratie, getoond in de exportlijst. |
| **Sub-Organization** (optioneel) | Indien leeg, geldt de export voor de hoofdorganisatie. Indien geselecteerd, geldt hij alleen voor die suborganisatie. |
| **Document Type** | Het documenttype waarvoor deze export geldt. |

## Velden per exporttype

### Webhook

<figure><img src="../../../../.gitbook/assets/prior-t006-nl.png" alt="Webhook export configuration"><figcaption><p>Exportconfiguratie via Webhook</p></figcaption></figure>

| Veld | Beschrijving |
| --- | --- |
| **Export URL** | De doel-URL waarnaar het document wordt gestuurd. |

### SFTP

<figure><img src="../../../../.gitbook/assets/prior-t007-nl.png" alt="SFTP export configuration"><figcaption><p>Exportconfiguratie via SFTP</p></figcaption></figure>

| Veld | Beschrijving |
| --- | --- |
| **Username** | Gebruikersnaam voor de SFTP-server. |
| **Password** | Wachtwoord van het SFTP-account. Het account heeft schrijfrechten op de map nodig. |
| **Server URL** | Hostnaam of IP-adres van de SFTP-server. |
| **Port** | Poort van de SFTP-server. |
| **Folder** | Pad op de server waar documenten worden geüpload (bijvoorbeeld `/incoming/invoices/`). De map moet bestaan en beschrijfbaar zijn. |
| **XSLT File (optional)** | Transformeert het standaard DocBits-exportformaat. Gebruik het alleen als het ontvangende systeem een andere structuur nodig heeft. Laat het leeg als het standaardformaat volstaat. |

**Geavanceerde instellingen**

| Instelling | Beschrijving |
| --- | --- |
| **Filename Export Mode** | Of het geëxporteerde bestand zijn oorspronkelijke bestandsnaam behoudt of wordt hernoemd met de DocBits-document-ID. |
| **Include Document History** | Indien ingeschakeld, bevat het geëxporteerde bestand de documentgeschiedenis, gebaseerd op de logboeken die op het dashboard beschikbaar zijn. |

<figure><img src="../../../../.gitbook/assets/prior-u016-nl.png" alt="Advanced SFTP export options"><figcaption><p>Geavanceerde SFTP-exportopties.</p></figcaption></figure>

### Infor Export to SFTP

<figure><img src="../../../../.gitbook/assets/prior-u017-nl.png" alt="Infor Export to SFTP configuration"><figcaption><p>Configuratie van Infor Export to SFTP</p></figcaption></figure>

| Veld | Beschrijving |
| --- | --- |
| **IDM Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. Zie de [IDM-mappinghandleiding](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. Zie de [BOD-mappinghandleiding](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Folder** | Pad op de server waar documenten worden geüpload (bijvoorbeeld `/incoming/invoices/`). De map moet bestaan en beschrijfbaar zijn. |

### SMB

<figure><img src="../../../../.gitbook/assets/prior-u018-nl.png" alt="SMB export configuration"><figcaption><p>Exportconfiguratie via SMB</p></figcaption></figure>

| Veld | Beschrijving |
| --- | --- |
| **Username** | Gebruikersnaam voor de SMB-share. |
| **Password** | Wachtwoord voor SMB-authenticatie. |
| **Server URL** | Adres van de SMB-server. |
| **Port** | Poort van de SMB-share. |
| **Folder** | Mappad binnen de share waar documenten worden opgeslagen (bijvoorbeeld `/incoming/invoices/`). De map moet bestaan en beschrijfbaar zijn. |
| **JPL Mapping File (optional)** | Transformeert de geëxporteerde gegevens voordat ze naar de share worden geschreven. Gebruik het alleen als de gegevens moeten voldoen aan externe opmaak of systeemverwachtingen. Laat het leeg als geen transformatie nodig is. |

### Infor IDM

<figure><img src="../../../../.gitbook/assets/prior-u019-nl.png" alt="Infor IDM export configuration"><figcaption><p>Exportconfiguratie naar Infor IDM</p></figcaption></figure>

| Veld | Beschrijving |
| --- | --- |
| **ION Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. |
| **IDM Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. Zie de [IDM-mappinghandleiding](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: kies dit voor Infor CloudSuite. On-Prem: kies dit als Infor zelf wordt gehost. |

### Infor ION

<figure><img src="../../../../.gitbook/assets/prior-u020-nl.png" alt="Infor ION export configuration"><figcaption><p>Exportconfiguratie naar Infor ION</p></figcaption></figure>

| Veld | Beschrijving |
| --- | --- |
| **ION Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. |
| **BOD Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. Zie de [BOD-mappinghandleiding](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: kies dit voor Infor CloudSuite. On-Prem: kies dit als Infor zelf wordt gehost. |

### Infor IDM + ION BOD

<figure><img src="../../../../.gitbook/assets/prior-u021-nl.png" alt="Infor IDM + ION BOD export configuration"><figcaption><p>Exportconfiguratie naar Infor IDM + ION BOD</p></figcaption></figure>

| Veld | Beschrijving |
| --- | --- |
| **ION Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. |
| **IDM Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. Zie de [IDM-mappinghandleiding](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. Zie de [BOD-mappinghandleiding](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: kies dit voor Infor CloudSuite. On-Prem: kies dit als Infor zelf wordt gehost. |

### Infor IDM + LN (CloudSuite)

<figure><img src="../../../../.gitbook/assets/prior-u022-nl.png" alt="Infor IDM + LN export configuration"><figcaption><p>Exportconfiguratie naar Infor IDM + LN</p></figcaption></figure>

| Veld | Beschrijving |
| --- | --- |
| **ION Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. |
| **IDM Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. Zie de [IDM-mappinghandleiding](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **LN Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. Zie het [LN-mappingvoorbeeld](../../../../infor-integration-and-configuration/exporting-to-infor/ln/example-export-ln/). |

### Infor IDM + M3 (CloudSuite)

<figure><img src="../../../../.gitbook/assets/prior-u023-nl.png" alt="Infor IDM + M3 export configuration"><figcaption><p>Exportconfiguratie naar Infor IDM + M3</p></figcaption></figure>

| Veld | Beschrijving |
| --- | --- |
| **ION Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. |
| **IDM Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. Zie de [IDM-mappinghandleiding](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. Zie het [M3-mappingvoorbeeld](../../../../infor-integration-and-configuration/exporting-to-infor/m3/example-export-m3.md). |

### Infor IDM + M3 (toml) (CloudSuite)

Voor de mappingstructuur, instellingen en verificatie, zie [M3-export met een TOML-mapping](../../../../infor-integration-and-configuration/exporting-to-infor/m3/toml-mapping.md).

<figure><img src="../../../../.gitbook/assets/prior-u024-nl.png" alt="Infor IDM + M3 export configuration with TOML"><figcaption><p>Exportconfiguratie naar Infor IDM + M3 met TOML</p></figcaption></figure>

| Veld | Beschrijving |
| --- | --- |
| **ION Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. |
| **IDM Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder. Zie de [IDM-mappinghandleiding](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 toml Mapping File** | Selecteer een mappingbestand in de bestandsbeheerder, of gebruik de optie **Select TOML** om een TOML-bestand te gebruiken dat met de Rule Manager is gemaakt. Zie de [Rule Manager-handleiding](../rule-manager/). |

## Videohandleiding: ERP-export instellen en testen

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/en.mp4" %}
ERP-export instellen en testen
{% endembed %}

[Bekijken met ondertiteling en hoofdstukken](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/en.html)

De video gebruikt een eigen testconfiguratie met fictieve facturen en een testontvanger die niets boekt in een ERP-productieomgeving. Sommige oorspronkelijke productlabels kunnen in een andere taal staan; technische veld-ID's blijven behouden.

### Stappen in de video

1. Controleer in de exportconfiguratie het documenttype, de organisatie en het exporttype. Het voorbeeld gebruikt een generieke API-export in de cloud. De inloggegevens (JSON) en de TOML-veldmapping zijn afzonderlijke bestanden.
2. Upload het gecorrigeerde TOML-mappingbestand en sla de configuratie op. Open haar opnieuw om te bevestigen dat de wijziging is opgeslagen.
3. Ga terug naar de factuur met de mislukte export en start de export één keer opnieuw. Wacht tot de verwerking klaar is; een geaccepteerd verzoek alleen bewijst geen geslaagde overdracht.
4. Controleer of DocBits de factuur als voltooid toont en of de ontvangstbevestiging van de ontvanger overeenkomt met de factuur (factuurnummer, leverancier, bedrag, valuta).

<figure><img src="../../../../.gitbook/assets/admin-configuration-nl-recovery-export-v1.png" alt="Export configuration scoped to the training document type"><figcaption><p>Exportconfiguratie voor het trainingsdocumenttype.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/admin-receipt-nl-recovery-export-v1.png" alt="Receipt at the test receiver; no ERP posting"><figcaption><p>Ontvangst bij de testontvanger. Een ontvangstbevestiging bevestigt de overdracht, geen ERP-boeking.</p></figcaption></figure>

{% hint style="info" %}
In de video komt het factuurnummer dat naar de ontvanger wordt gestuurd uit het DocBits-veld `invoice_id`. De test dekt alleen kopgegevens. Factuurregels en ERP-boekingen vragen per project eigen bedrijfscontroles. In echte projecten moeten het doelsysteem, de rechten en de suborganisatie passen bij het beoogde proces.
{% endhint %}
