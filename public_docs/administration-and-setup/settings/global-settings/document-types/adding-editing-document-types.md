# Hinzufügen und Bearbeiten von Dokumenttypen

Administratoren können einen benutzerdefinierten Dokumenttyp anlegen oder die Einstellungen eines bestehenden ändern. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** (Seitenleistengruppe **Dokumentenverarbeitung**). Die Seite trennt die mitgelieferten **Standard-Dokumenttypen** von den **Benutzerdefinierten Dokumenttypen**.

<figure><img src="../../../../.gitbook/assets/document-types-overview-20261104-de.png" alt="Die Seite Dokumenttypen: der Bereich Standard-Dokumenttypen mit der Rechnung-Karte, die die Schalter Aktivieren und Extraction, das Zahnrad für Weitere Einstellungen und die Links Layouts, Felder, Tabellen, Validierungsregeln, Transformationsregeln, Skripte, Modell Training, E-Doc, Untertypen von Dokumenten und Logs zeigt; die übrigen Karten zeigen weniger Links."><figcaption><p>Öffnen Sie über eine Dokumenttyp-Karte die Einstellung, die Sie ändern möchten. Die Rechnung-Karte bietet die meisten Links, weil für sie Validierungs- und Transformationsregeln aktiviert sind.</p></figcaption></figure>

## Einen benutzerdefinierten Dokumenttyp erstellen

1. Scrollen Sie zu **Benutzerdefinierte Dokumenttypen** und wählen Sie **+ Neu**. Die von DocBits mitgelieferten Standardtypen können nicht gelöscht werden; legen Sie für eine neue Kategorie einen benutzerdefinierten Typ an.
2. Geben Sie unter **Erstellen** einen eindeutigen **Namen** ein. Wählen Sie **Tabelle verfügbar**, wenn dieser Dokumenttyp Positionstabellen benötigt. Wählen Sie **Automatisch** für das Modelltraining mit Beispieldokumenten oder **Regex** für die mustergestützte Erkennung. Die **Beschreibung** und die Wahl zwischen **Automatisch** und **Regex** steuern nur die Schritte des Assistenten; die Beschreibung wird nicht beim Dokumenttyp gespeichert.
3. Wählen Sie **Weiter**, um den Dokumenttyp zu erstellen und mit der Einrichtung fortzufahren. **Weiter speichert den neuen Typ an dieser Stelle**; es ist keine reine Vorschau. Vermeiden Sie einen Testnamen in einer Produktionsorganisation.
4. Für **Automatisch** laden Sie mindestens **10 Beispieldokumente** hoch, bevor Sie fortfahren. Für **Regex** legen Sie mindestens **zwei Muster** an. Diese Anforderungen stammen aus dem aktuellen Erstellungsablauf. Einzelheiten zum Training finden Sie unter [Modelltraining](model-training/README.md).
5. Legen Sie unter **Felder und Gruppen** die benötigten Gruppen (Tab **Gruppen**) und mindestens ein Feld (Tab **Felder**) an. Wenn **Tabelle verfügbar** ausgewählt wurde, fahren Sie mit dem Tabellenschritt (Tabs **Tabellen** und **Spalten**) fort und konfigurieren Sie die Tabelle. Wählen Sie **Fertigstellen**, sobald die erforderliche Einrichtung abgeschlossen ist.
6. Schalten Sie auf der Karte des neuen Typs **Aktivieren** ein. **Ein neuer Dokumenttyp ist standardmäßig inaktiv**; er verarbeitet keine Dokumente, bis Sie ihn aktivieren. Wenn Sie den Assistenten vor **Fertigstellen** verlassen, bleibt der bereits gespeicherte Typ unvollständig und inaktiv in der Liste.

### Namensregeln

* Der Name ist erforderlich und darf Buchstaben, Ziffern, Leerzeichen, Bindestriche und Unterstriche enthalten.
* DocBits wandelt Leerzeichen in Unterstriche und den Namen in Großbuchstaben um; der **Titel** bleibt so, wie Sie ihn eingegeben haben.
* Der Name muss eindeutig sein und darf keinem Standard-Dokumenttyp (zum Beispiel Auftragsbestätigung) oder einem Ihrer eigenen Typen entsprechen.
* Der Name kann nach dem Anlegen nicht geändert werden. Um einen anderen Namen zu verwenden, legen Sie einen neuen Typ an.

