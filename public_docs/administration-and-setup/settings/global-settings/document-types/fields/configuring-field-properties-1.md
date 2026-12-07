# Feldeigenschaften konfigurieren

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** und wählen Sie auf der Karte des Dokumenttyps **Felder**. Die Bilder zeigen Rechnungsfelder in der deutschen Oberfläche; technische Bezeichner wie `invoice_id` bleiben unverändert. Eine Änderung gilt nur für diesen Dokumenttyp.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-de.png" alt="Feldeinstellungen des Dokumenttyps Rechnung mit den Spalten Erforderlich, Schreibgeschützt, Versteckt, Überprüfung erforderlich, Zählt Als Korrektur, KI Nutzen, OCR und MATCH SCORE"><figcaption><p>Deutsche Feldeinstellungen mit den Eigenschaften Erforderlich, Schreibgeschützt, Versteckt und Überprüfung erforderlich.</p></figcaption></figure>

## Ein Feld finden und seine Eigenschaften ändern

1. Geben Sie unter **Suche nach Name** den Feldnamen oder die Bezeichnung ein. Dadurch wird die Liste gefiltert; das Feld selbst wird nicht verändert.
2. Suchen Sie die Zeile des Feldes. **Rechnungsnummer** hat zum Beispiel den technischen Namen `invoice_id`.
3. Passen Sie die Steuerelemente in dieser Zeile an und wählen Sie dann **Einstellungen speichern**. Dieselbe Speichern-Schaltfläche steht oberhalb und unterhalb der Tabelle zur Verfügung.

<figure><img src="../../../../../.gitbook/assets/fields-search-filtered-20261207-de.png" alt="Feldeinstellungen nach invoice_id gefiltert: nur die Zeile Rechnungsnummer bleibt, mit KI Nutzen, OCR und MATCH SCORE"><figcaption><p>Feldeinstellungen nach invoice_id gefiltert; OCR und MATCH SCORE bleiben sichtbar.</p></figcaption></figure>

| Steuerelement | Wofür es verwendet wird |
| --- | --- |
| **Erforderlich** | Markieren Sie Informationen, die für die Validierung vorhanden sein müssen. Prüfen Sie nach dieser Änderung das Validierungsergebnis des Dokuments. |
| **Schreibgeschützt** | Zeigt ein Feld an, ohne dass Benutzer seinen Wert bearbeiten können. Die anderen Kontrollkästchen der Zeile werden dadurch nicht gesperrt. |
| **Versteckt** | Hält das Feld aus der normalen Dokumentansicht heraus. Wenn Sie es einschalten, werden auch **Erforderlich** und **Überprüfung erforderlich** ausgeschaltet und beide Kontrollkästchen gesperrt. |
| **Überprüfung erforderlich** | Verlangt eine ausdrückliche Prüfung des Feldes. Diese Option erstellt keine Vergleichsregel und keinen regulären Ausdruck; benutzerdefinierte Validierungsregeln werden gesondert eingerichtet. |
| **Zählt Als Korrektur** | Ist die Option ausgeschaltet, wird eine Änderung des Wertes dieses Feldes in der Touchless-Rate nicht als manuelle Korrektur gezählt. |
| **KI Nutzen** | **Default** behält das eingebaute Verhalten des Feldes bei, **Yes** fordert die KI-Extraktion für dieses Feld an und **No** schaltet sie aus, sodass das Feld nicht von der KI gefüllt wird. Die Zeile zeigt an, ob die Extraktion angefordert ist. |
| **OCR** | Geben Sie den OCR-Konfidenzschwellenwert des Feldes ein. Das ist eine Zahl, kein Ein/Aus-Schalter und keine Spracheinstellung. Eine neue Zeile beginnt bei 50. |
| **MATCH SCORE** | Geben Sie den Abgleichsschwellenwert des Feldes ein. Das ist eine Zahl, kein Ein/Aus-Schalter. Eine neue Zeile beginnt bei 50. |

Die Schieberegler **OCR** und **MATCH SCORE** unter **Erkennungseinstellungen** schreiben ihren Wert in jede Zeile der Feldliste und ersetzen dabei jeden feldspezifischen Wert. Die Kontrollkästchen direkt unter den Spaltentiteln wenden **Erforderlich**, **Schreibgeschützt**, **Versteckt** oder **Überprüfung erforderlich** auf die gesamte Liste an. Prüfen Sie die betroffenen Zeilen, bevor Sie **Einstellungen speichern** wählen.

{% hint style="warning" %}
**Standardeinstellungen wiederherstellen** setzt alle Feldeinstellungen des Dokumenttyps (Erforderlich, Schreibgeschützt, Versteckt, Überprüfung erforderlich, Schwellenwerte, Anzeigenamen, KI Nutzen und Zählt Als Korrektur) sofort zurück, ohne Bestätigung und ohne **Einstellungen speichern**. Felder und Gruppen, die Sie angelegt haben, bleiben erhalten. Verwenden Sie die Funktion nur, wenn Sie alle Ihre Änderungen ersetzen möchten.
{% endhint %}

## Eigenschaften kombinieren

**Versteckt** und **Erforderlich** schließen sich aus: Wenn Sie **Versteckt** einschalten, werden für die Zeile **Erforderlich** und **Überprüfung erforderlich** ausgeschaltet. **Schreibgeschützt** lässt sich mit **Erforderlich** kombinieren; stellen Sie sicher, dass ein solches Feld durch die Extraktion oder ein Skript gefüllt wird, sonst können Benutzer das Dokument nicht abschließen.

## Weitere Steuerelemente in dieser Ansicht

- **Neue Gruppe erstellen** und **Feld erstellen** fügen eine Gruppe oder ein Feld hinzu. Siehe [Felder hinzufügen und bearbeiten](adding-and-editing-fields.md).
- **Stammdaten-Einstellungen** öffnet die [Stammdaten-Konfiguration](master-data-settings.md).
- Die Kontrollkästchen ganz links wählen Felder aus. Das danebenliegende Menü bietet für die ausgewählten Felder **Feldgruppe neu zuordnen** an.
- Das **info**-Symbol zeigt Feldinformationen an. Das Papierkorb-Symbol löscht nach einer Bestätigung ein selbst angelegtes Feld und ist für Standardfelder gesperrt. Das Übersetzungssymbol öffnet **Übersetzungsschlüssel aktualisieren** für die Feldbezeichnung.
- Für einen Untertyp hat die Seite einen zweiten Reiter, der nach dem übergeordneten Dokumenttyp benannt ist und auf **Fields (ReadOnly)** endet; er zeigt die Felder des übergeordneten Dokumenttyps.

Weitere Informationen zu Validierung und Abgleich finden Sie unter [Validierung und Match Score festlegen](setting-validation-and-match-score.md).
