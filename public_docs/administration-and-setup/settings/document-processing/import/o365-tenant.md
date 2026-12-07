# Een Microsoft 365-postvak koppelen met uw eigen Entra-app (Tenant)

Gebruik deze handleiding om een postvak van de organisatie in Microsoft 365 te koppelen via een Microsoft Entra-toepassing die u zelf registreert en beheert (**OAuth Office365 - Tenant**). Dit verschilt van de standaardoptie **OAuth Office365**, waarbij een gebruiker zich met een apparaatcode aanmeldt en geen eigen Entra-toepassing nodig is; zie [Importeren](README.md#nieuwe-oauth-office365-verbinding-toevoegen). Een beheerder heeft toegang nodig tot de beoogde Entra-tenant en de bijbehorende DocBits-organisatie. Spreek het postvak, de documentbestemming en de eigenaar van de inloggegevens af voordat u de import inschakelt.

## 1. De Entra-toepassing voorbereiden <a href="#register-app-on-azure-a-d" id="register-app-on-azure-a-d"></a>

Open in het [Microsoft Entra-beheercentrum](https://entra.microsoft.com/) in de beoogde tenant **Identity → Applications → App registrations → New registration**. Kies een herkenbare naam en het accounttype dat uw identiteitsbeheerder heeft goedgekeurd. Een toepassing die alleen binnen uw organisatie wordt gebruikt, gebruikt normaal gesproken de optie voor één tenant. Noteer de **Directory (tenant) ID** en de **Application (client) ID**. Volg voor de stappen in de portal de [actuele registratie-instructies](https://learn.microsoft.com/en-us/graph/auth-register-app-v2) van Microsoft.

Het DocBits-tenantformulier vraagt om een clientgeheim. Maak onder **Certificates & secrets** het geheim aan volgens het goedgekeurde verloopbeleid en noteer de **Value** zolang die beschikbaar is. Bewaar het veilig en wijs de verantwoordelijkheid voor vernieuwing vóór het verlopen toe. Voer deze Value in bij **Client App Value** in DocBits. Houd geheimen buiten schermafbeeldingen, tickets en documentatie.

Laat publiekeclientstromen uitgeschakeld voor deze op een geheim gebaseerde opzet, tenzij uw identiteitsbeheerder een afzonderlijke eis heeft vastgesteld. De [richtlijnen van Microsoft over clienttypen](https://learn.microsoft.com/en-us/entra/identity-platform/msal-client-applications) leggen uit waarom publieke clienttoepassingen applicatiegeheimen niet veilig kunnen bewaren.

## 2. Machtiging en postvakbereik goedkeuren

Laat de Microsoft 365-beheerder de e-mailbewerkingen en het postvakbereik voor deze toepassing goedkeuren. De Microsoft Graph-**applicatiemachtiging Mail.ReadWrite** staat toegang tot en wijzigingen van e-mail toe zonder aangemelde gebruiker en vereist toestemming van een beheerder. Mail.ReadWrite geeft geen toestemming om e-mail te verzenden; voor verzendfuncties is een afzonderlijke beoordeling van machtigingen nodig.

{% hint style="warning" %}
Een niet-afgebakende applicatietoekenning van Mail.ReadWrite geldt voor postvakken in de hele organisatie. Beperk deze tot het beoogde postvak voordat u de bron inschakelt.
{% endhint %}

Zie de [naslag van Microsoft Graph-machtigingen](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadwrite).

Beoordeel beperkte postvaktoegang samen met de Exchange-beheerder aan de hand van [RBAC for Applications](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac). Entra-machtigingstoekenningen en Exchange-RBAC-toekenningen worden gecombineerd: een afgebakende RBAC-toekenning alleen maakt een bestaande tenantbrede Entra-toekenning niet smaller. Laat de beheerder de effectieve toegang tot het beoogde postvak bevestigen voordat u de bron inschakelt.

## 3. De DocBits-tenantverbinding configureren

Open in de beoogde DocBits-organisatie **Settings** → **Document Processing** → **Import** → **Email Import** en selecteer **New**.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-overview-en-20261030.png" alt="Sectie Email Import met New, de besturing voor het importlogboek en de tabelkoppen; tabelgegevens en het gegenereerde inkomende adres zijn afgedekt."><figcaption><p>New opent de e-mailinstallatiewizard. Bestaande tabelgegevens en het gegenereerde inkomende adres zijn in deze documentatieafbeelding afgedekt.</p></figcaption></figure>

Selecteer **OAuth Office365 - Tenant** onder **Protocol** en kies **Document Routing** voor de beoogde bestemming. Vul de tenantvelden in die uw beheerder aanlevert:

| DocBits-veld     | Invoer                                                                |
| ---------------- | --------------------------------------------------------------------- |
| Tenant ID        | Directory (tenant) ID van de beoogde Entra-tenant.                    |
| Client App ID    | Application (client) ID van de geregistreerde toepassing.             |
| Client App Value | De Value van het clientgeheim uit die registratie.                    |
| Tenant Type      | De cloudomgeving van de tenant, bijvoorbeeld Commercial of GCC High. Kies de waarde die bij uw Microsoft 365-cloud past; de vervolgkeuzelijst in DocBits toont de beschikbare typen. |

<figure><img src="../../../../.gitbook/assets/dbdc-198-email-tenant-wizard-en-20261030.png" alt="Wizard met OAuth Office365 - Tenant, DocBits-routering, drie lege velden voor inloggegevens, tenanttype Commercial, Test connection en Save."><figcaption><p>De Tenant-variant heeft een eigen formulier voor inloggegevens. Dit voorbeeld gebruikt de DocBits-route en het tenanttype Commercial; alle drie de velden voor inloggegevens zijn leeg. Test connection en Save zijn voor deze documentatieopname niet gebruikt.</p></figcaption></figure>

Gebruik **Test connection** met de geautoriseerde tenantgegevens vóór **Save**. Testen maakt contact met de geconfigureerde dienst; Save verzendt de tenantconfiguratie. Een geslaagde verbindingstest bewijst niet dat een bericht of document is geïmporteerd. Als u het formulier alleen bekijkt, gebruik dan **Cancel** of de sluitknop.

## 4. De opgeslagen bron controleren

Gebruik voor een geautoriseerde uitrol een aangewezen testpostvak en een onschuldige voorbeeldbijlage. Stuur na het opslaan van de bron een testbericht naar dat postvak, controleer de lijst Email Import en de importlogboeken en bevestig dat het document op de gekozen bestemming aankomt. Bespreek zo nodig opties voor gedeelde postvakken en het verplaatsen van berichten met de beheerder. Leg de route, het postvak en de eigenaar van het verlopen van het geheim vast in het interne runbook, zonder het geheim.
