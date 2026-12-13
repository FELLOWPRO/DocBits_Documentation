# IDM ACL Updater

## Überblick

Eine ACL (Access Control List, Zugriffssteuerungsliste) in Infor IDM legt fest, wer ein Dokument sehen oder bearbeiten darf. Das Modul IDM ACL Updater verwaltet die ACLs von Dokumenten, die DocBits nach Infor IDM exportiert. Es führt eine Zuordnung von einem Infor-Dokumenttyp und seinem bisherigen ACL-Status zum neuen ACL-Status, damit das exportierte Dokument die richtigen Zugriffsrechte erhält.

Eine Zuordnung kann zum Beispiel festlegen, dass Dokumente eines IDM-Dokumenttyps mit dem ACL-Status „A“ nach dem Export den Status „B“ erhalten (die Werte sind beispielhaft; verwenden Sie die in Ihrem IDM definierten ACL-Namen).

## Aktivierung

So aktivieren Sie das Modul IDM ACL Updater:

1. Öffnen Sie **Settings → Document Processing → Module → Document Integration** (Seitenleistengruppe **Dokumentenverarbeitung**).
2. Schalten Sie im Abschnitt **Document Type** den Schalter **IDM ACL Updater** ein.
3. Wählen Sie die zu verwendende **ION-Mapping-Datei**.

Die Einstellungssuche findet den Eintrag schnell: Geben Sie `IDM ACL` ein.

<figure><img src="../../../../.gitbook/assets/idm-acl-updater-module-20261207-de.png" alt="Der Bereich IDM ACL Updater mit Schalter, ION-Mapping-Datei und Tabelle der ACL-Zuordnungen"><figcaption><p>Das Modul steht im Abschnitt Document Type der Dokumentintegration. Sobald es eingeschaltet ist, erscheinen das Feld ION-Mapping-Datei und die Tabelle der Zuordnungen.</p></figcaption></figure>

### ACL-Informationen hinzufügen

Unter dem Schalter listet die Tabelle die Zuordnungen der Organisation auf. Sie hat die Spalten **Infor-Doctype**, **Old-ACL** und **New-ACL** sowie eine Löschaktion in jeder Zeile.

Um eine Zuordnung hinzuzufügen, wählen Sie **Hinzufügen** und füllen Sie den Dialog aus:

* **IDM-Dokumenttyp**: der Dokumenttyp in IDM.
* **Aktueller IDM-ACL-Status**: der bisherige ACL-Status in IDM.
* **Neuer IDM-ACL-Status**: der neue ACL-Status in IDM.

Wählen Sie **Speichern**, um die Zuordnung zu speichern, oder **Abbrechen**, um den Dialog ohne Speichern zu schließen.

{% hint style="warning" %}
Eine falsche Zuordnung gibt exportierten Dokumenten in Infor IDM falsche Zugriffsrechte. Testen Sie eine Zuordnung zuerst mit einem unkritischen Dokumenttyp.
{% endhint %}

<figure><img src="../../../../.gitbook/assets/idm-acl-mapping-dialog-20261207-de.png" alt="Der Dialog IDM ACL-Zuordnung hinzufügen mit den drei Feldern und den Schaltflächen Abbrechen und Speichern" width="563"><figcaption></figcaption></figure>

**Passende Anleitungen** · [Modul](README.md)
