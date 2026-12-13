# Vertretung im Genehmigungsworkflow

Während Ihrer Abwesenheit kann eine andere Person Dokumente für Sie genehmigen. Die Dokumente bleiben Ihnen zugewiesen. Sie können weiterhin selbst genehmigen.

## Vertretungen öffnen

Öffnen Sie **Vertretungen** in der Seitenleiste. Sie gelangen direkt zu **Meine Vertretung**. Für Teamleitungen und Administratoren enthält die Gruppe **Vertretungen** zwei Einträge, **Meine Vertretung** und **Mein Team**. In der schmalen Seitenleiste öffnet ein einziges Symbol das Untermenü.

Über die Suche `/sitemap?q=Vertretung` finden Sie die für Ihre Rolle verfügbaren Seiten. Fehlt der Eintrag, fragen Sie Ihre Organisationsadministration, ob die Funktion eingeschaltet ist.

![Vertretungen in der schmalen Seitenleiste mit geöffnetem Untermenü](../../.gitbook/assets/approval-delegation/approval-delegation-menu-entry-de.png)

## Eigene Vertretung planen

1. Wählen Sie unter **Meine Vertretung** die Schaltfläche **Vertretung einrichten**. Im Feld **Vertretene Person** steht fest **Sie**.
2. Wählen Sie ganze Tage oder geben Sie Start- und Endzeit in der angezeigten Zeitzone an. Bei ganzen Tagen zählt der letzte Tag mit. Datumsangaben folgen Ihrer Kontoeinstellung.
3. Suchen Sie unter **Vertretung** nach einem Namen und wählen Sie eine verfügbare Person.
4. Prüfen Sie in der Vorschau, wie viele offene Genehmigungen die Person übernehmen kann. Beim Genehmigen prüft DocBits die Berechtigungen erneut.
5. Speichern Sie die Vertretung. Sie endet automatisch zum gewählten Zeitpunkt.

![Neue Vertretung mit aktivierter E-Mail-Option](../../.gitbook/assets/approval-delegation/approval-delegation-dialog-preview-de.png)

Zwei Vertretungen dürfen direkt aufeinanderfolgen. Bei einer Überschneidung öffnen Sie die bestehende Regel oder passen die Zeiten an.

Sie können eine Ersatzperson vormerken. Erst wenn Sie den Ersatz aktivieren, übernimmt diese Person. Der bisherige Übergabetext wird dabei entfernt.

### Mitteilungen und Kommentare

Auf **Meine Vertretung** finden Sie die Karte **Mitteilungen**. Ein Punkt in der Seitenleiste weist auf ungelesene Mitteilungen hin. Eine eigene Glocke für Vertretungen gibt es nicht.

{% hint style="info" %}
Aktivieren Sie vor dem Speichern die E-Mail-Option, wenn Sie Ihre Vertretung benachrichtigen möchten. Die Option ist standardmäßig aus. Ihre Vertretung erhält eine Nachricht beim Speichern und eine Erinnerung am ersten Tag. Beide können Ihren Kommentar enthalten. Beginnt die Vertretung heute, können beide Nachrichten heute eintreffen.
{% endhint %}

### Vertretung ändern oder aufheben

Öffnen Sie den Eintrag im Kalender. Wählen Sie **Vertretung bearbeiten**, um den Zeitraum anzupassen. Kehren Sie früher zurück, wählen Sie **Vertretung aufheben**. Die vertretene Person, ihre aktuelle Teamleitung und die Organisationsadministration dürfen die Regel verwalten. Die Vertretung selbst darf sie weder ändern noch aufheben.

## Für andere genehmigen

{% hint style="info" %}
Zeigen Sie im Dashboard auf das orange Vertretungssymbol, um zu sehen, wen Sie vertreten. Ein Klick zeigt nur offene Genehmigungen, die Sie für diese Personen übernehmen können. Ein erneuter Klick hebt den Filter auf. Wenn alle Vertretungen erst später beginnen, ist das Symbol grau. Ein Klick filtert die Liste direkt im Dashboard. Bis zum Beginn der ersten Vertretung bleibt sie leer. Die Verwaltung öffnen Sie über das Seitenmenü. Die Zahl am Symbol zeigt die offenen Genehmigungen, die Sie übernehmen können. Vertreten Sie mehrere Personen, wählen Sie nach dem Klick eine einzelne Person oder alle aus.
{% endhint %}

![Dashboard nach zwei vertretenen Personen gefiltert](../../.gitbook/assets/approval-delegation/approval-delegation-inbox-for-others-de.png)

1. Öffnen Sie das Dokument mit Ihrem eigenen Konto. Prüfen Sie im Genehmigungsformular, für wen und für welche Stufe Sie handeln.
2. Prüfen Sie den Beleg. In Vertretung sind nur **Genehmigen** und **Genehmigen und korrigieren** möglich. **Ablehnen**, **Zurückhalten** und **Ablehnen und korrigieren** sind ausgeschlossen.
3. Prüfen Sie den Genehmigungsverlauf. Er nennt Sie als entscheidende Person und zeigt, für wen Sie genehmigt haben.

![Genehmigungsverlauf mit Vertretung und vertretener Person](../../.gitbook/assets/approval-delegation/approval-delegation-history-de.png)

### Wann die Vertretung nicht greift

