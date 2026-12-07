# Directe databasetoegang (DB Access)

Met DB Access krijgt uw organisatie leestoegang tot haar DocBits-gegevens via een databaseverbinding, zodat u ze met een databaseclient zoals DBeaver kunt opvragen. De inloggegevens worden per organisatie aangemaakt; ze zijn niet aan een individuele gebruiker gekoppeld.

## Vereisten

* De module **AI Document Warehouse** vereist een Clickhouse-abonnement (zie [Module](../README.md)). Neem contact op met uw DocBits-contactpersoon als ze in uw organisatie niet beschikbaar is.
* U hebt toegang nodig tot **Settings → Document Processing → Module** (zijbalkgroep **Documentverwerking**).

## DB Access inschakelen en de inloggegevens ophalen

1. Ga naar **Settings → Document Processing → Module**.
2. Schakel met de schakelaars de functies in die u nodig hebt:
   * **AI Document Warehouse**: schakelt de AI-gerelateerde warehousefuncties in.
   * **DB Access**: schakelt de databasetoegang voor de organisatie in.
3. De pagina toont vervolgens de verbindingsgegevens:
   * **Username**: een unieke gebruikersnaam.
   * **Password**: bewaar het veilig. Kopieer het meteen en houd het buiten gedeelde documenten.
   * **Database**: de naam van de database.
   * **Host**: de hostnaam.
   * **Port**: de poort van de databaseserver.
   * **SSL Mode**: de verbinding vereist `sslmode=require`.
4. Gebruik het kopieerpictogram naast elk veld om de waarde naar uw databaseclient te kopiëren.

## Verbinden met DBeaver

### Verbinden via host

1. Kies **PostgreSQL** als verbindingstype.
2. Vul host, poort, database, gebruikersnaam en wachtwoord in.
3. Selecteer op het tabblad **SSL** de optie **Use SSL** en stel **SSL mode** in op **require**.

### Verbinden via URL

Vul de URL-velden in met de waarden van de pagina Module:

* Vervang Host door de verstrekte host.
* Vervang Port door de verstrekte poort.
* Vervang Database door de verstrekte databasenaam.
* Gebruik de verstrekte gebruikersnaam en het verstrekte wachtwoord.

### Testen en verkennen

1. Selecteer **Test Connection** om de inloggegevens en verbindingsdetails te controleren. Als de test slaagt, maakt u verbinding.
2. Open in uw databaseclient het gedeelte **schema** of **tables** en controleer de beschikbare tabellen.

## Rechten en risico's

* Iedereen die over de inloggegevens beschikt, kan de gegevens van de organisatie via de databaseverbinding opvragen. Deel ze alleen met mensen die deze gegevens mogen zien.
* De toegangsrechten van de databasegebruiker (bijvoorbeeld of deze alleen-lezen is) worden op deze pagina niet beschreven. Bevestig ze bij DocBits-support voordat u de inloggegevens aan anderen geeft.
* Bewaar het wachtwoord niet op onbeveiligde plaatsen. Neem contact op met support als het wachtwoord bij onbevoegden bekend raakt.
