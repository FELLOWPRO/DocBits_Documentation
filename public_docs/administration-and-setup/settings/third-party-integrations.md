# Integraties met externe partijen

Met **Integraties met externe partijen** koppelt u DocBits aan externe systemen zoals Infor ION en Vertex Tax. Alleen beheerders van de organisatie kunnen de verbindingen wijzigen.

Open **Instellingen**. Kies in de zijbalk onder **Systeem & beheer** de optie **Integraties met externe partijen**. Elke integratie heeft een eigen kaart. Als u een integratie toevoegt, ziet u welke typen beschikbaar zijn en voor welke typen al een verbinding bestaat.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-sidebar-nl.png" alt="Integraties met externe partijen geselecteerd in de zijbalk onder Integratie &amp; SSO" width="381"><figcaption></figcaption></figure>

## Infor ION

Kies **Infor ION**. Via de Infor ION API Gateway kan DocBits gegevens uit de ERP-systemen Infor M3, LN of CSD lezen en documenten zoeken in Infor Document Management (IDM). Het veld **Verbindingsnaam** is optioneel. Met een naam als `Infor PROD` herkent uw team de verbinding sneller.

### Het verbindingstype kiezen

Kies bij **How should DocBits connect to Infor?** hoe DocBits zich bij Infor moet aanmelden.

| Verbindingstype | Vereiste | Aanmelding |
|---|---|---|
| **Infor APIs** | Infor API Gateway | Eén serviceaccount voor de hele organisatie |
| **Infor MCP servers** | Infor Velocity Suite | Iedereen gebruikt een eigen Infor-account |

Op de kaart ziet u welk type verbinding in gebruik is. Er kan maar één type tegelijk actief zijn. De wijziging gaat in zodra u op **Opslaan** klikt. DocBits bewaart de instellingen van het vorige type, zodat u later kunt terugschakelen.

### De Infor-API’s instellen

1. Geef de verbinding desgewenst een naam.
2. Sleep het `.ionapi`-bestand van Infor ION API naar **Referenties** of klik in dat gebied om het bestand te selecteren. DocBits accepteert alleen bestanden met deze extensie en stuurt ze naar de server zonder de inhoud te tonen. U kunt het bestand later vervangen of verwijderen.
3. Schakel bij **Infor systems** de systemen in die DocBits mag raadplegen.
   * **Infor LN** geeft toegang tot orders, ontvangsten, artikelen en zakenpartners.
   * **Infor M3** geeft toegang tot orders, leveringen, artikelen en leveranciers.
   * Met **Infor Document Management (IDM)** kunt u bij beide systemen documentgegevens opzoeken.
4. Vul voor elk ingeschakeld systeem het bedrijf in en zo nodig de M3-divisie. De bedrijfs-ID voor CSD mag maximaal acht letters of cijfers bevatten. Wilt u een opgeslagen waarde verwijderen? Maak het veld leeg en sla de wijzigingen op.
5. Klik op **Opslaan** en vervolgens op **Testverbinding**. De test gebruikt de laatst opgeslagen instellingen.

Bestaande verbindingen met **Infor CSD** (CloudSuite Distribution, voorheen SX.e) blijven actief. U kunt de API’s van CSD nog niet afzonderlijk inschakelen.

Op de kaart **Verbindingsstatus** ziet u of de verbinding actief is, nog moet worden getest, een fout geeft of nog moet worden ingesteld. U ziet ook de Infor-tenant, de host, het tijdstip van de laatste test en of de aanmeldgegevens zijn versleuteld. Als de server geen versleutelingssleutel heeft, slaat DocBits de aanmeldgegevens als leesbare tekst op. Zodra de sleutel beschikbaar is, versleutelt DocBits de gegevens de volgende keer dat u de verbinding opslaat.

### API’s voor leestoegang kiezen

Als u de selectie bij **Infor systems** wijzigt, klikt u op **Opslaan** om de lijst **Beschikbare API's** te vernieuwen. Standaard staan alle API’s uit. Bij elke API staat het risiconiveau vermeld. Dit kan laag, gemiddeld of hoog zijn. API’s met een hoog risico geven toegang tot gevoelige gegevens zoals prijzen en betalingen. Schakel ze alleen in als dat nodig is.

**DocBits slaat elke wijziging direct op zodra u een API in- of uitschakelt.** U hoeft hiervoor niet op **Opslaan** te klikken. Via het serviceaccount van de verbinding kan DocBits de gegevens alleen lezen. Beheerders van de organisatie kunnen deze gegevens via de MCP-interface van DocBits raadplegen.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-apis-nl.png" alt="Beschikbare API’s met uitleg over leestoegang en het direct opslaan van wijzigingen" width="800"><figcaption></figcaption></figure>

### De MCP-servers van Infor instellen

Kies **Infor MCP servers** en schakel de servers in die u nodig hebt. Welke servers beschikbaar zijn, hangt af van uw Infor-omgeving.

* **Infor LN** geeft toegang tot orders, artikelen en zakenpartners.
* **Infor M3** geeft toegang tot M3-gegevens. Schakel eerst de bijbehorende hulpmiddelen in Infor in.
* Met **Infor IDM** kunt u documenten zoeken.

Klik op **Opslaan**. Iedereen meldt zich aan met een eigen Infor-account. U hebt geen `.ionapi`-bestand nodig.

### Een verbinding verwijderen

Met **Verwijderen** verwijdert u de aanmeldgegevens en instellingen van de Infor-API’s. Om de verbinding opnieuw te gebruiken, moet u deze opnieuw instellen. Als uw organisatie de MCP-servers van Infor gebruikt, blijven deze actief.

## Vertex Tax

Ga naar **Instellingen** → **Integraties met externe partijen** → **Vertex Tax** en volg de instructies op de pagina [Vertex Tax verifiëren](global-settings/document-types/more-settings/vertex-tax-verification.md).
