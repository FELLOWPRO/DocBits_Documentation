# Wertelisten

## Überblick

Eine Werteliste liefert vordefinierte Auswahlmöglichkeiten für ein Feld, etwa Rechnungstypen oder Währungen. Jeder Eintrag hat einen gespeicherten **Wert** und kann **Synonyme** sowie übersetzte **Bezeichnungen** haben. Verwenden Sie Listen, wenn Sie Dropdowns in den [Feldern](../global-settings/document-types/fields/) und die Feldvalidierung konfigurieren.

Listen und Einträge können auf eine Unterorganisation begrenzt werden. Übersetzungen steuern die Bezeichnung, die für eine Sprache angezeigt wird; der zugrunde liegende Wert bleibt gleich.

Ändern Sie eine Liste, wenn sich Ihre Stammdaten ändern, zum Beispiel wenn ein neuer Rechnungstyp eingeführt wird. Felder und Validierungsregeln, die auf eine Liste verweisen, lesen deren Einträge. Prüfen Sie daher, wo eine Liste verwendet wird, bevor Sie Einträge umbenennen oder löschen.

## So öffnen Sie die Listen

Öffnen Sie **Einstellungen → Dokumentenverarbeitung** (Seitenleistengruppe **Dokumentenverarbeitung**), klappen Sie **Stammdaten** auf und wählen Sie **Liste von Werten**.

Mit **Listen durchsuchen** finden Sie eine Liste im linken Bereich. Wählen Sie ihren Namen, um rechts die Einträge zu öffnen. Eine Zahl neben dem Listennamen zeigt die geladene Anzahl ihrer Einträge. Das Ordnersymbol mit Stern kennzeichnet eine Systemliste.

<figure><img src="../../../.gitbook/assets/s150-list_of_values_1-de.png" alt="Deutsche Wertelistenübersicht mit Listensuche und Neu, bevor eine Liste ausgewählt ist; konfigurierte Listennamen sind ausgeblendet."><figcaption><p>Wählen Sie im linken Bereich eine Liste, um ihre Einträge zu öffnen. Konfigurierte Listennamen sind in dieser Übersicht ausgeblendet.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/list-of-values-toolbar-20261207-de.png" alt="Liste Invoice Type im linken Bereich ausgewählt; die Symbolleiste zeigt Sortieren nach Wert mit A-Z und Z-A, CSV importieren und Zeile hinzufügen über der Tabelle mit Wert, Unterorganisation, Synonyme, Sprache und Bezeichnung"><figcaption><p>Eine ausgewählte Liste öffnet die Eintragstabelle. Die Symbolleiste bietet Sortierung, <strong>CSV importieren</strong> und <strong>Zeile hinzufügen</strong>.</p></figcaption></figure>

### Die Eintragstabelle

Die Symbolleiste über der Tabelle bietet **Sortieren nach: Wert** mit **A-Z** und **Z-A**, **CSV importieren** und **Zeile hinzufügen**. Die Tabelle hat die Spalten **Wert**, **Unterorganisation**, **Synonyme**, **Sprache** und **Bezeichnung** sowie ein Menü **Aktionen** je Zeile.

- Wählen Sie die Spaltenüberschrift **Wert**, **Unterorganisation** oder **Synonyme**, um nach dieser Spalte zu sortieren.
- Ziehen Sie eine Spaltenüberschrift, um die Spaltenreihenfolge zu ändern. Die Reihenfolge wird nur in Ihrem Browser gespeichert und ändert sich daher für andere Benutzer nicht.
- Verwenden Sie das Kontrollkästchen in einer Zeile oder das Kontrollkästchen in der Kopfzeile, um alle Zeilen auszuwählen. Sind Zeilen ausgewählt, erscheint über der Tabelle ein Kopiersymbol für **Duplizieren**.

## Listen hinzufügen oder löschen

### Eine neue Werteliste erstellen

1. Wählen Sie **Neu** über den Listennamen im linken Bereich.
2. Geben Sie einen **Namen** ein. Der Name darf nur Buchstaben und Unterstriche enthalten und muss eindeutig sein; ein bereits vorhandener Name wird mit „Already exists“ abgelehnt.
3. Wählen Sie bei Bedarf **Unter-Organisationen**, um die Liste einzuschränken. Lassen Sie das Feld leer, wenn die Liste für die gesamte Organisation verfügbar sein soll.
4. **Speichern** erstellt die Liste. Mit dem **X** schließen Sie den Dialog, ohne eine Liste anzulegen.

