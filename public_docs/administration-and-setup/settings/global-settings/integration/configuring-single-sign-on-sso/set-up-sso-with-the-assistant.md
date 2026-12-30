---
description: >-
  Laat de Instellingenassistent u door de SSO-configuratie leiden: waarden,
  bestanden, een echte testaanmelding en desgewenst daarna strenger aanmelden.
---

# SSO instellen met de Instellingenassistent

De Instellingenassistent leidt u stap voor stap door single sign-on (SSO). Hij toont de DocBits-waarden die u bij uw identiteitsprovider nodig hebt, controleert het bestand dat u terugkrijgt, wacht op een echte testaanmelding en biedt daarna aan de aanmelding te beveiligen. U bevestigt elke stap die u bij de provider uitvoert. DocBits wijzigt niets vóór uw klik.

Doet u het liever handmatig? Zie [Single Sign-On (SSO) configureren](README.md).

## Voordat u begint

* U bent beheerder van uw organisatie in DocBits.
* U, of een collega, hebt beheerderstoegang tot de identiteitsprovider: Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID of een andere SAML 2.0-provider.
* U hebt een testgebruiker met **hetzelfde e-mailadres** in DocBits en bij de provider.

## De configuratie starten

Open de Instellingenassistent en vraag bijvoorbeeld:

* "SSO instellen"
* "Hoe koppel ik Infor SSO?"
* "Gebruikers moeten zich alleen nog met SSO aanmelden"

Klik daarna onder het antwoord op **SSO stap voor stap instellen**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-chat-20261223-nl.png" alt="Antwoord van de Instellingenassistent op een SSO-vraag met de knop SSO stap voor stap instellen"><figcaption><p>De assistent biedt de begeleide configuratie onder zijn antwoord aan.</p></figcaption></figure>

U kunt ook **Settings → System & Administration → Integration & SSO** openen en op **SSO instellen met de assistent** klikken. Het snelst gaat het zo: typ `/sso` in de chat, dan opent de configuratie meteen.

De assistent vraagt u te bevestigen wat u bij de provider hebt gedaan en markeert elke voltooide stap met een vinkje. Klik op een voltooide stap om die opnieuw te bekijken. U kunt op elk moment stoppen: de assistent gaat verder bij de stap waar u was gebleven.

{% hint style="info" %}
Ziet u _De SSO-configuratie is voor deze organisatie nog niet beschikbaar_, gebruik dan de [handmatige handleiding](README.md).
{% endhint %}

## Voorbeeld: Infor OS Portal V2 koppelen

In dit voorbeeld is Anna de beheerder van een demobedrijf en Ben de testgebruiker.

### 1. De provider kiezen

Selecteer **Infor OS Portal V2** en klik op **Volgende**. Alle volgende stappen, veldnamen en menupaden hangen van deze keuze af.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-provider-20261223-nl.png" alt="Providerkeuze met Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID en Een andere SAML-provider"><figcaption><p>Kies de identiteitsprovider van uw organisatie.</p></figcaption></figure>

### 2. De waarden uit DocBits halen

De assistent toont de **Entity ID**, de **SSO URL** en de **SLO URL** van uw organisatie en biedt het certificaat en de metadata als bestanden aan.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-values-20261223-nl.png" alt="DocBits-waarden met Entity ID, SSO URL en SLO URL en de links Certificaat downloaden en Metadata downloaden"><figcaption><p>De DocBits-waarden en bestanden voor uw provider.</p></figcaption></figure>

### 3. DocBits in Infor aanmaken

De assistent noemt het menupad in Infor en toont elk veld met de bijbehorende waarde. Kopieer elke waarde naar het veld met dezelfde naam en gebruik het gedownloade certificaat als **Signing Certificate**. Is de serviceprovider in Infor opgeslagen, klik dan op **Ja, aangemaakt**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-register-20261223-nl.png" alt="Tabel met de Infor-velden, de DocBits-waarde voor elk veld en kopieerknoppen, met de helptekst geopend"><figcaption><p>Elk Infor-veld met zijn DocBits-waarde. <strong>Ik heb hulp nodig</strong> opent een uitleg.</p></figcaption></figure>

{% hint style="info" %}
De veldnamen en menupaden staan in het Engels, zoals de provider ze gebruikt. Onder elk veld leest u wat het betekent.
{% endhint %}

### 4. De metadata in Infor exporteren

Open in Infor de opgeslagen serviceprovider en kies **View → Export SAML Metadata**. Sla het bestand op en klik op **Ja, geëxporteerd**.

### 5. De metadata naar DocBits uploaden

Voer de **Tenant-ID** in en kies het bestand uit stap 4. DocBits controleert het bestand en toont de uitgever, het aanmeldadres en de vervaldatum van het certificaat. Klik op **Metadata opslaan** als ze kloppen.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-upload-20261223-nl.png" alt="Resultaat van de bestandscontrole met uitgever, aanmeldadres en vervaldatum van het certificaat, en de knop Metadata opslaan"><figcaption><p>DocBits controleert het bestand voordat u het opslaat.</p></figcaption></figure>

Kiest u het verkeerde bestand, dan zegt de assistent dat. De meest voorkomende verwisseling is het DocBits-bestand uit stap 2:

<figure><img src="../../../../../.gitbook/assets/sso-assistant-wrong-file-20261223-nl.png" alt="Melding dat het gekozen bestand het DocBits-bestand uit stap 2 is en dat de metadata van de provider nodig is"><figcaption><p>Het DocBits-bestand is gekozen in plaats van het Infor-bestand.</p></figcaption></figure>

U kunt het uploaden 15 minuten lang terugdraaien met **Ongedaan maken**.

### 6. SSO-domein