<figure><img src="../../../../.gitbook/assets/dbdc611-doctypes-custom-new-de.png" alt="Bereich Benutzerdefinierte Dokumenttypen mit der Schaltfläche Neu"><figcaption><p>Die Schaltfläche Neu startet den Assistenten für den benutzerdefinierten Dokumenttyp.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/doctypes-create-wizard-20261207-de.png" alt="Schritt „erstellen.“ des Assistenten Neue Dokumentart erstellen mit den Feldern Name und Beschreibung, dem Kontrollkästchen Tabelle verfügbar, den Schaltflächen Automatisch und Regex und der Schaltfläche Weiter"><figcaption><p>Wählen Sie Typ und Erkennungsmethode, bevor Sie Weiter auswählen.</p></figcaption></figure>

## Einen bestehenden Dokumenttyp bearbeiten

Suchen Sie die Karte des Typs unter **Standard-Dokumenttypen** oder **Benutzerdefinierte Dokumenttypen**. Die Steuerelemente auf jeder Karte haben unterschiedliche Aufgaben:

| Steuerelement | Funktion |
| --- | --- |
| **Aktivieren** | Schaltet die Verarbeitung dieses Dokumenttyps ein oder aus. Prüfen Sie den aktuellen Zustand, bevor Sie ihn ändern. |
| **Extraction** | Wechselt zwischen den Extraktionsmodi **Flex** und **Fix**; er aktiviert oder deaktiviert den Dokumenttyp nicht. Fahren Sie mit der Maus über den Schalter, um den aktuellen Modus zu sehen. Er kann nur bei benutzerdefinierten Dokumenttypen geändert werden; bei Standardtypen lehnt DocBits die Änderung mit einer Fehlermeldung ab. |
| **Einstellungen** (Zahnrad) | Öffnet **Weitere Einstellungen** für diesen Dokumenttyp. |
| **Layouts** | Öffnet das Validierungslayout. Siehe [Navigieren im Layout-Manager](layout-manager/navigating-the-layout-manager.md). |
| **Felder** | Öffnet die Feldkonfiguration. Siehe [Hinzufügen und Bearbeiten von Feldern](fields/adding-and-editing-fields.md). |
| **Tabellen** | Öffnet die Tabellenspalten für diesen Dokumenttyp. |
| **Validierungsregeln** | Öffnet die [benutzerdefinierten Validierungsregeln](custom-validation-rules.md) dieses Dokumenttyps. Wird angezeigt, wenn der Regelmanager verfügbar ist. |
| **Transformationsregeln** | Öffnet die [Transformationsregeln](transformation-rules/README.md) dieses Dokumenttyps. Wird angezeigt, wenn der Regelmanager verfügbar ist. |
| **Skripte** | Öffnet die Verarbeitungsskripte, wenn diese Funktion verfügbar ist. |
| **Modell Training** | Öffnet Trainingsdaten und Modelloptionen. |
| **E-Doc** | Öffnet die E-Dokument-Einstellungen, sofern verfügbar. Siehe [E-Doc-Einstellungen](edi/README.md). |
| **Untertypen von Dokumenten** | Öffnet die Untertyp-Einstellungen; siehe [Dokumentuntertypen](document-sub-types.md). |
| **Logs** | Öffnet die [Regelausführungsprotokolle](rule-execution-logs.md) dieses Dokumenttyps, eine Zeile pro ausgewerteter Regel. Wird angezeigt, wenn Layouts verwalten, Benutzerdefinierte Validierungsregeln oder Transformationsregeln eingeschaltet ist. |

**Layouts**, **Felder**, **Tabellen**, **Modell Training** und **Untertypen von Dokumenten** werden immer angezeigt; die übrigen Links hängen von den aktivierten Funktionen der Organisation ab. Öffnen Sie den betreffenden Bereich, nehmen Sie dort die gewünschte Änderung vor und prüfen Sie ein Beispieldokument in der Validierungsansicht, bevor Sie den aktualisierten Typ im regulären Betrieb verwenden.

## Einen benutzerdefinierten Dokumenttyp löschen

Benutzerdefinierte Typen zeigen auf ihrer Karte ein Papierkorb-Symbol; Standardtypen nicht. Nachdem Sie **Sind Sie sicher?** mit **Löschen** bestätigt haben, wird der Typ zusammen mit seinen Feldgruppen, Feldern, Feldvalidierungsregeln, Tabellen und Tabellenspalten entfernt. Vorhandene Dokumente werden nicht geändert, und in der Oberfläche gibt es kein Rückgängigmachen. Siehe [Dokumenttypen](README.md#benutzerdefinierten-dokumenttyp-löschen).
