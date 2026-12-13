# Machtigingen activeren

De groepsgebaseerde machtigingen worden met één schakelaar in- of uitgeschakeld: **Activate/de-activate Groups & Permissions**, bovenaan **Settings → Organization & Access → Groups and Permissions**. De schakelaar geldt in één keer voor alle gebruikers van de organisatie en wordt direct opgeslagen, dus wijzig hem weloverwogen.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Zelfstudie Groepen en machtigingen: gebruikersrollen en toegangsrechten instellen en uw werkruimte beveiligen
{% endembed %}

| | Ingeschakeld | Uitgeschakeld |
|---|---|---|
| Groepenlijst op de pagina | Wordt getoond; u kunt groepen maken en machtigingen instellen | Wordt niet getoond |
| Toegang van gebruikers | Gebruikers zonder beheerdersrechten krijgen alleen wat hun groepen toestaan; zit een gebruiker in meerdere groepen, dan geldt de hoogste machtiging per actie | Groepsmachtigingen worden niet toegepast; alle gebruikers hebben volledige toegang |
| Organisatiebeheerders | Nooit beperkt | Nooit beperkt |

## Het machtigingssysteem inschakelen

<figure><img src="../../../../../.gitbook/assets/prior-u009-nl.png" alt="Pagina Groepen en machtigingen met de activeringsschakelaar bovenaan en de lijst met groepen"><figcaption><p>De activeringsschakelaar bovenaan de pagina staat aan; daaronder staan de groepen.</p></figcaption></figure>

* Wanneer het machtigingssysteem is ingeschakeld, worden de toegangsrechten van gebruikers en groepen toegepast.
* Gebruikers krijgen alleen toegang tot wat de machtigingen van hun groepen expliciet toestaan.
* Beheerders beheren de machtigingen per groep en zorgen ervoor dat alleen geautoriseerde personen de gegevens kunnen bekijken of bewerken.

<figure><img src="../../../../../.gitbook/assets/prior-u004-nl.png" alt="Pagina Toegangscontrole van een groep met toegang, lijst, bekijken, bewerken, verwijderen, bulkupdate en goedkeuringsniveaus per documenttype"><figcaption><p>De machtigingenmatrix van een groep (zie <a href="access-control.md">Toegangscontrole</a>). De toegangsniveaus Owner, Everyone en No Access blijven Engelstalig.</p></figcaption></figure>

{% hint style="warning" %}
Richt voordat u het systeem in een live organisatie inschakelt eerst de groepen en hun machtigingen in en test ze met een testgebruiker zonder beheerdersrechten. Een documenttype dat door geen enkele groep is ingeschakeld, is niet beschikbaar voor gebruikers zonder beheerdersrechten. Een gebruiker die in geen enkele groep zit, is op het dashboard beperkt tot de documenten die hij heeft geüpload of die aan hem zijn toegewezen, dus controleer of elke gebruiker in de juiste groep zit.
{% endhint %}

## Gebruikers beperken tot hun eigen of toegewezen documenten

Hiervoor is geen aparte schakelaar. Stel in de [Toegangscontrole](access-control.md) van de groep het bereik van een actie zoals **List** of **View** in op **Owner**, **Assignee** of **Owner & Assignee**. Leden zien of verwerken dan alleen documenten die zij hebben geüpload of die aan hen of aan een van hun groepen zijn toegewezen. Documenten die niemand heeft toegewezen, zijn voor zulke leden onzichtbaar, dus controleer uw toewijzingsproces voordat u deze bereiken gebruikt.

## Het machtigingssysteem uitschakelen

* Wanneer het machtigingssysteem is uitgeschakeld, blijven de groepsinstellingen opgeslagen maar worden ze niet toegepast en hebben alle gebruikers volledige toegang.
* Dit kan nuttig zijn wanneer tijdelijk open samenwerking vereist is.
* Het risico op gegevenslekken of ongeautoriseerde toegang neemt toe, omdat gebruikers mogelijk gevoelige informatie kunnen openen waarvoor ze niet zijn geautoriseerd.

Het in- of uitschakelen van het machtigingssysteem is een belangrijke beslissing op basis van uw beveiligingseisen en de manier waarop uw organisatie werkt. Laat het systeem ingeschakeld waar privacy en toegangscontrole cruciaal zijn. Schakel het alleen tijdelijk en met voorzichtigheid uit.

## Gerelateerde pagina's

* [Toegangscontrole](access-control.md) voor de machtigingenmatrix.
* [Problemen oplossen](troubleshooting.md) als gebruikers geen documenten of acties kunnen zien.

**Hoe activeer ik groepsrechten?** · [Beheer en overdracht](../../../../../practice/50-cases.md#set-9)
