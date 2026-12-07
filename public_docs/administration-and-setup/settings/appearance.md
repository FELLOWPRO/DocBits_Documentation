# Appearance

**Appearance** gibt einem Administrator die Möglichkeit, der Kopie von DocBits in seiner Organisation ein eigenes Erscheinungsbild zu geben: die primäre App-Farbe, ein Farbthema für den hellen und den dunklen Modus, Eckenradius, Dichte, Schatten und Schriftart. Jeder in der Organisation sieht das Ergebnis nach dem nächsten Laden der Seite. Das Layout und das Verhalten einer Funktion ändern sich nie, nur die Darstellung.

> **Zugriff:** Appearance ist eine Seite nur für Administratoren. Öffnen Sie **Settings → Organization & Access → Appearance**.

## Wer es ändern kann

Nur Organisationsadministratoren können die Seite öffnen und ein Theme speichern oder zurücksetzen. Alle anderen in der Organisation sehen nur das Ergebnis.

## Aufbau der Seite

Die Kopfleiste oben rechts enthält vier Buttons, die für die gesamte Seite gelten:

| Button | Was er tut |
|---|---|
| **Import JSON** | Lädt eine Theme-Datei (`.json`) in den Editor. Gespeichert wird erst, wenn Sie auf **Save** klicken. |
| **Export** | Lädt das aktuell im Editor angezeigte Theme als `.json`-Datei herunter. Deaktiviert, solange das Theme einen Fehler hat (zum Beispiel eine ungültige Override-Zeile). |
| **Reset theme** | Entfernt nach einer Bestätigung das gespeicherte Organisationstheme. Deaktiviert, solange für die Organisation kein Theme gespeichert ist. |
| **Save** | Speichert die Seite: die App-Color und das Theme in einem Schritt. Deaktiviert, bis sich etwas geändert hat. |

Unter der Kopfleiste zeigt die Seite von oben nach unten diese Karten. Auf breiten Bildschirmen (ab 1280 px) stehen sie in einer Spalte links und die **Preview** bleibt rechts sichtbar; auf schmaleren Bildschirmen wandert die Vorschau unter die Karten.

| Karte | Inhalt |
|---|---|
| **Templates** | Drei fertige Start-Themes (DocBits Default, Christmas, Purple Glossy). **Apply** lädt eines in den Editor (noch nicht gespeichert); **Download** speichert seine `.json`-Datei. |
| **App-Color** | Die primäre Farbe der Oberfläche, zum Beispiel um Test-, Sandbox- und Produktionsumgebung zu unterscheiden. Siehe [App-Color festlegen](global-settings/company-information/defining-app-color-in-company-settings.md). |
| **General** | Name des Themes (bis zu 64 Zeichen), **Font**, **Corner radius**, **Density** und **Shadow**. |
| **Colours** | Die Tabs **Light** und **Dark** mit einem Farbfeld je Farbe, gruppiert in Surfaces, Brand, Neutrals, Status, Charts und, soweit vorhanden, Other. Eine eingeklappte, schreibgeschützte Liste **Derived colours** zeigt Farben, die DocBits aus den Farben oben berechnet (Hover-Zustände, Fokusringe und Ähnliches). |
| **Advanced overrides** | Eine Zeile `--token: value` pro Eintrag, für den seltenen Fall, dass die Bedienelemente oben nicht ausreichen. |

Ein **Save** gilt für alle Karten. Es gibt kein separates Speichern für die App-Color.

