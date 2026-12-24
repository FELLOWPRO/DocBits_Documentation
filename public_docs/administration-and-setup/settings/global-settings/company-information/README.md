# Bedrijfsinformatie

## Videotutorial: Bedrijf, abonnement en audit

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/company-subscription-audit-admin/v2/nl.mp4" %}
Bedrijfsinformatie, abonnementsplan en auditlogboeken in DocBits
{% endembed %}

De video toont de bedrijfsinformatie en bedrijfsvoorkeuren, het abonnementsplan, de aanmeldingsactiviteit en de auditlogboeken.

<figure><img src="../../../../.gitbook/assets/company-information-page-20261207-nl.png" alt="Pagina Bedrijfsinformatie met de secties Bedrijfsinformatie, Bedrijfsvoorkeuren, E-maildomeinen, Releasekanaal, Tweefactorauthenticatie en Assistenten"><figcaption><p>Instellingen → Organisatie & Toegang → Bedrijfsinformatie. Bij het laden van de pagina is alleen de eerste sectie geopend.</p></figcaption></figure>

**Bedrijfsinformatie** bevat de stamgegevens van uw organisatie en een paar organisatiebrede schakelaars: hoe DocBits aan u wordt geleverd, of een tweede aanmeldfactor vereist is en of de assistenten beschikbaar zijn. U opent de pagina via **Instellingen → Organisatie & Toegang → Bedrijfsinformatie**. Selecteer de kop van een sectie om die uit of in te klappen; bij het laden van de pagina is alleen de eerste sectie geopend, en een documentatiepictogram in de kop van elke sectie leidt naar deze pagina. De eerste twee secties zijn beschikbaar voor iedereen die de pagina kan openen; E-maildomeinen, Releasekanaal, Tweefactorauthenticatie en Assistenten worden alleen aan organisatiebeheerders getoond. Secties met een formulier (Bedrijfsinformatie, Bedrijfsvoorkeuren, Releasekanaal, Tweefactorauthenticatie) hebben een eigen knop **Opslaan**; E-maildomeinen en Assistenten slaan elke actie direct op.

