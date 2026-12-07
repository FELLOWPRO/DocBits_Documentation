# Felder

Die Seite **Feldeinstellungen** eines Dokumenttyps listet jedes Feld auf, das DocBits für diesen Typ extrahiert oder speichert. Hier legen Sie fest, welche Felder die Validierung benötigt und wie sicher die Erkennung für jedes einzelne sein muss. Öffnen Sie die Seite über die Karte des Dokumenttyps: **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, dann **Felder** auf der Karte.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-de.png" alt="Seite Feldeinstellungen des Dokumenttyps Rechnung: Regler OCR und MATCH SCORE und Button Standardeinstellungen wiederherstellen oben, darunter die Gruppe Details der Rechnung mit einer Zeile je Feld und den Spalten Erforderlich, Schreibgeschützt, Versteckt, Überprüfung erforderlich, Zählt Als Korrektur, KI Nutzen, OCR, MATCH SCORE und Formel"><figcaption>Die Seite <strong>Feldeinstellungen</strong> des Dokumenttyps Rechnung. Die Schalter und Schwellenwerte in einer Zeile gelten für dieses eine Feld.</figcaption></figure>

## Überblick

Jedes Feld lässt sich anpassen, um die Genauigkeit und Effizienz von Datenerfassung und Validierung zu optimieren. Eine Änderung auf dieser Seite gilt nur für den Dokumenttyp; andere Dokumenttypen behalten ihre eigenen Feldeinstellungen. Wann und warum Sie Feldeinstellungen ändern sollten, steht unter [Zweck und Verwendung](purpose-and-use.md).

## Was die Seite steuert

* **Erkennungseinstellungen**: Die Regler **OCR** und **MATCH SCORE** oben schreiben ihren Wert auf einmal in die Zellen **OCR** und **MATCH SCORE** **aller** Feldzeilen des Dokumenttyps (die Regler zeigen den höchsten in den Zeilen gefundenen Wert). Anschließend können Sie den Wert einzelner Felder in deren eigener Zeile ändern.
* **Standardeinstellungen wiederherstellen** (roter Button): setzt **alle** Feldeinstellungen dieses Dokumenttyps zurück, nicht nur die Regler: Erforderlich, Schreibgeschützt, Versteckt, Überprüfung erforderlich, die Schwellenwerte, geänderte Anzeigenamen, KI Nutzen und **Zählt Als Korrektur**. Felder und Gruppen, die Sie selbst angelegt haben, bleiben erhalten. Die Wirkung tritt sofort ein, ohne Bestätigung und ohne **Einstellungen speichern**; verwenden Sie den Button daher nur, wenn Sie alle Änderungen des Dokumenttyps verwerfen möchten.
* **Feldgruppen**: Die Felder sind nach Bereichen des Dokuments gruppiert, etwa *Rechnungsdetails*, *Zahlungsdetails* und *Bestellung*. **Feld erstellen** in einer Gruppenüberschrift fügt der Gruppe ein Feld hinzu. **Neue Gruppe erstellen** fragt nach einem **Namen** (ohne Leerzeichen) und einem **Titel** und legt die Gruppe sofort an. Eine selbst angelegte Gruppe lässt sich mit dem Papierkorb-Symbol in ihrer Überschrift löschen; Standardgruppen sind gesperrt.
* **Suche nach Name**: filtert die Liste während der Eingabe; berücksichtigt werden der Anzeigename, der technische Name und der Gruppentitel.
* **Einstellungen speichern**: schreibt die in den Feldzeilen vorgenommenen Änderungen (Schalter, Schwellenwerte, Anzeigenamen). Das Anlegen eines Feldes oder einer Gruppe wird sofort gespeichert und braucht diesen Button nicht; **Standardeinstellungen wiederherstellen** wirkt ebenfalls sofort.
* **Stammdaten-Einstellungen**: öffnet die Lookup-Stammdaten des Dokumenttyps.

## Die Spalten einer Feldzeile

* **Felder**: ein Eingabefeld mit dem Namen, den Benutzer sehen (dem Anzeigenamen), und dem technischen Namen des Feldes in kleiner Schrift. Den Anzeigenamen können Sie direkt in der Zeile bearbeiten und mit **Einstellungen speichern** sichern. Der technische Name und der Datentyp lassen sich nicht ändern.
* **Erforderlich**: Das Dokument kann die Validierung nicht abschließen, solange das Feld leer ist.
* **Schreibgeschützt**: Der Wert wird angezeigt, kann aber bei der Validierung nicht bearbeitet werden.
* **Versteckt**: Das Feld wird in der Oberfläche nicht angezeigt. Wenn Sie es einschalten, werden für die Zeile auch **Erforderlich** und **Überprüfung erforderlich** ausgeschaltet und beide Kontrollkästchen gesperrt.
* **Überprüfung erforderlich**: Der Wert muss die Validierungsregeln des Feldes bestehen, bevor das Dokument validiert werden kann.
* **Zählt Als Korrektur**: Ist die Option ausgeschaltet, wird eine Änderung des Wertes dieses Feldes in der Touchless-Rate nicht als manuelle Korrektur gezählt. Lassen Sie sie bei normalen Feldern eingeschaltet.
* **KI Nutzen**: ob die KI-Extraktion das Feld füllt. **Standard** behält das eingebaute Verhalten des Feldes bei, **Ja** und **Nein** erzwingen das Verhalten für dieses Feld. Das Ende jeder Option (**angefordert** / **nicht angefordert**) sagt, was die Extraktion derzeit mit dem Feld macht.
* **OCR** und **MATCH SCORE**: Schwellenwerte für dieses eine Feld. Zeilen tragen immer einen Wert (50, sofern nicht geändert); ein Verhalten „leer bedeutet Regler verwenden“ gibt es nicht.
* Die Symbole am Zeilenende: Das Papierkorb-Symbol löscht ein selbst angelegtes Feld (Standardfelder sind gesperrt; Sie bestätigen **Are you sure?**), ein weiteres Symbol öffnet **Übersetzungsschlüssel aktualisieren** für die Feldbezeichnung, und das Info-Symbol zeigt einen Tooltip.

