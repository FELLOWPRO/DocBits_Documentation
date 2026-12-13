# Fehlerbehebung bei Zugriffskontrolle und Berechtigungen

Verwenden Sie diese Seite, wenn Benutzer unerwartete Einschränkungen melden, etwa fehlende Dokumente, nicht bearbeitbare Felder oder verweigerte Aktionen. Gehen Sie zuerst die Kurztabelle durch, dann die Checkliste.

## Kurztabelle

| Was der Benutzer meldet | Zuerst prüfen |
|---|---|
| „Ich sehe keine Dokumente eines Typs“ | Der Dokumenttyp ist für eine der Gruppen des Benutzers **Enabled**, und **Liste** und **View** stehen nicht auf **No Access** (Schritt 3) |
| „Ich sehe einige Dokumente, andere nicht“ | Der Bereich **Owner** oder **Assignee** bei **Liste**/**View** und ob das Dokument dem Benutzer zugewiesen ist (Schritt 5) |
| „Ich kann ein Feld nicht bearbeiten“ | Die Feldstufe ist **Read Only** oder **Kein Zugriff** (Schritt 4) |
| „Ich kann nicht genehmigen“ | **First/Second Approval** ist gesetzt, und **Edit** und **View** sind ebenfalls vergeben ([Zugriffskontrolle](access-control.md#genehmigung-erfordert-auch-bearbeiten)) |
| „Bei niemandem ist etwas eingeschränkt“ | Der Schalter Gruppen & Berechtigungen ist ausgeschaltet, oder der Benutzer ist Administrator (Schritt 1) |

## 1. Prüfen, ob Gruppen & Berechtigungen eingeschaltet ist

Die Zugriffskontrolle wird nur angewendet, solange das Gruppensystem eingeschaltet ist.

* Öffnen Sie **Einstellungen → Organisation & Zugriff → Gruppen und Berechtigungen**.
* Stellen Sie sicher, dass der Schalter **Aktivieren/Deaktivieren von Gruppen und Berechtigungen** oben eingeschaltet ist.
* Ist er ausgeschaltet, werden Gruppenberechtigungen nicht angewendet. Denken Sie außerdem daran, dass **Organisationsadministratoren die Zugriffskontrolle immer umgehen**; testen Sie daher mit einem Benutzer ohne Administratorrechte.

## 2. Gruppenzuordnungen prüfen

* Wählen Sie unter **Einstellungen → Organisation & Zugriff → Gruppen und Berechtigungen** die Gruppe im Navigator aus.
* Bestätigen Sie, dass der Benutzer Mitglied der erwarteten Gruppe ist.
* Ein Benutzer, der keiner Gruppe angehört, ist auf die von ihm hochgeladenen oder ihm zugewiesenen Dokumente beschränkt. Gehört der Benutzer mehreren Gruppen an, gilt je Aktion die höchste Berechtigung.

## 3. Zugriffsberechtigungen der Gruppe prüfen

Der Zugriff wird je Dokumenttyp und je Aktion gewährt.

* Öffnen Sie das Menü **⋮** der Gruppe und wählen Sie **Zugriffskontrolle verwalten**.
* Prüfen Sie den Dokumenttyp (zum Beispiel Invoice oder Purchase Order): Steht sein Kennzeichen in der Spalte **Zugriff** auf **ENABLED**? Neue Dokumenttypen starten als **Disabled** mit **No Access**.
* Prüfen Sie die Aktionen **Liste**, **View**, **Edit**, **Delete**, **Mass Update**, **First Approval** und **Second Approval**.
* Prüfen Sie den Bereich jeder Aktion: **No Access**, **Everyone**, **Owner**, **Assignee** oder **Owner & Assignee**. Ein Bereich **Owner** oder **Assignee** wirkt nur bei Dokumenten, die der Benutzer hochgeladen hat oder die ihm zugewiesen sind.

## 4. Feldberechtigungen bestätigen

* Klicken Sie in der Zugriffskontrolle der Gruppe auf die Zeile des Dokumenttyps und öffnen Sie das Panel **Feldberechtigungen**.
* Prüfen Sie, ob das Feld auf **Lesen/Schreiben**, **Read Only**, **Genehmigung** oder **Kein Zugriff** steht. Passen Sie es an die Rolle des Benutzers an.

## 5. Dokumentzuweisungen prüfen

Ist eine Aktion auf **Owner**, **Assignee** oder **Owner & Assignee** gesetzt, sehen oder bearbeiten Benutzer nur Dokumente, die sie hochgeladen haben oder die ihnen oder einer ihrer Gruppen zugewiesen sind. Öffnen Sie das Dokument als Administrator und prüfen oder ändern Sie die Zuweisung in der Dokumentdetailansicht. Siehe [Berechtigungen aktivieren](activating-permissions.md).

## 6. Mit einem bekannten funktionierenden Benutzer vergleichen

Melden Sie sich als Benutzer einer Gruppe mit bestätigtem Zugriff an und vergleichen Sie, welche Dokumente und Aktionen verfügbar sind. So sehen Sie, ob das Problem an einem Benutzer, einer Gruppe oder der ganzen Organisation liegt.

## 7. Berechtigungen vorsichtig ändern

Wurden Berechtigungen kürzlich geändert oder Benutzer zwischen Gruppen verschoben, prüfen Sie, ob die Einstellungen der Zugriffskontrolle noch zur neuen Gruppenstruktur passen.

{% hint style="warning" %}
Experimentieren Sie nicht mit weitreichenden Berechtigungen an einer produktiven Gruppe. Legen Sie eine Testgruppe und einen Testbenutzer an, um Änderungen auszuprobieren, oder verwenden Sie eine Testorganisation, denn eine Gruppe mit weitreichenden Berechtigungen gibt ihren Mitgliedern Zugriff auf echte Dokumente.
{% endhint %}

**Warum darf ich lesen, aber nicht freigeben?** · [Verbindungen und Rechte](../../../../../practice/50-cases.md#set-4)
