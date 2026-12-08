# Doel en gebruik

**Veldinstellingen** bepalen per documenttype hoe elk veld tijdens verwerking en validatie wordt behandeld: of het moet worden ingevuld, of gebruikers het mogen zien of bewerken, of een persoon het moet bevestigen en hoe zeker de herkenning moet zijn voordat een waarde zonder waarschuwing wordt geaccepteerd.

Open de pagina onder **Instellingen → Documentverwerking → Documenttypen** en kies **Velden** op de kaart van het documenttype.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-nl.png" alt="Pagina Veldinstellingen van het documenttype Factuur met de herkenningsschuifregelaars bovenaan en daaronder de groep Factuurgegevens met één rij per veld"><figcaption><p>Veldinstellingen van het documenttype Factuur: bovenaan de herkenningsschuifregelaars, daaronder één rij per veld.</p></figcaption></figure>

## Wanneer wijzigt u veldinstellingen

* Een waarde ontbreekt regelmatig of is onjuist en gebruikers mogen een document niet zonder die waarde kunnen afronden: markeer het veld als **Vereist**.
* Een waarde moet altijd door een persoon worden gecontroleerd, bijvoorbeeld een bedrag dat wordt uitbetaald: gebruik **Force Validatie**.
* Een waarde wordt alleen ter informatie getoond of door een script gevuld: gebruik **Alleen Lezen** of **Verborgen**.
* Te veel velden krijgen een waarschuwing voor lage zekerheid of lage matchscore, of te weinig: pas de drempels **OCR** en **Overeenkomstscore** aan.

## Waarmee u rekening moet houden

* Een wijziging geldt alleen voor het geselecteerde documenttype. Andere documenttypen behouden hun eigen instellingen.
* Wijzigingen in de veldrijen worden toegepast wanneer u op **Instellingen opslaan** klikt. **Standaardinstellingen herstellen**, **Veld maken** en **Nieuwe groep maken** werken onmiddellijk.
* Instellingen zoals **Vereist** en **Force Validatie** veranderen wat gebruikers moeten doen voordat een document kan worden gevalideerd. Controleer na elke wijziging enkele echte documenten, bij voorkeur eerst in een testorganisatie.

Details over elke kolom staan in [Velden](README.md) en [Veldeigenschappen configureren](configuring-field-properties-1.md).
