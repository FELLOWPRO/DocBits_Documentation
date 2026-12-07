# TransactionConfig-Pro-Vorlage

## Verarbeitung von Finanzdokumenten konfigurieren

Die _TransactionConfig-Pro-Vorlage_ dokumentiert Zuordnungsbeispiele für Finanzdokumente wie Rechnungen, Belastungsanzeigen und Gutschriften. Der Rule Manager kann konfigurierte `conflict_resolution`-Regeln und -Ausdrücke nutzen, um Verarbeitungsaktionen zu bestimmen. Diese Dokumentation belegt nicht, dass in Ihrer Umgebung eine vordefinierte Vorlage bereitgestellt ist.

Feldzuordnungen, Transaktionsarten und Workflow-Entscheidungen müssen für die jeweilige Infor-ERP-/SAP-Integration konfiguriert werden. Diese Beispiele können helfen, diese Konfiguration zu erklären; sie garantieren weder korrekte Ergebnisse noch eine nahtlose Integration oder die Einhaltung globaler Finanzstandards.

### Konfigurationsbereiche

* **Zuordnung:** Legen Sie Quell- und Zielfelder für jede Transaktionsart fest und prüfen Sie die resultierenden Daten.
* **Anpassung:** Konfigurieren Sie die Regeln für den Geschäftsprozess und den Genehmigungsablauf.
* **Automatisierung:** Automatisieren Sie nur die Entscheidungen, die von den aktiven Regeln und Ausdrücken ausdrücklich abgedeckt werden.
* **Integration:** Prüfen Sie die Exportzuordnung und die Anforderungen des Infor-ERP-/SAP-Zielsystems.
* **Compliance:** Prüfen Sie buchhalterische und steuerliche Anforderungen gesondert; die Konfiguration allein garantiert keine rechtliche Konformität.

## Anschauliche Fälle zur Konfliktlösung

Die folgenden Fälle sind anschauliche konfigurierte Zuordnungen, keine überprüfte bereitgestellte Standardvorlage. Die einzelnen Fallseiten wiederholen nur den kurzen Hinweis und verweisen auf diese Seite. Fälle, die eine Abweichung genehmigen, können sie unterschiedlich zuordnen, zum Beispiel indem der Bestellpreis beibehalten und die Differenz als Positionszuschlag verbucht wird (Fälle 4, 5) oder indem die genehmigten Rechnungswerte übernommen werden (Fälle 8b, 9b); was gilt, hängt von Ihren Regeln ab. Tatsächliche Ausgaben, Beträge, Vorzeichen und Dokumenttypen hängen von den aktiven `conflict_resolution`-Regeln und -Ausdrücken, der Exportzuordnung und den Genehmigungsentscheidungen ab. Jede unten beschriebene Belastungsanzeige oder Gutschrift steht unter dem Vorbehalt dieser Konfiguration; das Beispiel garantiert weder eine automatische Ausstellung noch rechtliche Konformität.

### [Fälle 1, 2, 3: Menge und Stückpreis innerhalb der Toleranz](case-1-2-3-quantity-and-unit-price-within-tolerance.md)

**Szenario:** Sowohl die Rechnungsmenge als auch der Stückpreis liegen innerhalb der konfigurierten Bestelltoleranzen.

**Anschauliche Aktion:** Die Beispielzuordnung akzeptiert die Rechnungswerte und berechnet Menge × Stückpreis.

### [Fälle 4, 5: Menge innerhalb der Toleranz, Preis außerhalb der Toleranz (genehmigt)](case-4-5-quantity-within-tolerance-unit-price-outside-tolerance-approved.md)

**Szenario:** Die Menge liegt innerhalb der Toleranz; die Preisabweichung liegt außerhalb der Toleranz und ist genehmigt.

**Anschauliche Aktion:** Die Beispielzuordnung verwendet den Bestellstückpreis und ordnet die genehmigte Differenz, wo konfiguriert, als Positionszuschlag zu.

### [Fall 6: Menge innerhalb der Toleranz, Preis unterhalb der Toleranz (abgelehnt)](case-6-quantity-within-tolerance-unit-price-outside-negative-tolerance-rejected.md)

**Szenario:** Die Menge liegt innerhalb der Toleranz; der Preis liegt unter dem zulässigen Bereich und wird abgelehnt.

**Anschauliche Aktion:** Die Beispielzuordnung verwendet den Bestellpreis. Die vorzeichenbehaftete Differenz ist nicht automatisch eine Gutschrift; Art und Vorzeichen der Anpassung hängen von der Zuordnung ab.

### [Fall 7: Menge innerhalb der Toleranz, Preis oberhalb der Toleranz (abgelehnt)](case-7-quantity-within-tolerance-unit-price-outside-tolerance-positive-rejected.md)

**Szenario:** Die Menge liegt innerhalb der Toleranz; die positive Preisabweichung wird abgelehnt.

**Anschauliche Aktion:** Die Beispielzuordnung verwendet den Bestellpreis. Ob und welche Anzeige oder Anpassung für die Differenz entsteht, hängt von der Exportzuordnung ab.

### [Fälle 8a, 9a: Menge außerhalb der Toleranz (genehmigt), Preis innerhalb der Toleranz](case-8a-9a-quantity-outside-tolerance-approved-unit-price-within-tolerance.md)

**Szenario:** Die Mengenabweichung ist genehmigt und der Preis bleibt innerhalb der Toleranz.

**Anschauliche Aktion:** Die Beispielzuordnung verwendet die genehmigte Rechnungsmenge und den Rechnungsstückpreis.