Het SSO-domein is het deel van de e-mailadressen van uw gebruikers na de @, bijvoorbeeld _bedrijf.nl_. **DocBits voert het in en bevestigt het**, dus deze stap houdt u niet op. Ontbreekt het domein, neem dan contact op met DocBits-support.

### 7. De testgebruiker toewijzen

Geef Ben in Infor toegang tot DocBits en klik op **Ja, toegewezen**.

### 8. De aanmelding testen

Kopieer de aanmeldlink en open die in een **privévenster**, zodat uw eigen sessie open blijft. Ben meldt zich aan met de bedrijfsaanmelding. De assistent merkt de aanmelding vanzelf op.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-test-20261223-nl.png" alt="Teststap met de aanmeldlink en de melding dat de assistent op de testaanmelding wacht"><figcaption><p>De assistent wacht op een echte aanmelding.</p></figcaption></figure>

Komt er binnen vijf minuten geen aanmelding binnen, dan noemt de assistent de gebruikelijke oorzaken. Zie [Als de test niet lukt](#als-de-test-niet-lukt).

### 9. De portaaltegel toevoegen (optioneel)

Alleen voor Infor OS Portal V2: voeg DocBits toe als tegel. Gebruik het normale DocBits-adres, niet de SSO URL. Hebt u geen tegel nodig, klik dan op **Doorgaan (toegevoegd of niet nodig)**.

### 10. Het resultaat bevestigen

De assistent toont wie zich heeft aangemeld en wanneer. Klopt dat, klik dan op **Ja, dat klopt**. SSO is nu ingesteld.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-confirm-20261223-nl.png" alt="Bevestiging dat SSO werkt, met de naam van de testgebruiker en het tijdstip van de aanmelding"><figcaption><p>De testaanmelding is binnengekomen.</p></figcaption></figure>

## De aanmelding beveiligen

Na de bevestiging biedt de assistent vier punten aan. Elk punt is optioneel.

| Punt | Wat het doet |
|---|---|
| **Noodbeheerders** | Toont welke beheerders zich nog met een wachtwoord kunnen aanmelden. Er moet er minstens één overblijven, zodat u DocBits kunt bereiken als uw provider niet beschikbaar is. |
| **Alleen SSO** | De geselecteerde gebruikers kunnen geen wachtwoord meer gebruiken. |
| **Nieuwe gebruikers** | Nieuwe gebruikers die zich met SSO aanmelden, mogen vanaf het begin alleen SSO gebruiken. |
| **Tweefactorverplichting** | Gebruikers moeten tweefactorauthenticatie instellen. |

**Voorbeeld.** Anna wil dat iedereen behalve de noodbeheerders alleen nog SSO gebruikt:

1. Onder **Alleen SSO** klikt ze op **Omschakelen**. De noodbeheerders zijn al aangevinkt: een vinkje betekent dat de gebruiker het wachtwoord **behoudt**.
2. Ze klikt op **Voorbeeld**. De assistent toont elke gebruiker die wordt omgeschakeld en zegt waarom een gebruiker niet kan worden omgeschakeld, bijvoorbeeld omdat de gebruiker ook bij een andere organisatie hoort.
3. Ze klikt op **Ja, uitvoeren**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-secure-20261223-nl.png" alt="De vier punten voor een veilige aanmelding met een voorbeeld dat twee gebruikers omschakelt naar alleen SSO"><figcaption><p>Het voorbeeld noemt elke gebruiker voordat er iets verandert.</p></figcaption></figure>

{% hint style="warning" %}
Gebruikers die u naar alleen SSO omschakelt, worden direct afgemeld. Daarna melden ze zich aan via uw identiteitsprovider.
{% endhint %}

U kunt de wijziging 15 minuten lang terugdraaien met **Ongedaan maken**. Daarna wijzigt u afzonderlijke gebruikers zoals beschreven in [Aanmelden alleen via SSO](../../company-information/sso-only-sign-in.md).

Aan het einde toont de assistent een overzicht van wat actief is en wat nog open staat.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-summary-20261223-nl.png" alt="SSO-overzicht met het aantal gebruikers met alleen SSO, de noodbeheerders en de instelling voor nieuwe gebruikers"><figcaption><p>Het overzicht aan het einde van de configuratie.</p></figcaption></figure>

## Verschillen bij andere providers

| Provider | Wat anders is |
|---|---|
| Infor Ming.le Portal V1 | Het menupad in stap 3 is **User Management → Security Administration → Service Provider**. Er is geen tegelstap. |
| Microsoft Entra ID | U maakt een bedrijfstoepassing met SAML-aanmelding. In stap 4 downloadt u **Federation Metadata XML**. Er is geen tegelstap. |
| Een andere SAML-provider | Veldnamen kunnen afwijken. Zoek naar "IdP metadata" of "SAML metadata" om het bestand voor stap 5 te krijgen. |

## Als de test niet lukt

| Oorzaak | Wat u doet |
|---|---|
| De SSO URL en de SLO URL zijn verwisseld | Vergelijk beide velden bij de provider met stap 3. |
| Het verkeerde bestand is geüpload | Klik op **Ander metadatabestand uploaden** en kies het bestand van de provider. |
| Het e-mailadres is anders | Gebruik voor de gebruiker in DocBits en bij de provider hetzelfde adres. |
| De gebruiker is niet toegewezen | Geef de gebruiker bij de provider toegang tot DocBits. |

## Gerelateerde pagina's

* [Single Sign-On (SSO) configureren](README.md)
* [Aanmelden alleen via SSO](../../company-information/sso-only-sign-in.md)
* [Instellingenassistent: wat de chat kan doen](../../../settings-assistant/settings-assistant-chat.md)