{% hint style="warning" %}
**Organisationsthemes sind für diese Organisation nicht verfügbar.** Wenn die Seite diesen Hinweis zeigt, antwortet der Theme-Dienst für Ihre Organisation nicht; das geschieht, wenn die Organisation nicht auf dem Release-Kanal Nova ist (siehe [Release-Kanal](global-settings/company-information/README.md#release-channel)). Vorlagen anwenden sowie das Speichern und Zurücksetzen des Themes sind dann deaktiviert und das DocBits-Standardtheme bleibt aktiv. Die Karte App-Color funktioniert weiterhin und kann gespeichert werden.
{% endhint %}

### Farben ändern

Jede Farbe hat ein Farbfeld (ein Klick öffnet die Farbauswahl des Browsers) und daneben ein Hex-Feld, in das Sie tippen oder einfügen können. Lassen Sie eine Farbe leer, um den DocBits-Standard für diese Farbe zu behalten: Das Feld zeigt den Standard als Platzhalter und das Farbfeld hat einen gestrichelten Rahmen, solange es leer ist. Mit dem Löschen-Button neben einem Feld leeren Sie es wieder. Wechseln Sie über die Tabs **Light** / **Dark** in den anderen Modus; eine Farbe, die Sie für den dunklen Modus nicht setzen, behält ihren eigenen DocBits-Standard für dunkel und übernimmt nicht den hellen Wert.

{% hint style="info" %}
Farben werden als Hex eingegeben: `#rrggbb` oder `#rrggbbaa` (mit Alpha). Namen und `rgb()`-Werte werden nicht akzeptiert, auch wenn die Fehlermeldung des Feldes `rgb()` erwähnt.
{% endhint %}

### Eckenradius, Dichte, Schatten und Schriftart

* **Corner radius**: `None`, `Small`, `Medium` (Standard), `Large` oder `Extra large`. Steuert, wie stark Karten, Buttons, Eingabefelder und Dialoge app-weit abgerundet sind.
* **Density**: `Compact`, `Comfortable` (Standard) oder `Spacious`. Steuert die Höhe von Buttons, Eingabefeldern und Tabellenzeilen sowie die Grundschriftgröße.
* **Shadow**: `None`, `Subtle`, `Default` oder `Strong`. Steuert, wie ausgeprägt die Schatten erhöhter Elemente sind.
* **Font**: eine kurze Liste mitgelieferter Schriftarten (Geist ist der DocBits-Standard; außerdem Inter, Roboto, IBM Plex Sans, Source Sans 3, Nunito Sans, Manrope, Kanit oder **System**, die Systemschrift des Besuchers). Jede Schriftart ist bereits enthalten, es muss nichts hochgeladen werden.

### Advanced overrides

Für ein Design-Token, das die Bedienelemente oben nicht direkt anbieten (zum Beispiel eine bestimmte Tabellenzeilenhöhe), ergänzen Sie eine Zeile unter **Advanced overrides**:

```
--table-row-h: 30px
```

Eine Überschreibung pro Zeile, `--token: value`, höchstens 100 Zeilen, jeder Wert bis zu 64 Zeichen. Eine ungültige Zeile (falsche Syntax, ein doppeltes Token, ein unbekanntes Token, ein Token, das sich nicht anpassen lässt, ein unzulässiger oder zu langer Wert oder ein Wert, der nicht zu dem passt, was das Token erwartet) wird unter dem Feld als Fehler aufgeführt. **Solange eine Zeile ungültig ist, lässt sich das Theme weder speichern noch exportieren**: Korrigieren oder löschen Sie die Zeile zuerst. Eine geänderte App-Color lässt sich währenddessen weiterhin speichern.

## Vorschau

Änderungen am Theme aktualisieren das Panel **Preview** sofort, ohne zu beeinflussen, was andere sehen. Die Vorschau hat eigene Tabs (Overview, Buttons, Forms, Surfaces, Indicators), damit Sie Kontrast und Lesbarkeit in den für Farbe empfindlichsten Teilen der Oberfläche prüfen können. Macht eine Änderung das Theme ungültig, zeigt die Vorschau weiterhin die letzte gültige Version.

Die einzige Ausnahme ist die **App-Color**: Während Sie eine Farbe eintippen oder auswählen, wendet DocBits sie in Ihrer eigenen Browsersitzung live auf die echte Anwendung an (Kopfleiste, Buttons, Tabs), nicht nur auf die Vorschau. Andere Benutzer sehen nichts, bis Sie auf **Save** klicken. Verlassen Sie die Seite ohne Speichern, wird die vorherige Farbe wiederhergestellt.

## Speichern und zurücksetzen

* **Save** schreibt die App-Color und das Theme für die gesamte Organisation. Der Button ist ausgegraut, bis sich etwas geändert hat. Der Theme-Teil wird nur gespeichert, wenn er gültig ist und Organisationsthemes verfügbar sind. Nach einem erfolgreichen Speichern sehen alle die Änderung nach dem nächsten Laden der Seite.
* **Reset theme** fragt nach einer Bestätigung („Remove the organisation theme and return to the default look?“), entfernt dann das gespeicherte Organisationstheme und bringt alle zum DocBits-Standardtheme zurück. Es ändert die App-Color **nicht**; verwenden Sie dafür den Button **Reset** der Karte App-Color. Ein Zurücksetzen lässt sich auf der Seite nicht rückgängig machen: Die Farben müssen neu eingegeben oder neu importiert werden.
* Ein fehlgeschlagenes Speichern oder Zurücksetzen führt das Problem über dem Editor auf und lässt die Seite unverändert.

Vor dem Speichern gibt es keine Kontrastprüfung; siehe [Tipps](#tipps).

## Export und Import

* **Export** lädt das aktuell im Editor angezeigte Theme (gespeichert oder nicht) als `.json`-Datei herunter, benannt nach dem Theme. Die Datei enthält nur die Farben, die Sie gesetzt haben, sowie Radius, Dichte, Schriftart und, falls geändert, Schatten und Overrides. Sie ist **keine** vollständige Palette. Um eine Datei oder einen Editorzustand mit der vollständigen Palette zu erhalten, wenden Sie zuerst die Vorlage **DocBits Default** an.
* **Import JSON** liest eine `.json`-Theme-Datei und lädt sie in den Editor. Sie muss weiterhin geprüft und gespeichert werden, um zu wirken. Eine ungültige oder über 32 KB große Datei wird mit einem Fehler abgelehnt, und nichts ändert sich. Die App-Color ist nicht Teil der Theme-Datei.

Export ist ein bequemer Weg, ein Theme vor Experimenten zu sichern oder das Aussehen einer Organisation auf eine andere zu übertragen.

## Was Benutzer sehen

Nach dem Speichern gilt das Theme für die gesamte Anwendung, jede Seite im hellen wie im dunklen Modus, für jedes Mitglied der Organisation nach dem nächsten Laden der Seite (nicht sofort für bereits geöffnete Sitzungen). Unterorganisationen und Lieferantenkonten übernehmen das Theme ihrer übergeordneten Organisation. Ein Zurücksetzen bringt alle beim nächsten Laden der Seite auf das DocBits-Standardaussehen zurück, als hätte es nie ein Organisationstheme gegeben.

## Tipps

* **Prüfen Sie den Kontrast in beiden Modi.** Der Editor warnt nicht vor Kombinationen mit geringem Kontrast (zum Beispiel eine helle Markenfarbe mit hellem Text). Nutzen Sie die Tabs Light und Dark der Vorschau, um vor dem Speichern zu prüfen, ob der Text lesbar bleibt.
* **Lassen Sie Statusfarben in Ruhe, wenn Sie keinen Grund haben, sie zu ändern.** Fehler-, Erfolgs-, Warn- und Infofarben behalten ihre Bedeutung in der gesamten Anwendung; eine Änderung kann dazu führen, dass ein Fehler auf den ersten Blick wie ein Erfolg aussieht.
* **Starten Sie mit einer vollständigen Palette.** Wenden Sie die Vorlage **DocBits Default** an, um für jede Grundfarbe einen Wert zum Bearbeiten zu haben, statt raten zu müssen, welche Farben es gibt.
* **Eine Theme-Änderung wirkt für jeden Benutzer der Organisation nach dem nächsten Laden der Seite.** Es gibt keine Vorschau für eine Teilgruppe von Benutzern; testen Sie das Ergebnis selbst im hellen und im dunklen Modus, bevor Sie dem Team sagen, dass es fertig ist.