<figure><img src="../../../.gitbook/assets/dbdc-36-new-list-de-20261031.png" alt="Leerer Dialog Neue Liste erstellen mit Name, Unter-Organisationen, X und Speichern"><figcaption><p>Neu öffnet diesen Dialog. Der Name identifiziert die Liste; Unter-Organisationen begrenzt ihren Geltungsbereich. Speichern erstellt die Liste.</p></figcaption></figure>

### Eine Liste löschen

Öffnen Sie bei einer Liste, die Ihre Organisation erstellt hat, das Dreipunktmenü neben ihrem Namen und wählen Sie **Löschen**. Ein Bestätigungsdialog fragt, ob Sie sie entfernen möchten. Bestätigen Sie nur die beabsichtigte Liste. Systemlisten haben kein Löschmenü.

## Werte einer vorhandenen Liste hinzufügen, bearbeiten oder entfernen

### Werte manuell hinzufügen

1. Wählen Sie die Liste im linken Bereich.
2. Wählen Sie **Zeile hinzufügen** über der Tabelle. Unterhalb der Tabelle öffnet sich das Formular **Werte erstellen**.
3. Geben Sie den gespeicherten **Wert** und bei Bedarf seine **Unterorganisation** ein.
4. Ergänzen Sie bei Bedarf **Synonyme**. Bestätigen Sie jedes mit **Enter**, damit es zu einem eigenen Eintrag im Feld wird.
5. Wählen Sie unter **Übersetzungen** eine **Sprache** und geben Sie eine nicht leere **Bezeichnung** ein. Für einen neuen Eintrag ist mindestens eine vollständige Übersetzung erforderlich.
6. **Speichern** legt den Eintrag an; **Abbrechen** schließt das Formular ohne Speichern.

<figure><img src="../../../.gitbook/assets/dbdc-36-add-row-de-20261031.png" alt="Zeile hinzufügen öffnet Werte erstellen unterhalb der Tabelle: Wert, Unterorganisation, Synonyme, Sprache, Bezeichnung, Übersetzung hinzufügen, Abbrechen und Speichern"><figcaption><p>Zeile hinzufügen öffnet das Eingabeformular unterhalb der Tabelle. Geben Sie vor dem Speichern den Wert und mindestens eine Sprachbezeichnung ein; Abbrechen verlässt das Formular, ohne einen Eintrag zu speichern.</p></figcaption></figure>

### Vorhandene Werte bearbeiten

Wählen Sie eine Zeile, um unterhalb der Tabelle das Formular **Wert bearbeiten** zu öffnen, oder verwenden Sie **Bearbeiten** im Menü **Aktionen** der Zeile. Ändern Sie die bearbeitbaren Felder und wählen Sie **Änderungen speichern**. **Abbrechen** oder das **X** in der Kopfzeile des Formulars verwirft die ungespeicherte Änderung. Wenn Sie dieselbe Zeile erneut wählen, schließt sich das Formular. Geschützte Felder bleiben schreibgeschützt; der gespeicherte Wert kann außerdem gesperrt sein, sobald Übersetzungen vorhanden sind.

Das Zeilenmenü bietet auch **Duplizieren**. Um mehrere Einträge zu duplizieren, wählen Sie deren Kontrollkästchen und verwenden das Kopiersymbol über der Tabelle. Das Duplizieren erzeugt zusätzliche Einträge.

### Werte löschen

Bei einem Eintrag, den Ihre Organisation erstellt hat, enthält das Menü **Aktionen** der Zeile die Aktion **Löschen**. **Löschen** entfernt den Eintrag sofort. Es gibt keinen Bestätigungsdialog und kein Rückgängigmachen; wählen Sie die Aktion daher nur für einen Eintrag, den Sie wirklich entfernen möchten. (Das Löschen einer ganzen Liste fragt dagegen nach einer Bestätigung.) Systemeinträge bieten diese Aktion nicht.

## Werte aus CSV importieren

Mit **CSV importieren** fügen Sie viele Einträge der ausgewählten Liste auf einmal hinzu oder aktualisieren sie, statt sie einzeln mit **Zeile hinzufügen** einzugeben. Verwenden Sie die Funktion für das erstmalige Laden einer großen Stammdatenliste oder für regelmäßige Massenaktualisierungen aus einem anderen System.

