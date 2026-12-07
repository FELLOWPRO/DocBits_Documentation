---
hidden: true
---

# Fehlerbehebung

DocBits empfängt und liest EDI-Nachrichten; es versendet sie nicht. Probleme stammen daher aus einer der vier Konfigurationsdateien der [EDI-Einstellungen](README.md) oder aus der Nachricht selbst. Testen Sie mit **Beispieldokument** und **Alle Schritte ausführen** anhand des betroffenen Dokuments.

| Symptom | Wahrscheinliche Ursache | Was zu prüfen ist |
| :--- | :--- | :--- |
| Zusammengehörige Segmente (zum Beispiel Namens- und Adresszeilen) werden nicht gruppiert | Der [Structure Descriptor](edi-structure-descriptor-file-guide/README.md) führt das Segment oder die Schleife nicht auf | Öffnen Sie den Structure Descriptor, wählen Sie das betroffene Dokument als **Beispieldokument** und klicken Sie auf **Alle Schritte ausführen**. |
| Das transformierte XML ist leer oder es fehlt ein Wert | Die [Transformation](edi-transformation-file-guide.md) wählt das Segment, das den Wert enthält, nicht aus | Vergleichen Sie die XSLT-`select`-Ausdrücke mit den Segmenten Ihrer Nachricht. |
| Ein DocBits-Feld oder eine Tabelle ist leer, obwohl das XML den Wert enthält | Der XPath in den [Extraction Paths](edi-extraction-paths-file-guide.md) passt nicht zur XML-Struktur | Kopieren Sie den Pfad aus dem transformierten XML Ihres eigenen Dokuments. |
| Die lesbare Ansicht sieht falsch aus, aber die Feldwerte stimmen | Das [Preview](edi-preview-file-guide.md)-Stylesheet | Korrigieren Sie die Datei PREVIEW. Eine korrekte Vorschau belegt nicht den gespeicherten Dokumenttyp. |
| Eine Änderung hat keine Wirkung | Die Änderung ist noch ein Entwurf, oder eine benutzerdefinierte Version hat Vorrang vor dem Standard | Prüfen Sie, welche Version als **Aktiv** gekennzeichnet ist, und ihren Status (Standard oder Benutzerdefiniert). |
| Eine Gutschrift wird als Rechnung angezeigt | Der Typcode ist dem Gutschriftstyp nicht zugeordnet | Siehe [Elektronische Gutschrift wird als Rechnung erkannt](../credit-note-recognized-as-invoice.md). |

Wenn ein Feld in den [EDI-Zuordnungen](edi-mappings/README.md) als „noch nicht zugeordnet“ aufgeführt ist, hat die Referenz dafür kein Quellelement; ergänzen Sie eines in der Transformation und in den Extraction Paths, wenn Ihr Partner es sendet.
