# Dokument-Untertypen

Dokument-Untertypen sind spezialisierte Versionen eines Dokumenttyps. Unter dem Hauptdokumenttyp **Rechnung** könnte es zum Beispiel Untertypen wie *Standardrechnung*, *Pro-forma-Rechnung* und *Gutschriftsrechnung* geben, die jeweils leicht unterschiedliche Datenanforderungen oder Verarbeitungsregeln haben.

## Warum Untertypen nützlich sind

* **Spezifische Verarbeitungsanforderungen** — verschiedene Varianten desselben Dokumenttyps benötigen oft unterschiedliche Felder, Genehmigungsworkflows oder Validierungsregeln.
* **Organisatorische Anpassung** — mit Untertypen können Sie die Dokumentenverarbeitung auf Ihre eigenen Prozesse zuschneiden, statt sich auf eine generische Einrichtung zu verlassen.
* **Klare Strukturierung** — Benutzer können zwischen den Varianten eines Dokumenttyps wechseln und sehen nur die Informationen, die zu der Variante gehören, an der sie gerade arbeiten.
* **Konsistenz und Genauigkeit** — standardisierte Untertypen erfassen für jedes Dokument dieser Variante dieselben Informationen in derselben Struktur.
* **Effiziente Verarbeitung** — vorgefertigte Vorlagen und Workflows für einen Untertyp verringern manuellen Aufwand und Fehler.

## Die Untertypen eines Dokumenttyps öffnen

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Wählen Sie auf der Karte des Dokumenttyps **Untertypen von Dokumenten**.

<figure><img src="../../../../.gitbook/assets/document-types-overview-20261104-de.png" alt="Die Seite Dokumenttypen mit der Rechnung-Karte und ihrer Aktionszeile mit Layouts, Felder, Tabellen, Validierungsregeln, Transformationsregeln, Skripte, Modell Training, E-Doc, Untertypen von Dokumenten und Logs"><figcaption>Untertypen von Dokumenten ist eine der Aktionen auf jeder Dokumenttyp-Karte.</figcaption></figure>

Die Seite listet die Untertypen dieses Dokumenttyps mit ihrem **Namen** und den jeweils verfügbaren **Aktionen** auf.

<figure><img src="../../../../.gitbook/assets/s150-docbits_document_sub_types_list-de.png" alt="Seite Untertypen von Dokumenten mit der Schaltfläche Neu und den Spalten Name und Aktionen"><figcaption>Die Untertypen des ausgewählten Dokumenttyps; ein Dokumenttyp ohne Untertypen zeigt eine leere Liste.</figcaption></figure>

## Aktionen für einen Untertyp

Jede Zeile bietet die folgenden Aktionen:

* **Felder** — legen Sie fest, welche Datenfelder zum Untertyp gehören und wie sie verwaltet werden.
* **Layout Builder** — öffnen Sie das Layout dieses Untertyps und ändern Sie, wie die Felder angeordnet sind.
* **Skripte** — fügen Sie die Skripte hinzu oder bearbeiten Sie sie, die bei der Verarbeitung eines Dokuments dieses Untertyps laufen.
* **Kopieren** — duplizieren Sie den Untertyp als Ausgangspunkt für einen neuen.
* **Bearbeiten** — ändern Sie den **Titel** des Untertyps. Der **Name** wird angezeigt, kann aber nicht geändert werden.
* **Löschen** — entfernen Sie den Untertyp, wenn er nicht mehr benötigt wird.

## Untertyp hinzufügen

Legen Sie einen Untertyp nur an, wenn die Variante eigene Felder, ein eigenes Layout oder eigene Skripte braucht. Sind die Unterschiede gering, ist ein einzelner Dokumenttyp einfacher zu pflegen. Verwenden Sie klare, einheitliche Namen, damit andere Administratoren die Untertypen unterscheiden können.

1. Wählen Sie **Neu** über der Tabelle.
2. Geben Sie einen **Namen** ein. Er darf Buchstaben, Ziffern, Bindestriche und Unterstriche enthalten, und DocBits speichert ihn in Großbuchstaben. Er muss innerhalb des Dokumenttyps eindeutig sein und kann später nicht geändert werden.
3. Geben Sie einen **Titel** für den Untertyp ein. Beide Felder sind Pflichtfelder.
4. Wählen Sie **Speichern**, um den Untertyp anzulegen, oder **Abbrechen**, um ohne Anlegen zu verlassen.

<figure><img src="../../../../.gitbook/assets/document-sub-types-create-dialog-en.png" alt="Dialog Neuen Dokument-Untertyp erstellen mit den Feldern Name und Titel sowie den Schaltflächen Abbrechen und Speichern (englische Oberfläche)"><figcaption>Ein neuer Untertyp wird im Dialog „Neuen Dokument-Untertyp erstellen“ angelegt.</figcaption></figure>

Nach dem Speichern erscheint der neue Untertyp in der Liste. Felder, Layout und Skripte werden nicht im Dialog **Neu** festgelegt; öffnen Sie das Menü **Aktionen** der Zeile und folgen Sie [Untertypen konfigurieren](configure-subtypes.md). Zum Kopieren oder Löschen eines Untertyps siehe [Aktionen verwenden](using-actions.md).
