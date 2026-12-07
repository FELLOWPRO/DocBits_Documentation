# Doel en gebruik

**Field Settings** bepalen per documenttype hoe elk veld tijdens verwerking en validatie wordt behandeld: of het moet worden ingevuld, of gebruikers het mogen zien of bewerken, of een persoon het moet bevestigen en hoe zeker de herkenning moet zijn voordat een waarde zonder waarschuwing wordt geaccepteerd.

Open de pagina onder **Instellingen → Documentverwerking → Documenttypen** en kies **Fields** op de kaart van het documenttype.

<figure><img src="../../../../../.gitbook/assets/field-settings-page-en-20261031.png" alt="Pagina Field Settings van het documenttype Invoice met de herkenningsschuifregelaars bovenaan en daaronder de veldgroep Invoice details"><figcaption><p>Field Settings van het documenttype Invoice: bovenaan de herkenningsschuifregelaars, daaronder één rij per veld.</p></figcaption></figure>

## Wanneer wijzigt u veldinstellingen

* Een waarde ontbreekt regelmatig of is onjuist en gebruikers mogen een document niet zonder die waarde kunnen afronden: markeer het veld als **Required**.
* Een waarde moet altijd door een persoon worden gecontroleerd, bijvoorbeeld een bedrag dat wordt uitbetaald: gebruik **Force Validation**.
* Een waarde wordt alleen ter informatie getoond of door een script gevuld: gebruik **Read Only** of **Hidden**.
* Te veel velden krijgen een waarschuwing voor lage zekerheid of lage matchscore, of te weinig: pas de drempels **OCR** en **Match Score** aan.

## Waarmee u rekening moet houden

* Een wijziging geldt alleen voor het geselecteerde documenttype. Andere documenttypen behouden hun eigen instellingen.
* Wijzigingen in de veldrijen worden toegepast wanneer u op **Save Settings** klikt. **Restore defaults**, **Create field** en **Create new group** werken onmiddellijk.
* Instellingen zoals **Required** en **Force Validation** veranderen wat gebruikers moeten doen voordat een document kan worden gevalideerd. Controleer na elke wijziging enkele echte documenten, bij voorkeur eerst in een testorganisatie.

Details over elke kolom staan in [Velden](README.md) en [Veldeigenschappen configureren](configuring-field-properties-1.md).
