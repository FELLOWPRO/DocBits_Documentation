# Genehmigung & Ablehnung

Verwenden Sie die Genehmigung, wenn ein Dokument vor dem Export von einer verantwortlichen Person geprüft und freigegeben werden muss, zum Beispiel eine Rechnung, die vom Budgetverantwortlichen abgezeichnet werden muss. Ist die Genehmigung eingeschaltet, wartet ein validiertes Dokument auf eine Genehmigungsentscheidung, statt direkt in den Export zu gehen. Ein Prüfer kann es genehmigen, mit einer Begründung ablehnen oder, mit einer zweiten Genehmigungsstufe, an einen zweiten unabhängigen Prüfer weitergeben.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/de.mp4" %}
Rechnungsgenehmigungen konfigurieren und testen
{% endembed %}

[Mit Untertiteln ansehen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/de.html)

## Bevor Sie beginnen

* Legen Sie fest, welcher Dokumenttyp eine Genehmigung braucht. Alle Genehmigungseinstellungen gelten für jeweils einen Dokumenttyp.
* Legen Sie fest, wer genehmigt. Ein Schalter allein weist keine Person zu: Prüfer müssen in einer Gruppe mit der Genehmigungsberechtigung für die Stufe sein, an der sie arbeiten, und das Dokument muss ihnen zugewiesen sein. Siehe [Gruppen, Benutzer und Berechtigungen](../../../groups-users-and-permissions/README.md).
* Legen Sie fest, ob Sie eine zweite, unabhängige Prüfung brauchen.

## Die Genehmigung einschalten

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie auf der Karte des Dokumenttyps das Zahnrad-Symbol, um **Weitere Einstellungen** zu öffnen, und klappen Sie **Genehmigung & Ablehnung** auf. Änderungen werden gespeichert, sobald Sie einen Schalter umlegen; laden Sie die Seite neu, um zu prüfen, was gespeichert wurde.

<figure><img src="../../../../../../.gitbook/assets/dbdc560-567-approval-panel-native-de-20261103.png" alt="Gespeicherte Genehmigungseinstellungen in der Karte Genehmigung &#x26; Ablehnung eines Dokumenttyps"><figcaption><p>Genehmigungseinstellungen eines Dokumenttyps.</p></figcaption></figure>

| Einstellung | Was sie bewirkt |
| --- | --- |
| Erste Genehmigung | Verlangt eine Genehmigungsentscheidung, bevor das Dokument in den Export geht. |
| Vor dem Export genehmigen V2 | Verwendet den neueren Genehmigungsbildschirm. Bei eingeschaltetem V2 zeigt der Bildschirm **Ready for approval** ein neu aufgebautes Genehmigungsformular, das Felder für den Genehmiger einschränken kann. Lassen Sie V2 ausgeschaltet, um den bisherigen Genehmigungsbildschirm beizubehalten. Wo ein Dokument auf die Genehmigung wartet, steht unter [Dokumentstatus](../../../../../../end-user-and-partner-section/end-user-section/dashboard/document-status.md). |
| Zweite Genehmigung | Fügt dem konfigurierten Prozess eine zweite Genehmigungsstufe hinzu. |
| [Genehmigungsverlauf](approval-history.md) | Zeigt im Genehmigungsbildschirm und in der Feldvalidierung, wer das Dokument wann und mit welcher Notiz genehmigt oder abgelehnt hat. |
| [Genehmigungsstempel](approval-stamp.md) | Setzt bei der Genehmigung einen Stempel mit dem Namen des Genehmigers und dem Datum auf das Dokument. |

