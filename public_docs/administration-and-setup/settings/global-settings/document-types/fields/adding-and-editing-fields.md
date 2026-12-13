# Hinzufügen und Bearbeiten von Feldern

Fügen Sie ein Feld hinzu, wenn ein Dokumenttyp einen Wert benötigt, den DocBits standardmäßig nicht extrahiert, zum Beispiel eine kundenspezifische Referenz oder Zusatzkosten. Ein neues Feld erscheint in der Feldliste des Dokumenttyps, in der Sie seine Eigenschaften festlegen. Das Feld wird angelegt, sobald Sie den Dialog speichern.

## Ein Feld hinzufügen

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** und wählen Sie auf der Karte des Dokumenttyps **Felder**.
2. Klicken Sie in der Gruppe, zu der das Feld gehört (zum Beispiel *Rechnungsdetails*), auf **Feld erstellen**. Der Dialog **Details zum Dokumentenfeld** öffnet sich.
3. Füllen Sie den Dialog aus:

<figure><img src="../../../../../.gitbook/assets/s150-docbits_add_field_with_charges_1-de.png" alt="Dialog Details zum Dokumentenfeld mit Name, Titel und Feldtyp auswählen" width="375"><figcaption><p>Der Dialog Details zum Dokumentenfeld.</p></figcaption></figure>

| Eintrag | Bedeutung |
| --- | --- |
| **Name** | Technischer Name des Feldes. Er muss mit einem Buchstaben beginnen und darf nur Buchstaben, Ziffern und Unterstriche enthalten (keine Leerzeichen oder anderen Sonderzeichen), höchstens 64 Zeichen, und muss eindeutig sein. **Er lässt sich nach dem Anlegen des Feldes nicht mehr ändern.** |
| **Titel** | Der Name, den Benutzer in der Oberfläche sehen. |
| **Feldtyp auswählen** | Der Datentyp, zum Beispiel String, Number, Amount, Date, Boolean, Currency, Dropdown, LOV, Barcode, User dropdown oder Group dropdown. **Er lässt sich nach dem Anlegen des Feldes nicht mehr ändern.** |
| **Select List of Values** | Erforderlich für den Typ **Dropdown**: die Liste, die die Auswahlmöglichkeiten liefert. |
| **Barcode** und **Barcode-Muster** | Für den Typ **Barcode**: der Barcode-Typ und das zu lesende Muster. Das Muster ist erforderlich. |
| **Zusatzkosten aktivieren** | Optional. Ordnet das Feld einem Kalkulationselement zu, sodass der Betrag als Zusatzkosten weitergegeben wird. Ist die Option aktiviert, ist **Bitte wählen Sie eine Kalkulationszuordnung** erforderlich. Siehe [Neue Felder mit Zusatzkosten](new-fields-with-charges.md). |

Die Typen **User dropdown** und **Group dropdown** werden als Textfelder gespeichert, die Benutzer oder Benutzergruppen zur Auswahl anbieten.

<figure><img src="../../../../../.gitbook/assets/field-create-type-list-20261207-de.png" alt="Dialog Details zum Dokumentenfeld mit geöffneter Liste Feldtyp auswählen: Betrag, String, Datum, Nummer, Boolean, Währung, Dropdown, LOV, Barcode, Benutzer Dropdown und Gruppe Dropdown"><figcaption><p>Die Liste der Feldtypen.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-barcode-20261207-de.png" alt="Dialog Details zum Dokumentenfeld mit dem Typ Barcode und den zusätzlichen Feldern Barcode und Barcode-Muster"><figcaption><p>Der Typ <strong>Barcode</strong> ergänzt <strong>Barcode</strong> und <strong>Barcode-Muster</strong>.</p></figcaption></figure>

4. Klicken Sie auf **Speichern**. Das Feld wird sofort angelegt und erscheint in seiner Gruppe; für das Anlegen selbst brauchen Sie **Einstellungen speichern** nicht. **Zurück** schließt den Dialog, ohne das Feld anzulegen. Kann das Feld nicht angelegt werden, meldet der Dialog, dass der Feldname bereits existiert; prüfen Sie dann die obigen Regeln für Namen.

## Die Eigenschaften eines Feldes festlegen

Die Eigenschaften eines Feldes, etwa **Erforderlich**, **Schreibgeschützt**, **Versteckt**, **Überprüfung erforderlich**, **KI Nutzen** und die Schwellenwerte für **OCR** und **MATCH SCORE**, gehören nicht zum Dialog. Sie legen sie in der Zeile des Feldes in der Feldliste fest. Siehe [Feldeigenschaften konfigurieren](configuring-field-properties-1.md) und [Validierung und Match Score festlegen](setting-validation-and-match-score.md).

## Ein Feld bearbeiten

Für ein vorhandenes Feld gibt es keinen Bearbeitungsdialog. Der Name, den Benutzer sehen, ist ein Eingabefeld in der Zelle **Felder** der Zeile; ändern Sie ihn dort und klicken Sie auf **Einstellungen speichern**. Der technische Name und der Datentyp lassen sich nicht ändern. Hat ein Feld den falschen Namen oder Typ, legen Sie ein neues Feld an und verwenden Sie das alte nicht mehr; selbst angelegte Felder lassen sich nach Bestätigung von **Are you sure?** mit dem Papierkorb-Symbol in der Zeile löschen (Standardfelder sind gesperrt). Prüfen Sie Layouts und Regeln, die ein Feld verwenden, bevor Sie es löschen.

## Gruppen

**Neue Gruppe erstellen** in der Seitenüberschrift fragt nach einem **Namen** (ohne Leerzeichen) und einem **Titel** und legt die Gruppe sofort an. Eine selbst angelegte Gruppe lässt sich mit dem Papierkorb-Symbol in ihrer Überschrift löschen; Standardgruppen nicht. Um Felder zwischen Gruppen zu verschieben, markieren Sie sie in der ersten Spalte und wählen **Feldgruppe neu zuordnen**.

Mehr zur Feldliste und zur Suche steht unter [Felder](README.md).

**Wo lege ich ein Feld an?** · [Felder und Regeln](../../../../../practice/50-cases.md#set-3) · [Junior Consulting · Gutschriften einrichten](../../../../../practice/50-cases.md#chat-2)
