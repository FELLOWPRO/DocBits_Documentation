# Integratie en SSO

Op de pagina **Integration & SSO** laten beheerders andere systemen en identiteitsproviders verbinding maken met DocBits: met **API-sleutels** krijgen scripts, uw ERP of partnerapplicaties toegang zonder dat een gebruiker inlogt, en met **single sign-on (SSO)** melden uw gebruikers zich aan met het bedrijfsaccount. U opent de pagina onder **Settings → System & Administration → Integration & SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t010-nl.png" alt="Pagina Integration & SSO met de secties API Key, ID, SSO Service Provider Settings en Identity Service Provider Settings. De sectie ID bevat organisatie-ID's; het gaat niet om een identiteitsdocument."><figcaption><p>De pagina Integration & SSO.</p></figcaption></figure>

| Sectie op de pagina | Waarvoor | Details |
|---|---|---|
| **API Key** | De sleutels maken, benoemen, bewerken, intrekken en verwijderen die andere systemen gebruiken om de DocBits-API aan te roepen | [API-sleutels beheren](api-key-management.md), [API-aanroepen en voorbeelden](api-calls-and-examples.md) |
| **ID** | Toont uw **Org ID** en de **Sub Org ID** van de suborganisatie waarin u werkt. U hebt ze nodig wanneer u contact opneemt met support of wanneer een integratie om uw organisatie vraagt | hieronder |
| **SSO Service Provider Settings** | De DocBits-waarden (Entity ID, SSO Url, SLO Url, certificaat, metadata) die u aan uw identiteitsprovider geeft. Zichtbaar voor beheerders | [Single Sign-On (SSO) configureren](configuring-single-sign-on-sso/README.md) |
| **Identity Service Provider Settings** | Hier voert u de Tenant ID in en uploadt u het metadata-XML van uw identiteitsprovider. Zichtbaar voor beheerders | [Configuratie van de identiteitsserviceprovider](identity-service-provider-configuration.md) |

## ID

| Veld | Beschrijving |
|-------|-------------|
| **Org ID** | De unieke identificatie van uw organisatie. |
| **Sub Org ID** | De ID van de momenteel geselecteerde suborganisatie. Deze verandert wanneer u naar een andere suborganisatie overschakelt. |

## Een integratie plannen

Bepaal voordat u een integratie configureert welke systemen gegevens moeten uitwisselen en welke workflows u wilt automatiseren. Gebruik één API-sleutel per systeem, zodat u er één kunt uitschakelen zonder de andere te storen. Zie [Veelvoorkomende problemen oplossen](troubleshooting-common-issues.md).
