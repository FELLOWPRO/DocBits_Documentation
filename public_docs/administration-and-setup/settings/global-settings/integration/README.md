# Integratie en SSO

Op de pagina **Integration & SSO** geven beheerders andere systemen en identiteitsproviders toegang tot DocBits: **API keys** geven scripts, uw ERP of partnerapplicaties toegang zonder dat een gebruiker inlogt, en **single sign-on (SSO)** laat uw gebruikers inloggen met de bedrijfslogin. U opent de pagina onder **Settings → System & Administration → Integration & SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t010-en.png" alt="Integration and SSO page with the sections API Key, ID, SSO Service Provider Settings and Identity Service Provider Settings"><figcaption><p>De pagina Integration & SSO.</p></figcaption></figure>

| Sectie op de pagina | Waarvoor hij dient | Details |
|---|---|---|
| **API Key** | De sleutels maken, een naam geven, bewerken, intrekken en verwijderen die andere systemen gebruiken om de DocBits API aan te roepen | [API keys beheren](api-key-management.md), [API-aanroepen en voorbeelden](api-calls-and-examples.md) |
| **ID** | Toont uw **Org ID** en de **Sub Org ID** van de suborganisatie waarin u werkt. U heeft ze nodig wanneer u de supportafdeling contacteert of wanneer een integratie om uw organisatie vraagt | hieronder |
| **SSO Service Provider Settings** | De DocBits-waarden (Entity ID, SSO Url, SLO Url, certificaat, metadata) die u aan uw identiteitsprovider geeft. Zichtbaar voor beheerders | [Single Sign-On (SSO) configureren](configuring-single-sign-on-sso/README.md) |
| **Identity Service Provider Settings** | Waar u de Tenant ID invoert en de metadata-XML van uw identiteitsprovider uploadt. Zichtbaar voor beheerders | [Identity Service Provider configureren](identity-service-provider-configuration.md) |

## ID

| Veld | Beschrijving |
|-------|-------------|
| **Org ID** | De unieke identificatie van uw organisatie. |
| **Sub Org ID** | De ID van de suborganisatie die momenteel is geselecteerd. Deze verandert wanneer u van suborganisatie wisselt. |

## Een integratie plannen

Bepaal voordat u een integratie configureert welke systemen gegevens moeten uitwisselen en welke workflows u wilt automatiseren. Gebruik één API key per systeem, zodat u er één kunt uitschakelen zonder de andere te storen. Zie [API keys beheren](api-key-management.md) en [Veelvoorkomende problemen oplossen](troubleshooting-common-issues.md).
