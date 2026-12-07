# Groepen, gebruikers en machtigingen

Deze drie onderdelen beantwoorden drie verschillende vragen: **wie** zich kan aanmelden (Users), **in welk bedrijfsonderdeel** iemand werkt (Sub-Organizations) en **wat** iemand mag doen en zien (Groups and Permissions). U vindt ze alle drie onder **Settings → Organization & Access**.

| Als u wilt… | Open… |
| --- | --- |
| Het account van een persoon toevoegen of bewerken, beheerdersrechten geven of intrekken | **Settings → Organization & Access → Users**; lees [Gebruikers](users/README.md). |
| Personen en documenten per bedrijfsonderdeel scheiden | **Settings → Organization & Access → Sub-Organizations**; lees [Suborganisaties](sub-organizations/README.md). |
| Beheren wat een team per documenttype en veld mag zien en doen | **Settings → Organization & Access → Groups and Permissions**; lees [Groepen en machtigingen](groups-and-permissions/README.md). |

## Video: een groep maken en documenttoegang testen

Terwijl groepsrechten al zijn ingeschakeld, maakt de video een geïsoleerde beoordelaarsgroep en voegt een testgebruiker zonder beheerdersrechten toe. De groep mag toegewezen facturen in de lijst tonen, bekijken en bewerken; verwijderen, bulkwijzigingen en goedkeuringen blijven uitgeschakeld. Na het opslaan en opnieuw openen van de instellingen ziet de gewone gebruiker de toegewezen factuur en ziet hij een niet-toegewezen controledocument niet.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/nl.mp4" %}

[Bekijk met ondertitels](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/nl.html)

## Als een gebruiker een document of actie niet kan zien

Controleer eerst het account en de organisatie van de gebruiker. Controleer daarna de groepsmachtigingen van de gebruiker: zie [Toegangsbeheer](groups-and-permissions/access-control.md) en [Problemen oplossen](groups-and-permissions/troubleshooting.md). Gebruik een testaccount zonder beheerdersrechten om te bevestigen welke toegang een gewone gebruiker daadwerkelijk heeft voordat u een live organisatie wijzigt, want beheerders worden nooit door groepsmachtigingen beperkt. Het in- of uitschakelen van het hele machtigingssysteem wordt beschreven in [Machtigingen activeren](groups-and-permissions/activating-permissions.md).