### [Fall 11a: Menge oberhalb der Toleranz (abgelehnt), Preis innerhalb der Toleranz](case-11a-quantity-outside-tolerance-positive-rejected-unit-price-within-tolerance.md)

**Szenario:** Die Menge überschreitet die Toleranz und wird abgelehnt; der Preis liegt innerhalb der Toleranz.

**Anschauliche Aktion:** Die Beispielzuordnung verwendet die genehmigte Menge und behält den Stückpreis bei. Der Umgang mit der Mehrmenge hängt von den konfigurierten Regeln ab.

### [Fall 10a: Menge unterhalb der Toleranz (abgelehnt), Preis innerhalb der Toleranz](case-10a-quantity-outside-tolerance-negative-rejected-unit-price-within-tolerance.md)

**Szenario:** Die Menge liegt unter der Toleranz und wird abgelehnt; der Preis liegt innerhalb der Toleranz.

**Anschauliche Aktion:** Die Beispielzuordnung verwendet die genehmigte Menge und behält den Stückpreis bei.

### [Fälle 8b, 9b: Menge und Preis außerhalb der Toleranz (genehmigt)](case-8b-9b-quantity-outside-tolerance-approved-unit-price-outside-tolerance-approved.md)

**Szenario:** Sowohl die Mengen- als auch die Preisabweichung sind genehmigt.

**Anschauliche Aktion:** Die Beispielzuordnung verwendet die genehmigten Rechnungswerte und alle ausdrücklich konfigurierten Positionszuschläge oder Anpassungen.

### [Fall 10b: Menge unterhalb der Toleranz und Preis außerhalb der Toleranz (abgelehnt)](case-10b-quantity-outside-tolerance-negative-rejected-unit-price-outside-tolerance-rejected.md)

**Szenario:** Weder die negative Mengenabweichung noch die Preisabweichung ist genehmigt.

**Anschauliche Aktion:** Die Beispielzuordnung verwendet Bestellwerte oder genehmigte Werte. Eine Belastungsanzeige oder Gutschrift setzt die entsprechende Zuordnung und das passende Genehmigungsergebnis voraus.

### [Fall 11b: Menge oberhalb der Toleranz und Preis außerhalb der Toleranz (abgelehnt)](case-11b-quantity-outside-tolerance-positive-rejected-unit-price-outside-tolerance-rejected.md)

**Szenario:** Die positive Mengenabweichung und die Preisabweichung werden abgelehnt.

**Anschauliche Aktion:** Die Beispielzuordnung verwendet genehmigte Bestellwerte; der Umgang mit Mehrmengen hängt von der aktiven Konfiguration ab.

### [Fälle 12, 13: Positionszuschlag – Zuschlag je Einheit innerhalb der Toleranz](charge-per-unit-within-tolerance.md)

**Szenario:** Der Positionszuschlag je Einheit liegt innerhalb der konfigurierten Bestelltoleranz.

**Anschauliche Aktion:** Die Beispielzuordnung akzeptiert den berechneten Positionszuschlag ohne Anpassung.

### [Fall 14: Positionszuschlag – Zuschlag je Einheit außerhalb der Toleranz (genehmigt)](charge-per-unit-outside-tolerance-approved-1.md)

**Szenario:** Der Positionszuschlag je Einheit liegt außerhalb der Toleranz und ist genehmigt.

**Anschauliche Aktion:** Die Beispielzuordnung übernimmt den genehmigten Positionszuschlag.

### [Fall 15: Positionszuschlag – Zuschlag je Einheit außerhalb der Toleranz (abgelehnt)](charge-per-unit-outside-tolerance-rejected.md)

**Szenario:** Der Positionszuschlag je Einheit liegt außerhalb der Toleranz und wird abgelehnt.

**Anschauliche Aktion:** Die Beispielzuordnung verwendet den Bestellzuschlag oder den genehmigten Positionszuschlag. Eine Anzeige für die Differenz hängt von der Exportzuordnung ab.

### [Fälle 12, 13: Kopfzuschlag – Zuschlag je Einheit innerhalb der Toleranz](case-12-13-header-charge-charge-per-unit-within-tolerance.md)

**Szenario:** Der Kopfzuschlag je Einheit liegt innerhalb der konfigurierten Bestelltoleranz.

**Anschauliche Aktion:** Die Beispielzuordnung übernimmt den berechneten Kopfzuschlag ohne Anpassung.

### [Fall 14: Kopfzuschlag – Zuschlag je Einheit außerhalb der Toleranz (genehmigt)](charge-per-unit-outside-tolerance-approved.md)

**Szenario:** Der Kopfzuschlag je Einheit liegt außerhalb der Toleranz und ist genehmigt.

**Anschauliche Aktion:** Die Beispielzuordnung übernimmt den genehmigten Kopfzuschlag.

### [Fall 15: Kopfzuschlag – Zuschlag je Einheit außerhalb der Toleranz (abgelehnt)](case-15-header-charge-charge-per-unit-outside-tolerance-rejected.md)

**Szenario:** Der Kopfzuschlag je Einheit liegt außerhalb der Toleranz und wird abgelehnt.

**Anschauliche Aktion:** Die Beispielzuordnung verwendet den Bestellzuschlag oder den genehmigten Kopfzuschlag. Eine gesonderte Anzeige hängt von der konfigurierten Behandlung ab.

### [Steuerzeilen](tax-lines.md)

**Szenario:** Steuerbeträge auf Rechnung und Bestellung weichen voneinander ab.

**Anschauliche Aktion:** Die Beispielzuordnung verwendet genehmigte Steuersätze und -beträge. Die Konfiguration muss anhand der geltenden steuerlichen Vorgaben geprüft werden; das Beispiel garantiert keine rechtliche Konformität.