* Nur persönlich zugewiesene Schritte sind delegierbar. Ein Gruppenschritt bleibt bei der Gruppe, auch wenn zusätzlich eine Person eingetragen ist.
* Die vertretene Person muss selbst genehmigen dürfen. Sie benötigen die Berechtigung für dieselbe Stufe und denselben Dokumenttyp. Sie können eine Vertretung nicht weitergeben.
* Der Server prüft die **Vier-Augen-Regel**. Wer in derselben Runde dieses Dokuments bereits entschieden hat, kann keinen weiteren Schritt in Vertretung genehmigen. Wer in Vertretung genehmigt hat, darf in dieser Runde auch nicht mehr selbst direkt entscheiden.
* Kann der Server eine Betragsgrenze oder Währung nicht prüfen, lässt er keine Vertretung zu. Derzeit liest er diese Werte bei der Entscheidung nicht aus. Regeln mit einer solchen Einschränkung decken deshalb **kein Dokument** ab.

{% hint style="warning" %}
Eine neue Vertretung kann in einer zwischengespeicherten Ansicht erst nach Ablauf des Caches sichtbar werden. Laden Sie die Ansicht dann neu. Eine feste Wartezeit ist nicht bestätigt.
{% endhint %}

## Ein Teammitglied vertreten lassen

1. Öffnen Sie **Vertretungen > Mein Team > Kalender**. Teamleitungen sehen ihren Teilbaum, Organisationsadministratoren die gesamte Organisation. Das Zeitfenster umfasst vier Wochen.
2. Suchen Sie nach einem Namen oder wählen Sie unter **Bereich** eine Leitung aus. Der Kalender zeigt dann deren Teilbaum. Mit **Status** filtern Sie beispielsweise nach Personen mit oder ohne Vertretung.
3. Wählen Sie in der Zeile der Person den ersten Tag. Legen Sie den Zeitraum und die Vertretung fest. Wählen Sie **Jetzt aktivieren** oder für einen späteren Beginn **Für … einplanen**.

![Teamkalender über vier Wochen mit Bereich und Status](../../.gitbook/assets/approval-delegation/approval-delegation-team-calendar-de.png)

{% hint style="warning" %}
**Ohne Vertretung** bedeutet nicht automatisch **Heute ungedeckt**. Eine Lücke setzt voraus, dass die Person heute nachweislich abwesend ist und keine wirksame Vertretung hat. In Produktion ist derzeit keine Abwesenheitsquelle angebunden. Ohne diese Daten zeigt die Lückenansicht keine Fälle. Prüfen Sie bekannte Abwesenheiten im Kalender selbst.
{% endhint %}

## Vertretung für Ihre Organisation einrichten

Nur Organisationsadministratoren können die Funktion ein- und ausschalten. Sie ist standardmäßig ausgeschaltet.

1. Öffnen Sie **Einstellungen > Unternehmensinformationen**.
2. Öffnen Sie den Abschnitt **Vertretung im Genehmigungsworkflow** und schalten Sie **Vertretungen aktivieren** ein.

![Schalter für Vertretungen unter Unternehmensinformationen](../../.gitbook/assets/approval-delegation/approval-delegation-admin-switch-de.png)

Wenn Sie die Funktion ausschalten, verschwinden die Menüeinträge und Seiten. Gespeicherte Regeln bleiben erhalten. DocBits prüft Genehmigungen wieder wie vor dem Einschalten. Niemand kann mehr in Vertretung genehmigen.

### Hierarchie im Orgchart bearbeiten

Öffnen Sie als Organisationsadministrator **Vertretungen > Mein Team > Orgchart > Karten**. Die Zuordnung erlaubt einer Leitung, Vertretungen im eigenen Team zu verwalten. Sie gewährt weder Dokumentzugriff noch Genehmigungsrechte.

Hat Ihre Organisation den Einstellungsassistenten aktiviert, können Sie ihn als Organisationsadministrator unter **Meine Vertretung**, **Mein Team** und im **Orgchart** über **Assistent anzeigen** öffnen. Fragen Sie zum Beispiel, wie Sie eine Führungskraft zuordnen, Gruppenvorschläge nutzen oder eine CSV-Datei importieren. Die Änderungen nehmen Sie selbst im Orgchart vor. Teamdaten werden dem Assistenten erst hinzugefügt, wenn Sie Kennzahlen oder die Struktur ohne Namen auswählen.

* **Karte platzieren.** Ziehen Sie eine Person aus **Ohne Vorgesetzte** auf eine freie Stelle im Orgchart. Ziehen Sie die Karte an die gewünschte Position. DocBits speichert die Position für Ihr Konto in dieser Organisation. Um die Zuordnung für das Team zu speichern, ziehen Sie die Karte auf die Karte der Leitung.
* **Verbindung erstellen.** Ziehen Sie eine Linie vom unteren Andockpunkt der Leitung zum oberen Andockpunkt des Teammitglieds. Sie können auch oben beim Teammitglied beginnen und die Linie zur Leitung ziehen.
* **Verbindung lösen.** Klicken Sie auf die Linie und dann auf **×**. Mit **Rückgängig** stellen Sie die Verbindung wieder her.
* **Personen zuordnen.** Ziehen Sie eine Person aus **Ohne Vorgesetzte** auf die Karte der Leitung. Für mehrere Personen markieren Sie die Namen, wählen **Auswahl zuordnen** und suchen die Leitung.

DocBits lehnt Zuordnungen ab, die einen Kreis bilden, die zulässige Hierarchietiefe überschreiten oder einer Person mehrere direkte Vorgesetzte geben. **CSV importieren** und **Aus Gruppen vorschlagen** sind Einstiegshilfen unter **Organisation einrichten**. Prüfen Sie die Zuordnungen vor der Übernahme.

![Orgchart mit Andockpunkten und Personen ohne Vorgesetzte](../../.gitbook/assets/approval-delegation/approval-delegation-orgchart-de.png)

## Verwandte Seiten

* [Rechnung genehmigen oder ablehnen](approve-or-reject-invoices.md)
* [Rechnungsgenehmigungen konfigurieren und testen](../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)
* [Benutzerkonfigurationsoptionen](user-configuration-options.md)