De kleur van de interface (App-kleur) en het abonnementsplan maken **geen** deel meer uit van deze pagina: zie [Gerelateerde instellingen](#gerelateerde-instellingen).

| Sectie | Wat wordt geregeld | Waar het wordt beschreven |
|---|---|---|
| Bedrijfsinformatie | Naam, adres, juridische identificatiegegevens, contactgegevens | hieronder |
| Bedrijfsvoorkeuren | Hoe datums en bedragen worden weergegeven | [Bedrijfsvoorkeuren](company-preferences.md) |
| E-maildomeinen | Welke aanmeldingen automatisch aan deze organisatie worden toegewezen | hieronder |
| Releasekanaal | Alleen hotfixes (Vesta) of nieuwe functies na elke release (Nova) | hieronder |
| Tweefactorauthenticatie | Een tweede aanmeldfactor vereisen voor alle leden | [Twee-factor-authenticatie (Admin)](two-factor-authentication.md) |
| Aanmelden alleen via SSO | Nieuwe SSO-gebruikers beperken tot single sign-on | [Aanmelden alleen via SSO](sso-only-sign-in.md) |
| Assistenten | Schakelaars voor de instellingenassistent, de validatieassistent en de voice-over bij uitlegvideo's | [Instellingenassistent](../../settings-assistant/README.md) |

## Bedrijfsinformatie

Dit onderdeel bevat de kerngegevens van uw bedrijf, gegroepeerd in vier gebieden. Alleen **Naam** is verplicht; als u dit veld leeg laat, verschijnt "Dit veld is verplicht".

### Bedrijfsidentiteit

* **Naam** *(verplicht)*: De juridische naam van uw bedrijf.

### Adres

* **Straat + Nummer**: Het straatadres van uw bedrijf.
* **Postcode**: Postcode.
* **Stad**: Plaatsnaam.
* **Land**: Selecteer uw land in de keuzelijst.

Als u **Verenigde Staten** selecteert, veranderen de adresvelden in **Stad**, **Staat** en **Postcode** in plaats van **Postcode** en **Stad**.

### Juridische informatie

* **Bedrijfs-ID**: Een interne identificatie voor uw bedrijf (de tooltip bij **?** luidt "Internal company identifier").
* **Belastingnummer**: Uw belastingidentificatienummer.
* **Handelsregister-ID**: Uw identificatienummer in het handelsregister.

### Contact

* **Officieel telefoonnummer van het bedrijf**: Het primaire telefoonnummer van uw bedrijf.
* **E-mail**: Het belangrijkste e-mailadres voor officiële communicatie. DocBits controleert de notatie en toont "E-mailadres is ongeldig" als de invoer niet op een e-mailadres lijkt.

Klik na het invoeren of bijwerken van velden op **Opslaan** om uw wijzigingen toe te passen. Een melding bevestigt "Bedrijfsgegevens succesvol bijgewerkt". De **?**-pictogrammen naast de juridische identificatiegegevens tonen korte uitleg bij het veld.

## E-maildomeinen

Organisatiebeheerders kunnen **Instellingen → Organisatie & Toegang → Bedrijfsinformatie → E-maildomeinen** openen om de domeinen te beheren die worden gebruikt voor automatische toewijzing aan een organisatie. Wanneer iemand zich aanmeldt met Microsoft of Google en nog geen lid is van een organisatie, kan DocBits die persoon aan deze organisatie toewijzen als het e-mailadres een van de vermelde domeinen gebruikt. Een domein kan slechts bij één organisatie horen.

Voer in het invoerveld alleen het domein in, zoals `example.com`, en selecteer **Domein toevoegen** of druk op Enter. Het eerste domein dat u toevoegt wordt het primaire domein (gemarkeerd met de badge **Primair**). Als er meer domeinen worden vermeld, gebruikt u **Maak primair** bij een andere rij om het primaire domein te wijzigen, of het prullenbakpictogram (**Domein verwijderen**) om een domein te verwijderen. Er is geen knop Opslaan: elke toevoeging, wijziging en verwijdering gaat direct in. Fouten verschijnen onder het invoerveld: "Dit is geen geldig domein.", "Aan openbare e-maildomeinen (bijv. gmail.com) kan geen domein worden toegewezen." en "Dit domein is al toegewezen aan een organisatie." **Nog geen domeinen toegewezen** betekent dat deze organisatie geen domeinregel heeft.

Controleer voordat u een domein toevoegt welke organisatie nieuwe aanmeldingen moet ontvangen. Om bestaande lidmaatschappen te beheren, gaat u verder bij [Gebruikers](../groups-users-and-permissions/users/README.md).

## Releasekanaal

De sectie **Releasekanaal** (alleen voor organisatiebeheerders) bepaalt hoe deze organisatie DocBits-updates ontvangt. Bovenaan staat de versie die uw organisatie momenteel gebruikt ("Deze organisatie beheert momenteel een API v…"), samen met de badge van het kanaal.

<figure><img src="../../../../.gitbook/assets/company-release-channel-20261207-nl.png" alt="Uitgeklapte sectie Releasekanaal met de versiebanner en de opties Vesta en Nova"><figcaption><p>De sectie Releasekanaal met de versiebanner. Vesta levert alleen hotfixes, Nova levert nieuwe functies na elke release.</p></figcaption></figure>

| Kanaal | U ontvangt | Kies dit wanneer |
|---|---|---|
| **Vesta** | Alleen hotfixes | De organisatie op een beproefde versie moet blijven voor maximale stabiliteit |
| **Nova** | Nieuwe functies na elke release | U bij elke release nieuwe functionaliteit wilt |

Selecteer een kanaal en klik op **Opslaan**. De wijziging gaat binnen een minuut in en DocBits laadt de applicatie opnieuw (ook uw andere geopende tabbladen), zodat het nieuwe kanaal wordt gebruikt. De keuze geldt voor de hele organisatie; stem deze dus af met de mensen die uw DocBits-processen beheren voordat u iets wijzigt. Zie [Release notes](../../../../overview-and-basics/release-notes/README.md) voor de inhoud van elke release.

{% hint style="warning" %}
In sommige omgevingen is het kanaal vergrendeld. Beide opties zijn dan grijs, **Opslaan** is uitgeschakeld en de sectie toont "Het releasekanaal is momenteel vergrendeld voor deze omgeving. Neem contact op met support als je wilt wisselen." Neem in dat geval contact op met DocBits-support.
{% endhint %}

Sommige functies van **Appearance** (organisatiethema's) zijn alleen beschikbaar op het Nova-kanaal; zie [Appearance](../../appearance.md).

## Tweefactorauthenticatie

In de sectie **Tweefactorauthenticatie** kan een organisatiebeheerder verplichten dat elk lid een aanmelding met wachtwoord bevestigt met een tweede factor. Aanmeldingen via single sign-on (SSO) zijn vrijgesteld, omdat de identiteitsprovider MFA al afdwingt. Het paneel **MFA-adoptie** toont hoeveel leden al een tweede factor gebruiken. Als u de verplichting inschakelt, worden wachtwoordaanmeldingen geblokkeerd voor leden zonder tweede factor totdat zij er een hebben ingesteld; zij worden bij hun volgende aanmelding door de registratie geleid. Lees eerst [Twee-factor-authenticatie (Admin)](two-factor-authentication.md).

## Assistenten

De sectie **Assistenten** (alleen voor organisatiebeheerders) heeft drie schakelaars. Elke schakelaar slaat direct op wanneer u hem wijzigt en toont een bevestiging; er is geen knop Opslaan.

| Schakelaar | Wat het doet | Standaard |
|---|---|---|
| **Instellingenassistent** (*Schakel de instellingenassistent in*) | Een chat in het instellingengedeelte die de configuratie van uw organisatie leest en vragen erover beantwoordt. Een wijziging wordt pas doorgevoerd nadat een beheerder een voorbeeld ervan heeft bevestigd. | Uit |
| **Validatieassistent** (*Validatieassistent inschakelen*) | Een chat in de documentvalidatie die uitlegt welke velden het geopende document blokkeren en waarom. Elke gebruiker die een document kan openen, kan de assistent gebruiken; de assistent kan geen instellingen of waarden wijzigen. | Uit |
| **Voice-over bij uitlegvideo's** (*Voice-over voor uitlegvideo's afspelen*) | Laat de uitleg van de validatieassistent met gesproken tekst afspelen. Wanneer uit, worden uitleg stil met ondertitels afgespeeld. | Aan, maar de schakelaar kan alleen worden gewijzigd als de validatieassistent aan staat ("Schakel de validatieassistent in om deze voorkeur te wijzigen.") |

Zie [Instellingenassistent](../../settings-assistant/README.md).

<figure><img src="../../../../.gitbook/assets/company-assistants-20261207-nl.png" alt="Uitgeklapte sectie Assistenten met de schakelaars voor de instellingenassistent, de validatieassistent en de voice-over"><figcaption><p>De sectie Assistenten met de drie schakelaars.</p></figcaption></figure>

## Gerelateerde instellingen

* **Bedrijfsvoorkeuren** (datumpatroon en bedragformaat): [Bedrijfsvoorkeuren](company-preferences.md).
* **App-kleur** (de primaire kleur van de interface) maakt deel uit van **Instellingen → Organisatie & Toegang → Appearance**: [De App-kleur definiëren](defining-app-color-in-company-settings.md) en [Appearance](../../appearance.md).
* **Abonnementsplan en verbruik** hebben een eigen pagina onder **Instellingen → Abonnementsplan** (`/settings/subscriptions`): [Abonnement](../subscription-plan/README.md).

**Welke organisatie is actief?** · [Beheer en overdracht](../../../../practice/50-cases.md#set-9)