1. Wählen Sie die Liste im linken Bereich und in der Symbolleiste **CSV importieren**. Der Dialog **Werte aus CSV importieren** öffnet sich für diese Liste.
2. Wenn Sie eine Vorlage benötigen, laden Sie im Dialog **Beispiel-CSV: eine Sprache** oder **Beispiel-CSV: mehrere Sprachen** herunter.
3. Wählen Sie die **Datei** (eine `.csv`-Datei).
4. Legen Sie das **Begrenzungszeichen** fest. Standard ist `;`; `,` steht ebenfalls zur Wahl. Wählen Sie das Zeichen, das Ihre Datei tatsächlich verwendet, sonst wird die Kopfzeile nicht erkannt.
5. Wählen Sie optional eine **Unterorganisation** (nur sichtbar, wenn Ihre Organisation Unterorganisationen hat), um die importierten Einträge ihr zuzuordnen.
6. Legen Sie bei einer alten einsprachigen Datei mit einer Spalte `label` die **Sprache der Spalte „label“** fest (Feld **Sprache der Spalte label**). Standard ist Englisch; bei Dateien mit einer Spalte je Sprache ist die Angabe nicht nötig.
7. Wählen Sie **CSV importieren**. Die Schaltfläche bleibt deaktiviert, bis eine Datei gewählt ist. **Schließen** verlässt den Dialog ohne Import.

<figure><img src="../../../.gitbook/assets/list-of-values-import-csv-20261207-de.png" alt="Dialog Werte aus CSV importieren mit den Beispiel-CSV-Links, Datei, Begrenzungszeichen, Unterorganisation und Sprache der Spalte label, Schließen und CSV importieren"><figcaption><p>Der Dialog <strong>Werte aus CSV importieren</strong> für die ausgewählte Liste. Es ist keine Datei gewählt, daher ist <strong>CSV importieren</strong> noch deaktiviert.</p></figcaption></figure>

**Dateiformat**

- Die erste Zeile benennt die Spalten. Die Namen unterscheiden nicht zwischen Groß- und Kleinschreibung, und die Reihenfolge spielt keine Rolle.
- `value` ist erforderlich. Fügen Sie mindestens eine Sprachspalte mit den Sprachcodes `en-us`, `de`, `fr`, `es-es`, `it`, `nl` oder `zh` hinzu. Eine Spalte `synonyms` ist optional.
- Nur gefüllte Zellen werden geschrieben. Eine leere Zelle oder eine in der Datei fehlende Sprachspalte lässt die vorhandene Bezeichnung in dieser Sprache unverändert; eine einsprachige Datei entfernt daher nie Bezeichnungen in anderen Sprachen.
- Einträge, die in der Liste bereits existieren, werden aktualisiert statt dupliziert; derselbe Wert darf in einer Datei nicht zweimal vorkommen.
- Ein Wert darf höchstens 100 Zeichen und eine Bezeichnung höchstens 255 Zeichen lang sein.

Nach dem Import meldet der Dialog, wie viele Werte und Bezeichnungen erstellt und aktualisiert wurden. Wird die Datei abgelehnt, listet der Dialog die betroffenen Zeilen mit dem Grund auf, zum Beispiel eine fehlende Spalte `value`, eine nicht unterstützte Sprachspalte oder ein doppelter Wert, und aus der Datei wird nichts gespeichert. Korrigieren Sie die Zeilen und importieren Sie erneut.

## Übersetzungen zu Ihren Werten hinzufügen

Wählen Sie im Eintragsformular die **Sprache** und tragen Sie die **Bezeichnung** ein. Verfügbar sind Englisch, Deutsch, Französisch, Spanisch, Italienisch, Niederländisch und Chinesisch. Mit **Übersetzung hinzufügen** ergänzen Sie eine weitere Sprache und Bezeichnung. Vervollständigen oder entfernen Sie zusätzliche leere Übersetzungszeilen vor dem Speichern. Wenn eine Übersetzungszeile entfernt werden darf, entfernt ihr Papierkorbsymbol diese Übersetzung aus dem Formular; speichern Sie das Formular, um die Änderung zu übernehmen.

## Systemlisten und Systemzeilen

Systemlisten sind mit einem Ordnersymbol mit Stern gekennzeichnet und können nicht gelöscht werden. Sie können zusätzliche Einträge enthalten, die Ihre Organisation erstellt hat.

Systemeinträge und geerbte Übersetzungen haben geschützte Felder. Verwenden Sie die bearbeitbaren Steuerelemente für die eigenen Einträge und Übersetzungen Ihrer Organisation. Das Fehlen der Aktion „Löschen“ kennzeichnet einen geschützten Eintrag; eine Systemliste kann sowohl geschützte als auch von der Organisation erstellte Einträge enthalten.

## Video-Tutorial: Stammdaten und Wertelisten

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/de.mp4" %}
Stammdatenquellen, Wertelisten und Stammdaten-Einstellungen in DocBits
{% endembed %}

Das Video zeigt die Stammdatenquellen, die Wertelisten und die Stammdaten-Einstellungen eines Dokumenttyps.
