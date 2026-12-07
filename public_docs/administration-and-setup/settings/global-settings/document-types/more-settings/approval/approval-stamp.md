# Goedkeuringsstempel

De goedkeuringsstempel markeert een document als goedgekeurd. Is de optie aan en keurt een beoordelaar een document goed, dan plaatst DocBits een stempel op de documentpagina met de naam van de goedkeurder en de datum en tijd van de goedkeuring. Wie het document opent, of de document-PDF die uw workflow produceert, ziet wie het heeft vrijgegeven en wanneer, zonder de goedkeuringsgeschiedenis te openen.

De stempel wordt één keer per document toegevoegd: draagt het document al een goedkeuringsstempel, dan voegt een volgende goedkeuring geen tweede toe. Het is een optionele aanvulling op de [goedkeuringsworkflow](README.md) en staat los van **Tweede goedkeuring** en de [goedkeuringsgeschiedenis](approval-history.md); het inschakelen van de ene schakelt de andere niet in.

## De stempel inschakelen

1. Open **Instellingen → Documentverwerking → Documenttypen**.
2. Selecteer op de kaart van het documenttype, bijvoorbeeld **Factuur**, het **tandwielpictogram** om **Meer instellingen** te openen.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-86-document-type-card-nl-20261031.png" alt="Kaart van het documenttype Factuur met het tandwielpictogram dat Meer instellingen opent"><figcaption><p>Het tandwielpictogram op de kaart van het documenttype opent Meer instellingen.</p></figcaption></figure>

3. Klap **Goedkeuring en afwijzing** uit en schakel **Goedkeuringsstempel** in. De schakelaar staat naast **Goedkeuren vóór export**, **Tweede goedkeuring** en **Goedkeuringsgeschiedenis**. De instelling wordt opgeslagen zodra u de schakelaar omzet en geldt alleen voor dit documenttype.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-86-approval-stamp-panel-nl-20261031.png" alt="Kaart Goedkeuring en afwijzing met de schakelaar Goedkeuringsstempel naast de andere goedkeuringsopties"><figcaption><p>De kaart Goedkeuring en afwijzing. Goedkeuringsstempel is hier uitgeschakeld.</p></figcaption></figure>

De stempel wordt geplaatst wanneer een document wordt goedgekeurd en verschijnt dus alleen bij documenten die een goedkeuringsstap doorlopen.

## Wat te controleren

* Keur een testdocument van dit type goed met een bevoegd account, open het opnieuw en controleer of de stempel de verwachte naam en datum toont.
* Downloadt of exporteert uw proces het document als PDF, controleer dan ook dat bestand, omdat de PDF die uw workflow gebruikt bepaalt of de stempel daar zichtbaar is.
* Ontbreekt de stempel, controleer dan het documenttype, de goedkeuringsstatus van het document en de schakelaar.

{% hint style="info" %}
De stempel bevat de naam van de goedkeurende gebruiker. Houd hier rekening mee voordat u goedgekeurde documenten met externe partijen deelt.
{% endhint %}
