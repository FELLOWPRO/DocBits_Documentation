---
description: >-
  Ontdek stap voor stap de workflow voor materiaalbestelling, goederenontvangst
  en factuurverwerking met de integratie van INFOR ERP en DocBits. Beheer
  leveranciers en documenten efficiënt op één plek.
---

# Materiaalbestelling en -verwerkingsworkflow

Dit document beschrijft de workflow voor het bestellen van materialen bij leveranciers, het ontvangen van goederen en het verwerken van facturen, met integratie tussen leveranciers, het INFOR ERP-systeem en DocBits voor documentbeheer.

### Procesoverzicht

1. **Materialen bestellen**
   * Start de bestelling bij de leverancier.
   * Verstuur de bestelling naar de leverancier via INFOR.
2. **Orderbevestiging ontvangen**
   * De leverancier bevestigt de ontvangst van de bestelling.
   * Aanmaken en versturen van de orderbevestiging.
3. **Goederenontvangst en inspectie**
   * Ontvang de goederen van de leverancier.
   * Boek de goederenontvangst in INFOR en controleer deze aan de hand van de pakbon.
4. **Factuurverwerking**
   * Ontvang de factuur en stuur deze naar DocBits voor verwerking.
   * Controleer en verifieer de factuurgegevens met de bestelling en de goederenontvangst.
5. **Laatste stappen**
   * Archiveer de bestelling en bijbehorende documenten in DocBits.
   * Werk INFOR bij met transactiegegevens voor de financiële boekhouding.

### Beslispunten en acties

* **Komen de ontvangen goederen overeen met de bestelling?**
  * Ja: Ga verder met de factuurverwerking.
  * Nee: Handmatige controle en bijwerking vereist.
* **Is de factuur correct volgens de ontvangen goederen en de bestelgegevens?**
  * Ja: Voltooi de transactie en werk de financiële administratie bij.
  * Nee: Nader onderzoek en correcties nodig.

### Integratiepunten

* **INFOR ERP**: Hoofdsysteem voor orderverwerking, goederenontvangst en financiële boekhouding.
* **DocBits**: Documentbeheer voor het verwerken en archiveren van facturen en orderbevestigingen.

### Opmerkingen

* Zorg ervoor dat alle documenten geverifieerd en gearchiveerd zijn voor de administratie.
* Afwijkingen in bestel- of factuurgegevens moeten direct worden opgelost om vertragingen te voorkomen.

<figure><img src="../../../.gitbook/assets/workflow-material-nl.png" alt="Voorbeeldstroom voor materiaalbestellingen, orderbevestigingen, goederenontvangst en facturen tussen leverancier, inkoop, IDM, DocBits en boekhouding. Stem de controles en koppelingen af op de eigen configuratie."><figcaption><p>Voorbeeldstroom voor materiaalbestellingen, orderbevestigingen, goederenontvangst en facturen tussen leverancier, inkoop, IDM, DocBits en boekhouding. Stem de controles en koppelingen af op de eigen configuratie.</p></figcaption></figure>

**Gerelateerde handleidingen** · [Wanneer wordt mijn workflow uitgevoerd?](../workflow-learning-path/workflow-execution-model.md) · [Workflowproblemen systematisch onderzoeken](../workflow-learning-path/workflow-troubleshooting.md)
