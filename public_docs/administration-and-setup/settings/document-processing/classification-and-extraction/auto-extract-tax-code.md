# Automatische Erfassung des Steuercodes

Wenn diese Einstellung eingeschaltet ist, füllt DocBits das Steuercode-Feld im Validierungsbildschirm automatisch aus, sodass Prüfer den Code nicht bei jeder Rechnung auswählen müssen. Der Code wird aus dem Dokumenttyp (Kostenrechnung oder Bestellrechnung), der Angabe, ob die Rechnung einen Steuerbetrag ausweist, dem Steuersatz und dem Land des Lieferanten im Vergleich zum Land Ihres Unternehmens abgeleitet.

## Voraussetzungen

* Für den Dokumenttyp ist ein **Steuercode-Feld** eingerichtet. Ohne dieses Feld gibt es nichts auszufüllen.
* Ihre Steuercodes im ERP entsprechen den Codes in der folgenden Tabelle. Die Tabelle zeigt die Codes, die die automatische Logik verwendet; prüfen Sie sie anhand Ihrer eigenen Konfiguration, bevor Sie sich auf das Ergebnis verlassen.

## Aktivierung

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Klassifizierung und Extraktion**.
2. Klappen Sie auf der Registerkarte **Allgemein** den Abschnitt **Extraktion** auf und schalten Sie **Steuercode automatisch extrahieren** ein.

<figure><img src="../../../../.gitbook/assets/s150-auto_extract_tax_code_1-de.png" alt="Abschnitt Extraktion mit dem ausgeschalteten Schalter Steuercode automatisch extrahieren"><figcaption><p>Aktivieren Sie „Steuercode automatisch extrahieren“, damit DocBits das Feld bei der Verarbeitung ausfüllt.</p></figcaption></figure>

## So wird der Steuercode ermittelt

* **Kostenrechnung** bedeutet eine Rechnung ohne Bestellnummer. **Bestellrechnung** bedeutet eine Rechnung mit Bestellnummer.
* Das Land des Lieferanten wird aus den ersten beiden Zeichen der Steuer-ID oder aus dem Land der Lieferantenadresse übernommen.
* „Land des Unternehmens“ ist das Land Ihres eigenen Unternehmens; „EU-Land“ und „Nicht-EU-Land“ werden anhand der Länder-Tabelle des ERP geprüft.
* Der Textwert („LD“, „ED“, „ID“, „IG“) wird mit dem Steuersatz kombiniert, gerundet auf den höchsten Absolutbetrag der Rechnung.

| Rechnungstyp | Steuerbetrag auf der Rechnung | Land des Lieferanten | Steuercode | Textwert |
| --- | --- | --- | --- | --- |
| Kostenrechnung | Ja | Land des Unternehmens | NAGDH | LD + % |
| Kostenrechnung | Nein | Land des Unternehmens | NAGD0 | LD + % |
| Kostenrechnung | Nein | anderes EU-Land | EUDH | ED 0 % |
| Kostenrechnung | Nein | Nicht-EU-Land | IMGD | ID 0 % |
| Bestellrechnung | Ja | Land des Unternehmens | NAHGH | IG + % |
| Bestellrechnung | Nein | Land des Unternehmens | NAHG0 | IG + % |
| Bestellrechnung | Ja | anderes EU-Land | EUGH | ED 0 % |
| Bestellrechnung | Ja | Nicht-EU-Land | IMHG | IG 0 % |

{% hint style="info" %}
Die oben genannten Codes sind die, die die automatische Logik verwendet. Ob sie sich je Organisation ändern lassen, wird hier nicht beschrieben; wenden Sie sich an den Support, wenn Ihr ERP andere Steuercodes verwendet.
{% endhint %}

Prüfer können den Steuercode im Validierungsbildschirm vor der Freigabe eines Dokuments weiterhin ändern.

**Passende Anleitungen** · [Klassifizierung und Extraktion](README.md)
