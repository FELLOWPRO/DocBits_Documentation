<!--
ENTWURF CORE-7942. Text zuerst; die Screenshots sind Platzhalter (Dateien unter .gitbook/assets/approval-delegation/ durch echte Aufnahmen aus dem Local-Browserlauf ersetzen).
Abschnitte mit DRAFT-UNVERIFIED beschreiben geplantes Verhalten, das im Code oder in der Oberfläche noch nicht bestätigt ist. Vor der Veröffentlichung in T15 prüfen und diesen Block löschen.
-->

# Vertretung im Genehmigungsworkflow

Mit der Vertretung entscheidet eine andere Person Ihre Genehmigungen, solange Sie abwesend sind. Sie legen die Person und die Tage fest. DocBits prüft, ob die Person tatsächlich entscheiden darf, und hält fest, wer für wen entschieden hat.

| Wenn Sie ... | Sie können ... | Weiter zu |
| --- | --- | --- |
| Mitarbeiter sind und Dokumente genehmigen | Ihre eigene Vertretung planen | [Eigene Vertretung planen](approval-delegation.md#eigene-vertretung-planen) |
| Teamleitung sind | Lücken im Team erkennen und kurzfristig eine Vertretung einsetzen | [Ein Teammitglied vertreten lassen](approval-delegation.md#ein-teammitglied-vertreten-lassen) |
| Administrator sind | Die Funktion einschalten und festlegen, wer welches Team leitet | [Vertretung für Ihre Organisation einrichten](approval-delegation.md#vertretung-fuer-ihre-organisation-einrichten) |
| Vertretung sind | Genehmigungen für die vertretene Person entscheiden | [Für andere genehmigen](approval-delegation.md#fuer-andere-genehmigen) |

## Was eine Vertretung darf

* Die Vertretung entscheidet **genau das, was Sie selbst entscheiden dürften**, nicht mehr. Dürfen Sie ein Dokument nicht genehmigen, darf es Ihre Vertretung auch nicht.
* Die Vertretung braucht **die eigene Genehmigungsberechtigung** für dieselbe Genehmigungsstufe (erste oder zweite Genehmigung) des Dokumenttyps.
* Vertreten werden Genehmigungen, die **Ihnen persönlich zugewiesen** sind. Eine Genehmigung, die einer Gruppe zugewiesen ist, wird nie übertragen; die Mitglieder der Gruppe entscheiden sie weiterhin.
* Eine Vertretung gilt nur für die Tage, die Sie wählen. Nach dem letzten Tag endet sie von selbst.
* An einem Tag kann Sie nur eine Vertretung abdecken. Eine zweite Vertretung für dieselben Tage wird abgelehnt.
* Niemand kann eine Vertretung weitergeben. Ist Ihre Vertretung selbst abwesend oder vertreten, erreicht die Vertretung keine dritte Person.
* **Vier-Augen-Regel:** Wer in einer Genehmigungsrunde bereits eine Stufe entschieden hat, kann in derselben Runde keine weitere Stufe entscheiden. Eine Vertretung, die für Sie entschieden hat, kann in derselben Runde nicht zusätzlich eine zweite Stufe desselben Dokuments direkt entscheiden.
* Sie können Ihre eigenen Genehmigungen auch bei aktiver Vertretung selbst entscheiden. Es wird nichts umgehängt; die Dokumente bleiben Ihnen zugewiesen.

{% hint style="info" %}
Die Vertretung ändert weder, wem die Dokumente zugewiesen sind, noch die Genehmigungsstufen Ihrer Dokumenttypen. Sie erlaubt der Vertretung nur, an den gewählten Tagen in Ihrem Namen zu entscheiden.
{% endhint %}

## Eigene Vertretung planen

Die Funktion **Vertretung** muss für Ihre Organisation eingeschaltet sein (siehe [Vertretung für Ihre Organisation einrichten](approval-delegation.md#vertretung-fuer-ihre-organisation-einrichten)). Sehen Sie **Meine Vertretung** nicht im Menü, fragen Sie Ihren Administrator.

1. Öffnen Sie das Benutzermenü und wählen Sie **Meine Vertretung**. Alternativ nutzen Sie die Schaltfläche für die Vertretung im Dashboard-Kopf.

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-menu-entry-de.png" alt="Benutzermenü mit dem Eintrag Meine Vertretung und der Schaltfläche im Dashboard-Kopf"><figcaption><p>Meine Vertretung im Benutzermenü.</p></figcaption></figure>

2. Die Seite **Vertretungen** öffnet sich auf dem Tab **Meine Vertretung**. Sie zeigt einen Kalender mit den Personen, die Sie vertreten, und den Personen, die Sie vertreten. Wählen Sie **Vertretung einrichten**.

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-page-calendar-de.png" alt="Seite Vertretungen mit dem Tab Meine Vertretung und einem Kalender mit einer geplanten Vertretung"><figcaption><p>Der Kalender Ihrer Vertretungen.</p></figcaption></figure>

3. Wählen Sie im Dialog **Vertretung einrichten** die Tage. Nutzen Sie eine **Schnellwahl** (**Heute**, **Ab sofort · 3 Tage**, **Nächste Woche**) oder tragen Sie **Erster Tag** und **Letzter Tag** ein.

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-dialog-quick-de.png" alt="Dialog Vertretung einrichten mit Schnellwahl, erstem Tag, letztem Tag und Hinweis zur Zeitzone"><figcaption><p>Die Tage wählen.</p></figcaption></figure>

4. Wählen Sie die **Vertretung**. Suchen Sie eine Person über den Namen. DocBits schlägt die zuletzt genutzte Person vor (**Zuletzt genutzt**) und markiert eine empfohlene Person. Personen, die Sie nicht vertreten können, sind nicht wählbar und zeigen den Grund, zum Beispiel dass sie selbst vertreten werden.

5. Prüfen Sie die Vorschau unter der Liste. Sie zeigt, wie viele Ihrer Tage die Person abdeckt, wie viele Genehmigungen aktuell für Sie offen sind und den Grund für jeden Tag, der nicht abgedeckt ist.

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-dialog-preview-de.png" alt="Dialog mit gewählter Vertretung und Vorschau der abgedeckten Tage und offenen Genehmigungen"><figcaption><p>Die Vorschau zeigt vor dem Speichern, was die Vertretung abdeckt.</p></figcaption></figure>

6. Wählen Sie **Vertretung speichern**. Liegt der erste Tag heute oder früher, heißt die Schaltfläche **Jetzt aktivieren**; bei einem späteren ersten Tag heißt sie **Für** und das Datum **einplanen**.

Sie können eine Vertretung speichern, die nur einen Teil Ihrer Tage abdeckt. Eine Vertretung, die keinen Tag abdeckt, oder eine, die sich mit einer anderen Vertretung von Ihnen überschneidet, können Sie nicht speichern.

### Zeitzone und letzter Tag

* Eine Vertretung gilt immer für **ganze Tage**. Der letzte Tag ist eingeschlossen.
* Sie beginnt am Anfang des ersten Tags und endet am Anfang des Tags nach dem letzten Tag, in der Zeitzone, die im Dialog steht (**Zeitzone: ...**).
* Wechsel zwischen Sommer- und Winterzeit verschieben Ihre Tage nicht.

### Wenn eine Person nicht wählbar ist

Der Dialog nennt den Grund. Die häufigsten:

| Meldung | Was zu tun ist |
| --- | --- |
| Diese Person ist in diesem Zeitraum selbst vertreten. | Die Person hat in diesen Tagen eine eigene Vertretung. Wählen Sie jemand anderen oder andere Tage. |
| Dieses Konto ist nicht aktiv. | Die Person ist in Ihrer Organisation nicht mehr aktiv. |
| Diese Person hat für diese Freigabestufe keine Berechtigung. | Der Person fehlt die Genehmigungsberechtigung. Fragen Sie Ihren Administrator. |
| Für diesen Zeitraum gibt es bereits eine Vertretung. | Ändern oder heben Sie die bestehende Vertretung zuerst auf. |
| Diese Person darf nicht vertreten, weil sie denselben Schritt genehmigt (Vier-Augen-Regel). | Wählen Sie eine Person, die nicht denselben Schritt genehmigt. |

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-dialog-unavailable-de.png" alt="Liste der Vertretungen mit einer als nicht verfügbar markierten Person und dem Grund"><figcaption><p>Eine Person, die Sie nicht vertreten kann, zeigt den Grund.</p></figcaption></figure>

### Vertretung ändern, verlängern oder beenden

Die Liste **Meine Vertretungen** zeigt jede Vertretung als **Aktiv**, **Geplant** oder **Beendet**.

* **Verlängern** ändert nur den letzten Tag.
* **Ändern** ändert die Tage oder den Umfang. Die Vertretung selbst lässt sich nicht ändern: Für eine andere Person heben Sie die Vertretung auf und richten eine neue ein. Jede Änderung wird im Verlauf festgehalten.
* **Ich bin zurück** beendet eine aktive Vertretung sofort. Ab dann kann Ihre Vertretung nicht mehr für Sie entscheiden.
* **Aufheben** entfernt eine geplante Vertretung.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-my-list-de.png" alt="Liste Meine Vertretungen mit den Aktionen Verlängern, Ändern und Ich bin zurück"><figcaption><p>Eine Vertretung verlängern, ändern oder beenden.</p></figcaption></figure>

Hat inzwischen jemand anderes dieselbe Vertretung geändert, lehnt DocBits Ihre Änderung ab und bittet Sie, die Liste neu zu laden.

## Ein Teammitglied vertreten lassen

Eine **Teamleitung** ist eine Person, der ein Administrator eine Gruppe oder einzelne Mitglieder zugeordnet hat. Eine Teamleitung kann für diese Mitglieder Vertretungen anlegen und ändern. Administratoren können das für alle.

<!-- DRAFT-UNVERIFIED: Der Tab "Mein Team" existiert in der Oberfläche derzeit nur als Platzhalter mit Beispieldaten (nur für Administratoren). Der folgende Text beschreibt die geplante Live-Ansicht. Das Backend (GET /approval-delegations/team) liefert je Mitglied die abgedeckten und nicht abgedeckten Tage sowie die Vertretungen, nie Belegdaten. -->

1. Öffnen Sie **Vertretungen** und wählen Sie den Tab **Mein Team**. Jedes Mitglied hat eine Zeile mit seinen Vertretungen. Tage ohne Vertretung sind als Lücke markiert und werden gezählt (**Heute ungedeckt**).

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-team-calendar-de.png" alt="Tab Mein Team mit einer Zeile je Mitglied und einer markierten Lücke"><figcaption><p>Mein Team zeigt, wer vertreten wird und wo eine Lücke ist.</p></figcaption></figure>

2. Mit der Suche sowie den Filtern für Gruppe und Status (**Vertretung aktiv**, **Ungedeckt**) finden Sie die Personen, die Sie brauchen.

### Ein Teammitglied ist krank: Lücke schließen

1. Wählen Sie in der Zeile der Person bei der Lücke **+ Vertretung**.
2. Wählen Sie im Dialog **Vertretung für** die Person die Tage und eine Vertretung. DocBits wendet dieselben Prüfungen an wie bei einer selbst geplanten Vertretung.
3. Wählen Sie **Jetzt aktivieren**. Die Vertretung ist sofort aktiv.

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-team-activate-de.png" alt="Dialog Vertretung für ein Teammitglied mit der Schaltfläche Jetzt aktivieren"><figcaption><p>Für ein Teammitglied eine Vertretung aktivieren.</p></figcaption></figure>

Die Vertretung ist als von der Teamleitung eingerichtet gekennzeichnet. Die vertretene Person und die Vertretung sehen sie beide in ihrem eigenen Kalender.

### Niemand kann vertreten: selbst übernehmen

<!-- DRAFT-UNVERIFIED: Die Schaltfläche "Selbst übernehmen" und die Kennzeichnung "Vertretung durch Leitung" gibt es in der Oberfläche noch nicht. Das Backend unterstützt es: POST /approval-delegations mit emergency=true, source team_lead_fallback, Vertretung muss der Aufrufer sein, nur für Teamleitung oder Administrator, nie für sich selbst. -->

Kommt keine Person infrage, kann eine Teamleitung die Genehmigungen eines Teammitglieds für den Zeitraum selbst übernehmen. Die Teamleitung wird dann zur Vertretung.

1. Wählen Sie in der Zeile der Person **Selbst übernehmen**.
2. Prüfen Sie die Vorschau und bestätigen Sie.

Die Vertretung ist als **Vertretung durch Leitung** gekennzeichnet. Alle Prüfungen gelten weiterhin auch für Sie, einschließlich der Vier-Augen-Regel: Haben Sie in derselben Runde bereits eine Stufe desselben Dokuments entschieden, können Sie keine weitere entscheiden.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-team-takeover-de.png" alt="Bestätigung Selbst übernehmen mit Vorschau"><figcaption><p>Eine Teamleitung übernimmt für ein Mitglied.</p></figcaption></figure>

Wer eine Vertretung ändern oder beenden darf: die vertretene Person, die Teamleitung dieser Person zum jetzigen Zeitpunkt und Administratoren. Die Vertretung selbst nie, auch nicht eine Teamleitung, die zur Vertretung geworden ist.

## Vertretung für Ihre Organisation einrichten

**Administratoren** erledigen zwei Dinge.

1. **Die Funktion einschalten.** Die Vertretung wird über die Organisationseinstellung `APPROVAL_DELEGATION_ENABLED` gesteuert. Sie ist standardmäßig aus. Solange sie aus ist, erscheint kein Menüeintrag und Genehmigungen verhalten sich genau wie bisher. Schalten Sie sie erst ein, wenn Sie die Genehmigungsberechtigungen der Personen geprüft haben, die als Vertretung entscheiden sollen.

   <!-- DRAFT-UNVERIFIED: Der Ort des Schalters in der Oberfläche ist noch nicht entschieden. -->

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-admin-switch-de.png" alt="Organisationseinstellung, die die Vertretung im Genehmigungsworkflow einschaltet"><figcaption><p>Der Organisationsschalter für die Vertretung.</p></figcaption></figure>

2. **Teamleitungen zuordnen.** Wer welches Team leitet, ist eine eigene Zuordnung: Eine Person kann eine **Gruppe** oder **einzelne Mitglieder** für einen Zeitraum leiten. Diese Zuordnung erlaubt der Leitung nur, Vertretungen ihres Teams zu sehen und zu verwalten. Sie gibt **keinen Zugriff auf Dokumente** und keine Genehmigungsberechtigung.

   <!-- DRAFT-UNVERIFIED: Die Zuordnung gibt es derzeit in der Datenbank und der Service-Schicht, aber noch keine Oberfläche und keine API-Route zur Pflege. -->

Vertretungen brauchen die Genehmigungsberechtigung für die Stufe, die sie entscheiden. Siehe [Gruppen, Benutzer und Berechtigungen](../../administration-and-setup/settings/global-settings/groups-users-and-permissions/README.md) und [Rechnungsgenehmigungen konfigurieren und testen](../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md).

## Für andere genehmigen

<!-- DRAFT-UNVERIFIED: Der Eingang "Für andere" und das Banner "Du genehmigst für ..." sind im Code dieses Branches nicht vorhanden (die Sichtbarkeit der Dokumente für die Vertretung ist ein späteres Arbeitspaket). Die Entscheidung selbst funktioniert wie beschrieben. -->

Sind Sie eine Vertretung, erscheinen die Genehmigungen, die Sie abdecken, im Dashboard unter **Für andere**. Sie können nach der vertretenen Person filtern.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-inbox-for-others-de.png" alt="Dashboard-Filter Für andere mit Genehmigungen einer vertretenen Person"><figcaption><p>Genehmigungen, die Sie abdecken, erscheinen unter Für andere.</p></figcaption></figure>

1. Öffnen Sie die Genehmigung. Ein Banner nennt, für wen Sie entscheiden und für welche Stufe.

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-approval-banner-de.png" alt="Genehmigungsbildschirm mit dem Banner Du genehmigst für eine Person"><figcaption><p>Das Banner nennt die Person, für die Sie entscheiden.</p></figcaption></figure>

2. Prüfen Sie das Dokument wie gewohnt und genehmigen, lehnen Sie ab oder setzen Sie es mit einer Notiz auf Halt.
3. Prüfen Sie den Genehmigungsverlauf. Er zeigt Sie als entscheidende Person und die vertretene Person als die Person, für die Sie gehandelt haben.

   <figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-history-de.png" alt="Eintrag im Genehmigungsverlauf, der zeigt, dass eine Vertretung für eine andere Person entschieden hat"><figcaption><p>Der Verlauf nennt beide Personen.</p></figcaption></figure>

Lehnt DocBits Ihre Entscheidung ab, sagt die Meldung, dass die Vertretung diesen Schritt nicht abdeckt. Typische Gründe: Die Vertretung ist beendet, die Genehmigung ist eine Gruppengenehmigung, Dokumenttyp, Betrag oder Aktion liegen außerhalb der Vertretung, oder Sie haben in derselben Runde schon einen anderen Schritt entschieden. Hat kurz zuvor jemand denselben Schritt entschieden, sehen Sie, dass der Schritt bereits entschieden wurde; laden Sie das Dokument neu.

## Was festgehalten wird

* Die Genehmigung behält **Sie als entscheidende Person**. Die vertretene Person steht in zusätzlichen Feldern; das Feld, das in der Genehmigungsliste und in Exporten den Genehmiger nennt, bleibt die Person, die entschieden hat.
* Der Genehmigungseintrag hält außerdem die vertretene Person, die Vertretung samt Version, wer sie eingerichtet hat (die Person selbst, eine Teamleitung oder ein Administrator), die Genehmigungsrunde und die Stufe fest.
* Jede Änderung einer Vertretung (angelegt, geändert, verlängert, beendet) und jede darunter getroffene Entscheidung wird in einem Prüfprotokoll gespeichert, das sich nicht nachträglich ändern lässt.
* Das Prüfprotokoll enthält keinen Freitext und keine Belegdaten.

## Häufige Fragen

**Sieht meine Vertretung alle meine Dokumente?** Nein. Eine Vertretung entscheidet nur Genehmigungen, die Ihnen persönlich zugewiesen sind und zur Vertretung passen.

**Kann ich Gruppengenehmigungen vertreten lassen?** Nein. Eine Gruppengenehmigung bleibt bei den Mitgliedern der Gruppe.

**Kann ich für dieselben Tage zwei Vertretungen benennen?** Nein. An einem Tag deckt eine Vertretung ab.

**Kann meine Vertretung meine Genehmigungen weitergeben?** Nein. Eine Vertretung wird nie weitergegeben.

**Was passiert nach dem letzten Tag?** Die Vertretung endet von selbst. Sie müssen nichts tun.

**Was, wenn ich früher zurückkomme?** Wählen Sie in Ihrer Liste der Vertretungen **Ich bin zurück**.

**Kann eine Teamleitung Dokumente des Teams lesen?** Nein. Die Teamansicht zeigt nur, wer vertreten wird und für wie viele Tage.

**Ich sehe Meine Vertretung nicht.** Die Funktion ist für Ihre Organisation ausgeschaltet. Fragen Sie Ihren Administrator.

## Verwandte Seiten

* [Rechnung genehmigen oder ablehnen](approve-or-reject-invoices.md)
* [Rechnungsgenehmigungen konfigurieren und testen](../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)
* [Dokumentenaufgaben](tasks.md)
* [Benutzerkonfigurationsoptionen](user-configuration-options.md)
