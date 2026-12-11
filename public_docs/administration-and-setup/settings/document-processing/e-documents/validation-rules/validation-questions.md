# De twaalf vragen van de validatiewizard

Kies bij **Validatie-instellingen** eerst **Antwoorden bewerken** en dan **Op maat**. De wizard gaat uit van het profiel B2B binnenlands. Hieronder leest u wat de keuzes betekenen.

[Validatie-instellingen en geaccepteerde versies](validation-setup.md)

## Toegestane formaten

| Vraag | Gevolg van uw keuze |
| --- | --- |
| 1. Welke versies van XRechnung accepteert u? | Selecteer de versies van uw leveranciers. Bij een uitgesloten versie stopt de validatie vóór de schemacontrole. |
| 2. Welke profielen accepteert u? | MINIMUM en BASIC WL bevatten geen factuurregels. Ga na of uw ERP die nodig heeft. |
| 3. Staat u ook PDF/A-1 en PDF/A-2 toe? | DocBits verwacht PDF/A-3. Als u eerdere versies toestaat, wordt `PDFA-NOT-A3` een waarschuwing en gaat de controle van de XML-bijlage door. |

## Bankgegevens

| Vraag | Gevolg van uw keuze |
| --- | --- |
| 4. Accepteert u facturen zonder IBAN? | Voor ontbrekende betaalgegevens zoals bij `BR-50` krijgt u een waarschuwing. Bij een ingevuld IBAN controleert DocBits nog steeds het controlegetal. |
| 5. Accepteert u alleen Duitse IBAN’s? | Met deze beperking leidt elke andere landcode dan DE tot een fout. |
| 6. Is een BIC verplicht bij een overschrijving? | Zo ja, dan is een ontbrekende of ongeldige BIC een fout. Anders krijgt u alleen een waarschuwing bij een ongeldige BIC. |

## Btw en afronding

| Vraag | Gevolg van uw keuze |
| --- | --- |
| 7. Accepteert u verlegde btw? | Zo niet, dan leidt btw-categorie `AE` tot een fout. |
| 8. Accepteert u intracommunautaire leveringen? | Zo niet, dan leidt categorie `K` tot een fout. De koppeling aan de ERP-code gebeurt bij de export. |
| 9. Welk afrondingsverschil staat u toe? | Bij € 0,00 gelden de standaardregels. Bij € 0,01 of € 0,05 past DocBits de marge toe op de bedragen die het kan narekenen voor de btw, het brutototaal en het te betalen bedrag. |

Bij een berekend totaal van € 119,00 en een marge van € 0,01 valt € 119,01 nog binnen de grens. Bij € 119,02 verschijnt `VAL-AMOUNT-SUM-MISMATCH`. De regels `BR-CO-14`, `BR-CO-15` en `BR-CO-16` worden alleen waarschuwingen voor bedragen die DocBits kon narekenen.

[Btw-categorieën van e-facturen aan ERP-belastingcodes koppelen](../tax-code-mapping.md)

## Referentie en foutafhandeling

| Vraag | Gevolg van uw keuze |
| --- | --- |
| 10. Wanneer is de referentie van de koper (BT-10) verplicht? | Is de referentie optioneel, dan wordt `BR-DE-15` een waarschuwing. Standaard is de referentie verplicht voor XRechnung. U kunt ze voor alle gecontroleerde formaten verplicht stellen. Duitse overheidsinstanties gebruiken hier vaak de Leitweg-ID. |
| 11. Wat gebeurt er bij fouten? | Afwijzen schakelt de blokkering in. Bij doorgaan blijven fouten in het rapport staan. Alleen registreren zet fouten om in waarschuwingen, behalve wanneer de controle moest stoppen. In die modus blokkeert DocBits de factuur niet en krijgt de leverancier geen melding. |
| 12. Wilt u de leverancier informeren? | Controleer deze optie ook als blokkering uitstaat. Kies onder **Acties** welke agent de melding behandelt. |

De wizard behoudt de handmatig ingestelde ernstniveaus. Controleer de versies, profielen, blokkering en meldingen voordat u opslaat. Eerdere rapporten blijven ongewijzigd.

[Ernst van regels](validation-rule-severities.md) · [Notificatierouting](../notification-routing.md)
