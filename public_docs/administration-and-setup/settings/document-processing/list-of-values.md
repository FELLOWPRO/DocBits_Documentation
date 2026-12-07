# Wertelisten

## Überblick

Eine Werteliste liefert vordefinierte Auswahlmöglichkeiten für ein Feld, etwa Rechnungstypen oder Währungen. Jeder Eintrag hat einen gespeicherten **Wert** und kann **Synonyme** sowie übersetzte **Bezeichnungen** haben. Verwenden Sie Listen, wenn Sie Dropdowns in den [Feldern](../global-settings/document-types/fields/) und die Feldvalidierung konfigurieren.

Listen und Einträge können auf eine Unterorganisation begrenzt werden. Übersetzungen steuern die Bezeichnung, die für eine Sprache angezeigt wird; der zugrunde liegende Wert bleibt gleich. Ist für die Sprache des Benutzers keine Bezeichnung vorhanden, dient der zugrunde liegende Wert als Rückfall.

## So öffnen Sie die Listen

Öffnen Sie **Settings → Document Processing** (Seitenleistengruppe **Dokumentenverarbeitung**), klappen Sie **Lookup Master Data** auf und wählen Sie **List of Values**.

Mit **Listen durchsuchen** finden Sie eine Liste im linken Bereich. Wählen Sie ihren Namen, um rechts die Einträge zu öffnen. Das Ordnersymbol mit Stern kennzeichnet eine Systemliste; die Zahl daneben zeigt die geladene Anzahl ihrer Einträge.

<figure><img src="../../../.gitbook/assets/s150-list_of_values_1-de.png" alt="Deutsche Wertelistenübersicht; konfigurierte Listennamen sind ausgeblendet."><figcaption><p>Deutsche Wertelistenübersicht; konfigurierte Listennamen sind ausgeblendet.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc-36-selected-system-list-de-20261031.png" alt="Eine ausgewählte Systemliste öffnet die Eintragstabelle; die Zeilenwerte sind ausgeblendet."><figcaption><p>Eine ausgewählte Systemliste öffnet die Eintragstabelle. A-Z und Z-A sortieren nach Wert; Zeile hinzufügen öffnet das Eingabeformular.</p></figcaption></figure>

## Liste erstellen

1. Wählen Sie **Neu** über den Listennamen.
2. Tragen Sie unter **Name** den Listennamen ein und wählen Sie bei Bedarf **Unter-Organisationen**, um den Geltungsbereich einzuschränken.
3. **Speichern** erstellt die Liste. Das **X** schließt den Dialog, ohne eine neue Liste anzulegen.

<figure><img src="../../../.gitbook/assets/dbdc-36-new-list-de-20261031.png" alt="Neu öffnet den leeren Dialog Neue Liste erstellen mit Name, Unter-Organisationen, X und Speichern. In dieser Ansicht wurde keine Liste gespeichert."><figcaption><p>Neu öffnet den leeren Dialog Neue Liste erstellen mit Name, Unter-Organisationen, X und Speichern. In dieser Ansicht wurde keine Liste gespeichert.</p></figcaption></figure>

Eigene Listen können über das Dreipunktmenü neben ihrem Namen und **Löschen** entfernt werden; bestätigen Sie nur die beabsichtigte Liste. Systemlisten besitzen kein Löschmenü und können nicht gelöscht werden.

## Einträge hinzufügen und bearbeiten

1. Wählen Sie die Liste links und anschließend **Zeile hinzufügen** über ihrer Tabelle.
2. Geben Sie den gespeicherten **Wert** und bei Bedarf eine **Unterorganisation** ein.
3. Ergänzen Sie bei Bedarf **Synonyme**. Bestätigen Sie jedes Synonym mit **Enter**, damit es als eigener Eintrag im Feld erscheint.
4. Wählen Sie unter **Übersetzungen** eine **Sprache** und geben Sie eine nicht leere **Bezeichnung** ein. Für einen neuen Eintrag ist mindestens eine vollständige Übersetzung erforderlich.
5. **Speichern** legt den Eintrag an. **Abbrechen** oder das **X** schließt das Formular ohne Speichern.

<figure><img src="../../../.gitbook/assets/dbdc-36-add-row-de-20261031.png" alt="Zeile hinzufügen öffnet Werte erstellen unterhalb der Tabelle: Wert, Unterorganisation, Synonyme, Sprache, Bezeichnung und Übersetzung hinzufügen. Speichern legt den Eintrag an; Abbrechen verwirft den ungespeicherten Entwurf."><figcaption><p>Zeile hinzufügen öffnet Werte erstellen unterhalb der Tabelle: Wert, Unterorganisation, Synonyme, Sprache, Bezeichnung und Übersetzung hinzufügen. Speichern legt den Eintrag an; Abbrechen verwirft den ungespeicherten Entwurf.</p></figcaption></figure>

Zum Bearbeiten wählen Sie eine Zeile oder **Bearbeiten** im Menü **Aktionen**. Geschützte Felder bleiben schreibgeschützt; der gespeicherte Wert kann nach vorhandenen Übersetzungen gesperrt sein. **Abbrechen** verwirft die ungespeicherten Änderungen.

**Duplizieren** im Zeilenmenü erstellt einen weiteren Eintrag. Für mehrere Einträge wählen Sie deren Kontrollkästchen und das Kopiersymbol über der Tabelle. **Löschen** ist für eigene Einträge verfügbar und entfernt den ausgewählten Eintrag; Systemeinträge bieten diese Aktion nicht. Eine Systemliste kann sowohl geschützte als auch eigene Einträge enthalten.

## Übersetzungen hinzufügen

Wählen Sie im Eintragsformular **Sprache** und tragen Sie die **Bezeichnung** ein. Mit **Übersetzung hinzufügen** ergänzen Sie eine weitere Sprache und Bezeichnung. Vervollständigen oder entfernen Sie zusätzliche leere Übersetzungszeilen vor dem Speichern. Wenn eine Übersetzungszeile entfernt werden darf, entfernt ihr Papierkorbsymbol diese zunächst aus dem Formular; erst das Speichern übernimmt die Änderung.

Die Bezeichnung kann je Sprache abweichen, der technische Wert bleibt gleich. Fehlt die Bezeichnung für die aktive Sprache, wird der technische Wert angezeigt. Systemeinträge und geerbte Übersetzungen können geschützte Felder enthalten; ändern Sie nur die dafür freigegebenen eigenen Angaben.
