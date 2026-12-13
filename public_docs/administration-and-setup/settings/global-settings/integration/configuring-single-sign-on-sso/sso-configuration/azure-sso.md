---
description: Meld u bij DocBits aan via Microsoft Entra ID met SAML single sign-on.
---

# Microsoft Entra SSO

Gebruik deze handleiding als uw organisatie wil dat gebruikers zich via Microsoft Entra ID bij DocBits aanmelden. U hebt een beheerder nodig voor zowel DocBits als de Microsoft Entra-tenant. Test met één toegewezen gebruiker voordat u de aanmelding voor iedereen wijzigt.

## 1. De gegevens van de DocBits-serviceprovider ophalen

Open in DocBits **Settings → System & Administration → Integration & SSO**. Kies onder **SSO Service Provider Settings** de optie **Download Metadata** om de XML-metadata van de serviceprovider te verkrijgen. Deze bevat de Entity ID, de Assertion Consumer Service-URL (ACS) en de single logout-URL die voor de Entra-configuratie nodig zijn. **Download Certificate** levert het DocBits-certificaat als uw identiteitsprovider daarom vraagt. Gebruik het bestand van uw eigen organisatie en omgeving; de afbeelding verbergt organisatiespecifieke waarden.

De kopieerknoppen naast **Entity ID**, **SSO Url** en **SLO Url** kopiëren de getoonde waarden. Vergelijk voordat u ze gebruikt elk volledig adres met de gedownloade XML. Wijkt een waarde af, gebruik dan de overeenkomende metadatawaarde en meld de afwijking. Behoud het volledige schema, de host en het pad, inclusief een eventueel padvoorvoegsel.

<figure><img src="../../../../../../.gitbook/assets/site-extra-sso-settings-nl.png" alt="DocBits-instellingen voor Integration & SSO met Entity ID, SSO- en SLO-URL's en de download van metadata en certificaat"><figcaption><p>DocBits SSO-instellingen: bekijk de waarden van de serviceprovider of download de metadata en het certificaat hierboven; selecteer de XML van de identiteitsprovider en configureer die hieronder. Organisatiespecifieke waarden zijn verborgen.</p></figcaption></figure>

## 2. De Microsoft Entra-toepassing aanmaken

Maak in het [Microsoft Entra-beheercentrum](https://entra.microsoft.com/) een **Enterprise application** aan met **New application → Create your own application** en de optie voor toepassingen buiten de galerij. Open **Single sign-on → SAML**. Gebruik bij **Basic SAML Configuration** de Entity ID uit de DocBits-metadata (`EntityDescriptor` → `entityID`) als Microsoft **Identifier (Entity ID)**. Gebruik het ACS-adres (`AssertionConsumerService` → `Location`) als **Reply URL (ACS URL)**. Stel de logout-URL uit `SingleLogoutService` → `Location` in als uw configuratie die vereist. Controleer een eventuele extra aanmeld-URL en de vereisten voor claims met uw identiteitsbeheerder.

Wijs onder **Users and groups** een testgebruiker of -groep toe. De [actuele handleiding van Microsoft voor SAML-instelling en gebruikerstoewijzing](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso) toont de stappen in de Entra-portal en legt deze velden uit. Microsoft onderhoudt de schermafbeeldingen van de Entra-portal.

## 3. Microsoft-metadata in DocBits importeren

Download in de SAML-instelling van de Entra-toepassing de **Federation Metadata XML**. Microsoft documenteert dit bestand in zijn [handleiding voor federatiemetadata](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso-rpsts#download-metadata-and-certificates-from-microsoft-entra). Ga in DocBits terug naar **Settings → System & Administration → Integration & SSO → Identity Service Provider Settings**. Voer de Microsoft **Tenant ID** in. Gebruik in de rij **Upload file** de knop **Import** om het Federation Metadata XML-bestand te selecteren en selecteer daarna **Configure** om het te uploaden en op te slaan. Selecteer het XML-bestand voordat u **Configure** kiest; een Tenant ID alleen is niet voldoende. Houd een werkende beheerdersaanmelding beschikbaar terwijl u SSO test.

## 4. De aanmelding testen

Vraag de toegewezen testgebruiker een nieuwe browsersessie te starten en zich aan te melden via het geconfigureerde Microsoft-account. Controleer of de gebruiker in de bedoelde DocBits-organisatie terechtkomt en de verwachte toegang heeft. Mislukt de aanmelding, vergelijk dan de Entity ID, de ACS-URL, de tenant, de toewijzingen, de claims en de metadata in beide systemen voordat u de configuratie wijzigt.

**Gerelateerde handleidingen** · [Single Sign-On (SSO) configureren](../README.md) · [DocBits met Infor-SSO verbinden](../../../../../../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md)
