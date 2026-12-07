# Validatie-instellingen en geaccepteerde versies

Op deze pagina leest u over de installatiewizard, de geaccepteerde XRechnung-versies en de geaccepteerde profielen van de pagina [Validatie van elektronische facturen](./). Alleen organisatiebeheerders kunnen deze instellingen wijzigen.

## Validatie-instellingen

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-nl-20261104.png" alt="Geaccepteerde XRechnung-versies"><figcaption><p>Geaccepteerde XRechnung-versies.</p></figcaption></figure>

De kaart **Validation Setup** toont uw huidige validatieprofiel: het resultaat van de installatiewizard, bijvoorbeeld *B2G — Public Sector Receiver* (facturen van leveranciers aan overheidsinstanties). Klik op **Edit answers** om de wizard opnieuw uit te voeren. De wizard stelt vragen over uw situatie, bijvoorbeeld of u facturen ontvangt als overheids- of als zakelijke klant, en stelt op basis van de antwoorden de standaard in waartegen uw facturen worden gevalideerd.

## Geaccepteerde XRechnung-versies

De lijst **Accepted XRechnung versions** toont elke XRechnung-versie. Vink de versies aan die u accepteert. Een factuur waarvan de versie niet is aangevinkt, wordt vóór elke andere controle afgewezen met de bevindingscode `VAL-VERSION-NOT-ALLOWED`. Als geen enkele versie is aangevinkt, staat het filter uit en wordt elke versie geaccepteerd. Elke versie is gemarkeerd met **current**, **deprecated** of **EOL** samen met de releasedatum.

## Geaccepteerde profielen

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-severity-nl-20261104.png" alt="Geaccepteerde ZUGFeRD- en Factur-X-profielen"><figcaption><p>Geaccepteerde ZUGFeRD- en Factur-X-profielen.</p></figcaption></figure>

Kies welke **profielen** u accepteert (BASIC WL, BASIC, EN 16931 / COMFORT, EXTENDED, XRECHNUNG (CIUS)) met **Accept all** / **Clear** en daarna **Save**.

Profielen beschrijven hoeveel gegevens een e-factuur bevat, van minimaal (BASIC WL) tot uitgebreid (EXTENDED). Accepteer de profielen die uw leveranciers daadwerkelijk sturen en die uw proces aankan, en wis de overige.

## Ernstniveaus

Elke validatieregel heeft een **ernst** die bepaalt wat er gebeurt wanneer de regel een melding oplevert:

| Ernst | Effect |
|-------|--------|
| **FATAL** | De fout is zo ernstig dat verdere controles niet mogelijk zijn, dus DocBits stopt de huidige validatiestap. Of de verwerking wordt geblokkeerd, hangt ook af van **Blocking** bij het documenttype. |
| **ERROR** | Een validatiefout. Als **Blocking** aan staat, krijgt het document de status **Error**. Dit staat los van de handmatige actie **Reject document**. |
| **WARNING** | Verschijnt in het validatierapport, maar de verwerking van het document gaat normaal verder. |
| **INFO** | Een informatieve melding in het validatierapport. Deze blokkeert het document niet. |

### Wat de wizard wijzigt

De kaart **Validation Setup** opent dezelfde wizard met **Edit answers**. De wizard **vervangt alle wijzigingen van regelernst** van uw organisatie, inclusief elke overschrijving die u in de [regeltabel](validation-rule-severities.md) hebt gedaan. DocBits waarschuwt u voordat u opslaat. Controleer de stap **Review and apply** zorgvuldig en noteer eerst uw overschrijvingen als u ze wilt kunnen herstellen.

Volgende: [Ernst van regels](validation-rule-severities.md) en [Validatie voor elk documenttype](validation-per-document-type.md).
