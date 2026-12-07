# Acties gebruiken

Het menu **Actions** van een subtype biedt ook **Copy** en **Delete**. Open het via **Settings → Document Processing → Document Types → Document Sub Types**, in de rij van het subtype. De overige onderdelen (**Fields**, **Layout Builder**, **Scripts**) worden beschreven in [Subtypen configureren](configure-subtypes.md).

## Een subtype kopiëren

Gebruik **Copy** wanneer een nieuw subtype moet beginnen vanuit een bestaand subtype, bijvoorbeeld een tweede leveranciersvariant met kleine verschillen.

1. Open in de rij van het subtype **Actions** en selecteer **Copy**.
2. Laat in het venster **Clone Sub Document Type** de voorgestelde naam staan (deze eindigt op `_copy`) of voer een duidelijkere naam in.
3. Selecteer **Save** om de kopie aan te maken, of **Cancel** om te sluiten zonder een kopie te maken.

De kopie begint met de velden, veldinstellingen en lay-outs van het origineel. Scripts worden **niet** gekopieerd; koppel ze opnieuw aan de kopie onder **Scripts**. De titel van de kopie is aanvankelijk gelijk aan de naam, dus wijzig deze onder **Edit** als u een andere weergavenaam wilt. Wijzigingen aan de kopie veranderen het origineel niet.

## Een subtype verwijderen

1. Open in de rij van het subtype **Actions** en selecteer **Delete**.
2. Bevestig de melding **Are you sure?** met **Delete**.

{% hint style="warning" %}
Verwijderen verwijdert alleen het subtype zelf; het bovenliggende documenttype en de bijbehorende documenten worden niet verwijderd. Verwijder een subtype alleen wanneer het niet meer nodig is en controleer vooraf of documenten of leveranciers het nog gebruiken. In de interface is geen ongedaan maken mogelijk; wilt u alleen iets uitproberen, gebruik dan **Copy** en werk op de kopie.
{% endhint %}
