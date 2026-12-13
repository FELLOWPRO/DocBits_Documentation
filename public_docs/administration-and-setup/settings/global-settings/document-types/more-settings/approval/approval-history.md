# Goedkeuringsgeschiedenis

De goedkeuringsgeschiedenis toont hoe een document door de [goedkeuringsworkflow](README.md) is gegaan: wie het heeft goedgekeurd of afgewezen, wanneer en met welke notitie. Ze beantwoordt de auditvraag "wie heeft dit document vrijgegeven?" rechtstreeks in het document, zonder in logboeken te zoeken.

## Wat gebruikers zien

Met de optie aan bieden het goedkeuringsscherm en de veldvalidatie de goedkeuringsgeschiedenis van het document aan. Het is een tijdlijn met één vermelding per beslissing:

* de naam van de beoordelaar, met de groep waaraan het document was toegewezen,
* de datum en tijd van de beslissing,
* een label **Approved** of **Rejected** (afwijzingen worden rood getoond),
* de notitie die de beoordelaar heeft ingevoerd, indien aanwezig.

Bij een workflow met meer dan één goedkeurder tonen de vermeldingen de volgorde van de beslissingen. Een document zonder beslissing toont **No approval history available**.

## De geschiedenis inschakelen

1. Open **Instellingen → Documentverwerking → Documenttypen**.
2. Selecteer op de kaart van het documenttype, bijvoorbeeld **Factuur**, het **tandwielpictogram** om **Meer instellingen** te openen.

   <figure><img src="../../../../../../.gitbook/assets/dbdc222-document-types-nl-20261009.png" alt="Pagina Documenttypen met een kaart Factuur en het tandwielpictogram voor Meer instellingen"><figcaption><p>Open Meer instellingen bij het documenttype waarvan u de goedkeuringsworkflow wilt inspecteren.</p></figcaption></figure>

3. Klap **Goedkeuring en afwijzing** uit en schakel **Goedkeuringsgeschiedenis** in. De schakelaar staat los van **Goedkeuren vóór export**, **Tweede goedkeuring** en **Goedkeuringsstempel**, zodat u de geschiedenis zonder stempel kunt tonen en andersom.

   <figure><img src="../../../../../../.gitbook/assets/dbdc222-approval-history-nl-20261009.png" alt="Kaart Goedkeuring en afwijzing met de schakelaar Goedkeuringsgeschiedenis naast de andere goedkeuringsopties"><figcaption><p>De schakelaar Goedkeuringsgeschiedenis in de kaart Goedkeuring en afwijzing (hier uitgeschakeld).</p></figcaption></figure>

De instelling geldt voor één documenttype. Bepaal wie de beslissingen mag zien voordat u de schakelaar inschakelt, want de geschiedenis is zichtbaar voor gebruikers die de goedkeuringsweergave van het document kunnen openen.

## Het resultaat controleren

Keur een testdocument van dit type goed of wijs het af, open de goedkeuringsweergave en vergelijk de geschiedenis met wat u hebt gedaan: beoordelaar, tijd en notitie. Is er geen geschiedenis zichtbaar, controleer dan het documenttype, de status van de workflow, de schakelaar en de weergavemachtigingen.

**Wie heeft al beslist?** · [Goedkeuring en workflow](../../../../../../practice/50-cases.md#set-5)
