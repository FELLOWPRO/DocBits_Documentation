# Neue Felder mit Zusatzkosten

Manche Beträge auf einem Dokument sind keine gewöhnlichen Positionen, zum Beispiel Fracht, ein Treibstoffzuschlag oder eine Zusatzgebühr. DocBits kann sie in einem **eigenen Feld** erfassen und dieses Feld einem **Kalkulationselement** zuordnen, sodass der Betrag als die richtigen Zusatzkosten in Ihrem ERP ankommt und nicht als allgemeine Position.

Diese Seite zeigt, wie Sie ein solches Feld zu einem Dokumenttyp hinzufügen. Felder allgemein beschreiben [Felder](README.md) und [Hinzufügen und Bearbeiten von Feldern](adding-and-editing-fields.md).

## Schritt 1: Die Feldeinstellungen des Dokumenttyps öffnen

1. Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Klicken Sie auf der Karte des Dokumenttyps auf **Felder**.

Die Seite **Feldeinstellungen** dieses Dokumenttyps öffnet sich. Oben stehen die Regler **OCR** und **Abgleichswert** sowie **Standardwerte wiederherstellen**, darunter die Felder, nach Bereichen des Dokuments gruppiert: *Rechnungsdetails*, *Zahlungsdetails*, *Bestellung* und so weiter. Jede Gruppe hat einen eigenen Button **Feld erstellen**.

<figure><img src="../../../../../.gitbook/assets/s150-docbits_fields_overview-de.png" alt="Die Seite Feldeinstellungen eines Dokumenttyps"><figcaption><p>Die Feldgruppen eines Dokumenttyps, jede mit einem eigenen Button Feld erstellen</p></figcaption></figure>

Jede Zeile ist ein Feld. Neben dem Feldnamen finden Sie die Schalter **Erforderlich**, **Schreibgeschützt**, **Versteckt** und **Validierung erzwingen**, die Auswahl **KI nutzen** sowie die Schwellenwerte **OCR** und **Abgleichswert**.

## Schritt 2: Das Feld anlegen und die Zusatzkosten aktivieren

1. Klicken Sie in der Gruppe, zu der das neue Feld gehört, auf **Feld erstellen**, zum Beispiel *Rechnungsdetails*.
2. Geben Sie im Dialog **Details zum Dokumentenfeld** den **Namen** ein, den technischen Namen des Feldes. Er muss mit einem Buchstaben beginnen, darf nur Buchstaben, Ziffern und Unterstriche enthalten (höchstens 64 Zeichen), muss eindeutig sein und lässt sich später nicht ändern.
3. Geben Sie den **Titel** ein, den Namen, den Benutzer in der Oberfläche sehen.
4. Wählen Sie unter **Feldtyp auswählen** den Datentyp. Auch er lässt sich nach dem Anlegen des Feldes nicht mehr ändern.
5. Aktivieren Sie **Zusatzkosten aktivieren**. Das Dropdown **Bitte wählen Sie eine Kalkulationszuordnung** erscheint.
6. Wählen Sie die Zusatzkostenart, zu der der Betrag gehört. Die Kalkulationszuordnung ist erforderlich, wenn die Zusatzkosten aktiviert sind.

<figure><img src="../../../../../.gitbook/assets/s150-docbits_add_field_with_charges_2-de.png" alt="Der Dialog Details zum Dokumentenfeld mit aktivierter Option Zusatzkosten aktivieren"><figcaption><p>Die Aktivierung von Zusatzkosten aktivieren öffnet das Dropdown für die Kalkulationszuordnung</p></figcaption></figure>

{% hint style="info" %}
Die Liste der Kalkulationselemente gehört nicht zu den Feldeinstellungen: Sie stammt aus Ihren Stammdaten und wird nur gefüllt, wenn die Tabellenextraktion für Kalkulationselemente für Ihre Organisation eingeschaltet ist. Die Zusatzkosten, die Sie zuordnen möchten, müssen konfiguriert sein, bevor Sie das Feld anlegen: siehe [Tabellenextraktion für Kalkulationselemente](../../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md).
{% endhint %}

## Schritt 3: Speichern

1. Klicken Sie im Dialog auf **Speichern**. Das Feld wird sofort angelegt und erscheint in seiner Gruppe; **Zurück** schließt den Dialog, ohne es anzulegen.
2. **Einstellungen speichern** brauchen Sie nur für spätere Änderungen in den Feldzeilen.

Ab jetzt wird das Feld mit dem Dokument extrahiert und trägt seine Zusatzkostenart.

## Wirkung und Grenzen

* Der Betrag des Feldes wird mit der von Ihnen gewählten Zusatzkostenart weitergegeben und nicht als allgemeine Position. Die Kalkulationselemente stammen aus Ihren Stammdaten; ist das Dropdown leer, konfigurieren Sie sie zuerst (siehe den Hinweis oben).
* Name und Datentyp lassen sich nachträglich nicht ändern. Wählen Sie die Kalkulationszuordnung beim Anlegen des Feldes sorgfältig.

Das Bearbeiten von Feldern und Gruppen, die Suche, **OCR** und **Abgleichswert** je Feld sowie die **Stammdaten-Einstellungen** beschreiben [Felder](README.md) und [Hinzufügen und Bearbeiten von Feldern](adding-and-editing-fields.md).
