# Neue Version eines Formulars einrichten

Wenn sich zum Jahreswechsel Felder oder Positionen auf einem Formular ändern, können Sie beide Versionen gleichzeitig verarbeiten. Kopieren Sie dazu den bisherigen Untertyp und richten Sie die Kopie als neuen Untertyp desselben Dokumenttyps ein. Diese Einstellungen nehmen Sie in jeder Organisation separat vor. Dafür ist kein neuer Code erforderlich.

## Vorgehen

Führen Sie die Schritte 2 bis 9 in der **Testorganisation** aus. Wechseln Sie erst nach einem erfolgreichen Test in Schritt 10 zur **Produktivorganisation**.

1. **Formulare vergleichen.** Prüfen Sie Felder, Feldpositionen und Seitenzahl. Halten Sie jede Abweichung fest, damit Sie die Konfiguration anpassen können. Bewahren Sie für Schritt 9 je ein Muster beider Versionen auf.
2. **Bisherigen Untertyp kopieren.** Öffnen Sie unter **Dokument-Untertypen** beim bisherigen Untertyp das Menü **Aktionen** und wählen Sie **Kopieren**. Nehmen Sie das Jahr der neuen Version in den Namen auf. Den Namen können Sie später nicht mehr ändern. Öffnen Sie anschließend **Bearbeiten** und legen Sie den Titel fest. Siehe [Aktionen verwenden](using-actions.md).
3. **Felder und Layout prüfen.** Die Kopie enthält die Layouts und die Felder aus den eigenen Feldgruppen des Untertyps. Felder, die Sie einer Gruppe des übergeordneten Dokumenttyps hinzugefügt haben, müssen Sie erneut hinzufügen. Auch einzelne Einstellungen wie Werteliste und Feldbezeichnung können fehlen. Vergleichen Sie jedes Feld mit dem bisherigen Untertyp. Prüfen Sie neben der Einstellungsliste auch ein verarbeitetes Testdokument des neuen Untertyps. Ergänzen, entfernen oder verschieben Sie Felder entsprechend der neuen Version. Notieren Sie für Schritt 8 alle hinzugefügten, umbenannten und entfernten Felder. Siehe [Untertypen konfigurieren](configure-subtypes.md).
4. **Skripte erneut zuordnen.** Skripte, die nur für den bisherigen Untertyp gelten, werden nicht mitkopiert. Ordnen Sie die benötigten Skripte unter [Skripte](configure-subtypes.md#skripte) dem neuen Untertyp zu und aktivieren Sie sie.
5. **Zuordnung zum neuen Untertyp festlegen.** Durch das Kopieren ändern sich bestehende Regeln nicht. Sie können daher auch neue Formulare weiterhin dem bisherigen Untertyp zuordnen.
   * Prüfen Sie alle [Klassifizierungsregeln](../../document-processing/classification-and-extraction/README.md#klassifizierungsregeln), die den bisherigen Dokument-Untertyp angeben. Legen Sie für den neuen Untertyp eine eigene Regel mit einem eindeutigen Muster an, zum Beispiel dem Barcode der neuen Version. Der Dialog akzeptiert kein Muster, das bereits in einer anderen Regel verwendet wird. Ändern Sie stattdessen die alte Regel, erhalten auch passende alte Formulare den neuen Untertyp.
   * Wenn Ihre Organisation [KI-Modelle](../../document-processing/classification-and-extraction/README.md#ki-modelle) verwendet, prüfen Sie den Dokument-Untertyp der Labels. Im Bearbeitungsdialog eines Labels können Sie den Untertyp nicht auswählen. Bitten Sie Ihre DocBits-Beratung, die Zuordnung anzupassen.
6. **Weitere Verweise auf den bisherigen Untertyp prüfen.** Die folgenden Einstellungen gelten nicht automatisch für die Kopie. Ergänzen Sie den neuen Untertyp überall dort, wo die neue Version dasselbe Verhalten benötigt. Behalten Sie den bisherigen Untertyp bei, solange alte Formulare eingehen.
   * Prüfen Sie die [Bedingungen](rule-conditions-applies-when.md) zum Dokument-Untertyp in Validierungs-, Transformations- und Layout-Auswahlregeln.
   * Prüfen Sie [Layout-Auswahlregeln](layout-manager/layout-selection-rules.md), die auf ein Layout des bisherigen Untertyps verweisen. Die Kopie hat eigene Layouts.
   * Prüfen Sie [Workflows](../../../workflow/README.md) mit Bedingungen zum Untertyp.
   * Prüfen Sie Skripte für den gesamten Dokumenttyp, die den Untertyp im Code abfragen.
7. **Beispiele importieren und Modell trainieren.** [Importieren Sie Beispiel-PDFs](model-training/import-data-model-training.md) der neuen Version im Modelltraining und starten Sie das Training. Es wirkt sich auf die gesamte Organisation aus und gilt nur für neue Dokumente. [Testen Sie die Klassifizierung](model-training/testing-the-model.md), bevor Sie das Modell einsetzen. Beim Training werden Dokumenttyp und Herkunft eines Beispiels gespeichert. Der Untertyp wird dabei nicht gespeichert. Schritt 5 bleibt deshalb erforderlich.
8. **Export anpassen.** Beide Versionen verwenden dieselbe Exportkonfiguration, da DocBits sie anhand des Dokumenttyps auswählt.
   * Ergänzen Sie in der Zuordnungs- oder Exportdatei, etwa der XML-Ausgabe, alle in Schritt 3 neu hinzugefügten Felder, die das Zielsystem benötigt. Prüfen Sie die Einträge für umbenannte und entfernte Felder. Behalten Sie Einträge bei, die die alte Version noch braucht. Siehe [Export](../../document-processing/export/README.md).
   * Die Einstellung für den Export nicht zugeordneter Bestellpositionen wird pro Untertyp gespeichert und nicht kopiert. In den Bestelleinstellungen können Sie keinen Untertyp auswählen. Falls für den bisherigen Untertyp ein eigener Wert gilt, lassen Sie ihn von Ihrer DocBits-Beratung für den neuen Untertyp einrichten.
9. **Mit echten Beispielen testen.** Verarbeiten Sie in der Testorganisation mehrere neue Formulare und mindestens ein altes. Prüfen Sie jeweils Untertyp, Feldwerte, Layout, Workflow und Exportergebnis. Bei einem falschen Untertyp wiederholen Sie Schritt 5.
10. **Konfiguration in der Produktivorganisation wiederholen.** Führen Sie dort die Schritte 2 bis 8 aus und prüfen Sie die ersten verarbeiteten Dokumente. Der interne Schlüssel des Untertyps enthält die Organisation. Wählen oder erfassen Sie den Untertyp in den Regeln deshalb erneut, ohne den Wert aus der Testorganisation zu übernehmen. Löschen Sie den bisherigen Untertyp erst, wenn keine alten Formulare mehr eingehen und keine Dokumente dieser Version mehr vorhanden sind.

Eine Softwarebereitstellung ist nur erforderlich, wenn ein Skript, ein Export oder eine Integration neuen Code benötigt.

## Zuständigkeiten und Nachweise

| Schritt | Voraussetzung | Zuständig | Nachweis |
| --- | --- | --- | --- |
| 1. Formulare vergleichen | Neues Formular und bisheriger Untertyp | Beratung | Vergleichsnotizen und Musterdateien |
| 2. Untertyp kopieren | Schritt 1 | Administration | Neuer Untertyp mit Name und Titel in der Liste |
| 3. Felder und Layout prüfen | Schritte 1 und 2 | Administration | Vergleich der Feldeinstellungen, Layoutvorschau und Liste der Änderungen |
| 4. Skripte zuordnen | Schritte 2 und 3 | Administration | Aktive Einträge unter **Skripte** |
| 5. Zuordnung festlegen | Schritt 2 | Administration | Klassifizierungsregel für den neuen Untertyp |
| 6. Verweise prüfen | Schritte 2 und 3 | Administration | Liste der geprüften Regeln und Workflows |
| 7. Beispiele importieren und trainieren | Schritt 1 und Muster | Administration | Trainingsliste und Ergebnis des Klassifizierungstests |
| 8. Export anpassen | Feldliste aus Schritt 3 | ERP-Verantwortliche | Zuordnungsdatei mit neuen Feldern |
| 9. Beispiele testen | Schritte 3 bis 8 | Beratung | Verarbeitete Testdokumente beider Versionen |
| 10. Produktiv einrichten | Erfolgreicher Test in Schritt 9 | Administration | Produktiver Untertyp und erste verarbeitete Dokumente |

## Weiterführende Seiten

* [Dokument-Untertypen](document-sub-types.md)
* [Untertypen konfigurieren](configure-subtypes.md)
* [Aktionen verwenden](using-actions.md)
* [Modelltraining](model-training/README.md)
* [Klassifizierung und Extraktion](../../document-processing/classification-and-extraction/README.md)
* [Regelbedingungen (Applies when)](rule-conditions-applies-when.md)
* [Export](../../document-processing/export/README.md)