Die Formulare, die Prüfer sehen, werden in derselben Karte gestaltet; siehe unten [Die Genehmigungsformulare gestalten](#die-genehmigungsformulare-gestalten).

{% hint style="warning" %}
Das Einschalten der Genehmigung ändert den Weg jedes neuen Dokuments dieses Typs. Dokumente warten auf eine Entscheidung, bis ein berechtigter Prüfer handelt; bestätigen Sie daher zuerst Prüfer und Berechtigungen. Der Genehmigungsverlauf allein beweist nicht, dass ein Dokument das ERP erreicht hat.
{% endhint %}

## Den Prozess mit Testdokumenten prüfen

Lassen Sie vor dem Einsatz bei echten Dokumenten ein Testdokument durch jede Stufe laufen:

1. Geben Sie dem ersten und dem zweiten Prüfer getrennte Gruppen mit der Berechtigung für ihre Stufe und weisen Sie ihnen das Dokument zu.
2. Prüfen Sie das Dokument als erster Prüfer, fügen Sie eine Notiz hinzu und genehmigen Sie. Das Dokument sollte weiter auf die zweite Genehmigung warten, und dieses Konto darf die zweite Stufe nicht ausführen können.
3. Weisen Sie das wartende Dokument dem zweiten Prüfer zu, prüfen Sie es und genehmigen Sie mit einer eigenen Notiz.
4. Öffnen Sie den Genehmigungsverlauf und prüfen Sie beide Prüfer, Zeiten und Notizen.
5. Lehnen Sie ein separates Testdokument mit einer Begründung ab und prüfen Sie diese Entscheidung nach dem Neuladen. Erste Genehmigung, ausstehende zweite Genehmigung und Ablehnung sind unterschiedliche Ergebnisse, und die Rechnungswerte müssen nach jeder Entscheidung unverändert bleiben.

## Die Genehmigungsformulare gestalten

Jeder Genehmigungsschritt zeigt dem Prüfer ein eigenes Formular. Gestalten Sie das Formular, bevor Sie den Schritt einschalten, damit der Prüfer die richtigen Felder in der richtigen Reihenfolge sieht.

Bei eingeschalteter **Ersten Genehmigung** zeigt das Panel neben jedem Genehmigungsschritt einen Link. Wählen Sie den Link, um den Formular-Builder für dieses Formular zu öffnen:

| Link im Panel | Neben | Formular, das der Prüfer sieht |
| --- | --- | --- |
| **Design-Genehmigungsformular** | **Erste Genehmigung** | Das Standard-Genehmigungsformular für ein Dokument, das auf Genehmigung wartet. |
| **Design-Genehmigungsformular V2** | **Vor dem Export genehmigen V2** | Das Genehmigungsformular für den neueren Genehmigungsbildschirm. |
| **Design-Formular für die zweite Genehmigung** | **Zweite Genehmigung** | Das Formular für den zweiten Genehmigungsschritt. |
| **Entwerfen des Überprüfungsformulars** | eigene Zeile, angezeigt, solange **Erste Genehmigung** eingeschaltet ist | Das Formular, das ein Prüfer beim Prüfen eines Dokuments in Prüfung verwendet. |
| **Entwerfen Sie das Ablehnungsformular** | eigene Zeile | Das Formular, mit dem ein Prüfer ein Dokument ablehnt, damit er eine Begründung festhalten kann. |

Ein Link erscheint nur, wenn der passende Schritt eingeschaltet ist. Die Zeile für das Überprüfungsformular wird angezeigt, solange **Erste Genehmigung** eingeschaltet ist; die Zeile für das Ablehnungsformular steht immer im Panel zur Verfügung.

Ein Klick auf einen Link öffnet den **Formular-Builder** für dieses Formular. Es ist derselbe Builder, der für Dokumentlayouts verwendet wird: Die obere Leiste beginnt mit der Auswahl der Sprach-Origin (hier **DEFAULT**), gefolgt von einem farbigen Badge, das das bearbeitete Formular nennt – **Approval**, **Review** oder **Reject**. Das linke Panel hat drei Tabs:

- **Settings** (Zahnrad-Symbol) – steuert das Verhalten des Formulars: **Show Tab Index** und **Auto generate tab index** für die Tab-Reihenfolge, **Disable Extraction** und den **Validation time spent counter**.
- **Elements** – klappen Sie **GROUPS**, **FIELDS** und **FORM ELEMENTS** auf und ziehen Sie, was Sie brauchen, auf die Arbeitsfläche. **Fields** enthält die Dokumentfelder; **Form Elements** enthält die Steuerelemente, die Sie auf dem Formular platzieren, etwa **Text**, **Label**, **Check Box**, **Horizontal Separator**, **Notes** und **Button**, sowie die Genehmiger-Steuerelemente **Document Approver** und **Second Approver**.
- **Properties** – wählen Sie etwas auf der Arbeitsfläche aus, um Bezeichnung, Größe, Farbe und weitere Einstellungen zu ändern.

Die obere Leiste bietet außerdem **Use default template**, um Ihre Änderungen zu verwerfen, **Edit JSON**, um die Formulardefinition direkt zu bearbeiten, und **Save**. Das Speichern legt das Formular nur für diesen Schritt und Dokumenttyp ab, sodass Genehmigungsformular, Überprüfungsformular und Ablehnungsformular getrennt bleiben und keines davon das Dokumentlayout ändert.

Einen Rundgang durch die Panels bietet [Im Layout Builder navigieren](../../layout-manager/navigating-the-layout-manager.md), und was das Speichern bewirkt, steht unter [Änderungen speichern und anwenden](../../layout-manager/save-and-apply-changes.md).

## Verwandte Seiten

- [Gruppen, Benutzer und Berechtigungen](../../../groups-users-and-permissions/README.md)
- [Genehmigungsverlauf](approval-history.md)
- [Genehmigungsstempel](approval-stamp.md)

**Wer muss als Zweiter freigeben?** · [Freigabe und Workflow](../../../../../../practice/50-cases.md#set-5)
