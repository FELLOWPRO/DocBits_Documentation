# Problemen met toegangscontrole en machtigingen oplossen

Gebruik deze pagina wanneer gebruikers onverwachte beperkingen melden, zoals ontbrekende documenten, velden die niet kunnen worden bewerkt of geweigerde acties. Werk eerst de snelle tabel af en daarna de checklist.

## Snelle tabel

| Wat de gebruiker meldt | Controleer eerst |
|---|---|
| "Ik zie geen enkel document van een type" | Het documenttype is **Enabled** voor een van de groepen van de gebruiker en **List** en **View** staan niet op **No Access** ([stap 3](#3-bekijk-de-toegangsmachtigingen-van-de-groep)) |
| "Ik zie sommige documenten wel en andere niet" | Het bereik **Owner** of **Assignee** van **List**/**View** en of het document aan de gebruiker is toegewezen ([stap 5](#5-controleer-documenttoewijzingen)) |
| "Ik kan een veld niet bewerken" | Het veldniveau is **Read Only** of **No Access** ([stap 4](#4-bevestig-machtigingen-op-veldniveau)) |
| "Ik kan niet goedkeuren" | **First/Second Approval** is ingesteld en **Edit** en **View** zijn ook verleend ([Toegangscontrole](access-control.md#goedkeuring-vereist-ook-bewerken)) |
| "Voor niemand is iets beperkt" | De schakelaar Groups & Permissions staat uit, of de gebruiker is beheerder ([stap 1](#1-controleer-of-groepen-en-machtigingen-aan-staat)) |

## 1. Controleer of Groepen en machtigingen aan staat

Toegangscontrole wordt alleen toegepast zolang het groepssysteem is ingeschakeld.

* Open **Settings → Organization & Access → Groups and Permissions**.
* Controleer of de schakelaar **Activate/de-activate Groups & Permissions** bovenaan aan staat.
* Als hij uit staat, worden groepsmachtigingen niet toegepast. Bedenk ook dat **organisatiebeheerders Toegangscontrole altijd omzeilen**, dus test met een gebruiker zonder beheerdersrechten.

## 2. Controleer groepstoewijzingen

* Selecteer op **Settings → Organization & Access → Groups and Permissions** de groep in de navigator.
* Bevestig dat de gebruiker lid is van de verwachte groep.
* Een gebruiker die in geen enkele groep zit, is beperkt tot de documenten die hij heeft geüpload of die aan hem zijn toegewezen. Zit de gebruiker in meerdere groepen, dan geldt de hoogste machtiging per actie.

## 3. Bekijk de toegangsmachtigingen van de groep

Toegang wordt verleend per documenttype en per actie.

* Open het menu **⋮** van de groep en kies **Manage Access Control**.
* Controleer het documenttype (bijvoorbeeld Invoice of Purchase Order): staat de badge **Access** op **ENABLED**? Nieuwe documenttypen beginnen als **Disabled** met **No Access**.
* Controleer de acties **List**, **View**, **Edit**, **Delete**, **Mass Update**, **First Approval** en **Second Approval**.
* Controleer het bereik van elke actie: **No Access**, **Everyone**, **Owner**, **Assignee** of **Owner & Assignee**. Een bereik **Owner** of **Assignee** werkt alleen voor documenten die de gebruiker heeft geüpload of die aan hem zijn toegewezen.

## 4. Bevestig machtigingen op veldniveau

* Klik in de Toegangscontrole van de groep op de rij van het documenttype en open het paneel **Field Permissions**.
* Controleer of het veld **Read/Write**, **Read Only**, **Approval** of **No Access** is. Pas het aan volgens de rol van de gebruiker.

## 5. Controleer documenttoewijzingen

Als een actie op **Owner**, **Assignee** of **Owner & Assignee** staat, zien of verwerken gebruikers alleen documenten die ze hebben geüpload of die aan hen of aan een van hun groepen zijn toegewezen. Open het document als beheerder en controleer of wijzig de toewijzing in de detailweergave van het document. Zie [Machtigingen activeren](activating-permissions.md#gebruikers-beperken-tot-hun-eigen-of-toegewezen-documenten).

## 6. Vergelijk met een gebruiker bij wie het werkt

Meld u aan als een gebruiker uit een groep met bevestigde toegang en vergelijk welke documenten en acties beschikbaar zijn. Zo ziet u of het probleem specifiek is voor één gebruiker, één groep of de hele organisatie.

## 7. Wijzig machtigingen zorgvuldig

Als machtigingen onlangs zijn gewijzigd of gebruikers tussen groepen zijn verplaatst, controleer dan of de instellingen voor Toegangscontrole nog overeenkomen met de nieuwe groepsindeling.

{% hint style="warning" %}
Experimenteer niet met brede machtigingen op een live groep. Maak een testgroep en een testgebruiker om wijzigingen uit te proberen, of gebruik een testorganisatie, want een groep met brede machtigingen geeft haar leden toegang tot echte documenten.
{% endhint %}

**Waarom kan ik wel lezen maar niet goedkeuren?** · [Verbindingen en rechten](../../../../../practice/50-cases.md#set-4)