Das Kontrollkästchen in der Kopfzeile der Spalten **Erforderlich**, **Schreibgeschützt**, **Versteckt** und **Überprüfung erforderlich** schaltet diese Spalte für alle Felder des Dokumenttyps auf einmal ein oder aus. Lassen sich einzelne Einstellungen nicht anwenden, bittet eine Meldung darum, die Zeilen zu prüfen.

## Ein Feld bearbeiten

Für ein vorhandenes Feld gibt es keinen Bearbeitungsdialog. Ändern Sie den Anzeigenamen in der Zelle **Felder** der Zeile, ändern Sie die Schalter und Schwellenwerte in derselben Zeile und klicken Sie auf **Einstellungen speichern**. Der Name und der Datentyp eines vorhandenen Feldes lassen sich nicht ändern; für einen anderen Namen oder Typ legen Sie ein neues Feld an.

Um Felder in eine andere Gruppe zu verschieben, markieren Sie sie in der ersten Spalte, wählen im Menü der Tabellenüberschrift **Feldgruppe neu zuordnen** und wählen dann die Zielgruppe.

<figure><img src="../../../../../.gitbook/assets/fields-use-ai-dropdown-20261207-de.png" alt="Feldeinstellungen mit geöffnetem Dropdown KI Nutzen der Zeile Rechnungsnummer: Standard, Ja und Nein, jeweils mit angefordert oder nicht angefordert"><figcaption><p>Das Dropdown <strong>KI Nutzen</strong> einer Feldzeile bietet <strong>Standard</strong>, <strong>Ja</strong> und <strong>Nein</strong>.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-translation-key-20261207-de.png" alt="Dialog Übersetzungsschlüssel aktualisieren für das Feld invoice_id mit Feld Name, Titel und Übersetzungsschlüssel und den Buttons Zurück und Update"><figcaption><p>Das Übersetzungs-Symbol am Zeilenende öffnet <strong>Übersetzungsschlüssel aktualisieren</strong>.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-group-20261207-de.png" alt="Dialog Details zur Dokumentenart für eine neue Feldgruppe mit Name, Titel, Abbrechen und Speichern"><figcaption><p><strong>Neue Gruppe erstellen</strong> fragt nach einem Namen ohne Leerzeichen und einem Titel.</p></figcaption></figure>

## Dokumenttypen mit Untertypen

Wird die Seite für einen Untertyp geöffnet, zeigt sie einen zweiten Reiter, der nach dem übergeordneten Dokumenttyp benannt ist und auf **Fields (ReadOnly)** endet. Er listet die vom übergeordneten Dokumenttyp geerbten Felder zur Ansicht auf; geändert werden sie am übergeordneten Dokumenttyp.

{% hint style="info" %}
Das Hinzufügen eines Feldes, auch eines Feldes mit Zusatzkosten, wird Schritt für Schritt unter [Neue Felder mit Zusatzkosten](new-fields-with-charges.md) beschrieben. Der Dialog selbst steht unter [Felder hinzufügen und bearbeiten](adding-and-editing-fields.md).
{% endhint %}

## Empfehlungen

* Markieren Sie nur Felder als **Erforderlich**, die Sie nachgelagert wirklich benötigen, zum Beispiel für den Export. Jedes erforderliche Feld blockiert die Validierung, solange es leer ist.
* Verwenden Sie **Überprüfung erforderlich** nur für kritische Werte, etwa Beträge. Jedes erzwungene Feld verursacht bei jedem Dokument eine manuelle Prüfung.
* Belassen Sie die Werte für OCR und MATCH SCORE bei 50, bis Sie ein Muster aus unnötigen oder verpassten Warnungen erkennen, und ändern Sie die Schwellenwerte dann nur in den Zeilen der betroffenen Felder. Das Bewegen eines Reglers überschreibt den Wert jeder Feldzeile.
* Testen Sie jede Änderung mit einigen echten Dokumenten des Dokumenttyps, bevor Sie sich darauf verlassen. Nehmen Sie die Änderung in einer Kundenumgebung zuerst in einer Testorganisation vor.
* Wenn sich etwas nicht wie erwartet verhält, siehe [Fehlerbehebung](troubleshooting-2.md).
