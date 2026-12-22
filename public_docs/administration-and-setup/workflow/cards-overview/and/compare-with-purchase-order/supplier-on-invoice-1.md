---
hidden: true
---

# Leverancier op factuur

<figure><img src="../../../../../.gitbook/assets/workflow-card-qa-20261021-card-f5b5666e94fe-nl.png" alt="Kaartvelden in de getoonde versie. De velden zijn nog niet ingevuld." width="563"><figcaption><p>Kaartvelden in de getoonde versie. De velden zijn nog niet ingevuld.</p></figcaption></figure>

## **Doel**

Deze DocBits-kaart maakt een gedetailleerde vergelijking mogelijk, waarbij de leverancier van de factuur en die van de orderbevestiging worden vergeleken. Er moet worden gewaarborgd dat de leverancier die de factuur heeft uitgegeven dezelfde is als die in de orderbevestiging.

## **Functionaliteit:**

* **Leverancier op factuur Leverancier op inkooporder:** Deze kaart controleert of de leverancier in de factuur al dan niet dezelfde is als in de orderbevestiging.
* **Operatorwaarde:** Gebruikers kunnen specifieke voorwaarden instellen, zoals: is de leverancier die de factuur heeft uitgegeven al dan niet dezelfde als in de PO. Beschikbare operatoren zijn:
  * **Is (=):** Controleert of de leverancier in de factuur overeenkomt met de leverancier in de orderbevestiging.
  * **Is niet (≠):** Zorgt ervoor dat de leverancier die de factuur heeft uitgegeven dezelfde is als in de orderbevestiging.

## **Gebruik:**

Deze kaart is nuttig om ervoor te zorgen dat het gehele proces met dezelfde leverancier wordt afgehandeld en dat alles op elkaar aansluit. Dit zorgt ervoor dat, als er afwijkingen zijn, de aandacht wordt gevestigd op het controleren van deze afwijkingen en dat de factuur niet wordt betaald aan een onjuiste leverancier die niets met de order en orderbevestiging te maken heeft.

## **Voorbeeldscenario:**

* Er wordt een order geplaatst, vervolgens komt de orderbevestiging en daarna wordt de factuur uitgegeven. Het gehele bestelproces wordt met één leverancier uitgevoerd. Is dit niet het geval, dan kan de kaart direct vaststellen dat er afwijkingen zijn tussen de leveranciers en zorgt hij er zo voor dat er geen onjuiste betalingen worden gedaan en dat de factuur alleen wordt gedaan met de leverancier die ook bij het gehele proces betrokken was.

Door de kaart "Supplier on Invoice … Supplier on Purchase Order" te gebruiken, kunnen bedrijven de verificatie automatiseren van leveranciers die facturen uitgeven en de bijbehorende orderbevestigingen.

**Gerelateerde handleidingen** · [Referentie voor toleranties en PO-vergelijkingen vastleggen](../../../workflow-learning-path/tolerances-and-po.md) · [PO-matchingkaarten - Volledige gids](../../po-matching-complete-guide.md)
