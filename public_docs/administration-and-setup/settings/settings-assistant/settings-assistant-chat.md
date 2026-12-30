# Einstellungs-Assistent: Was der Chat kann

Der Chat des [Settings Assistant](README.md) beantwortet Fragen zu Ihren Einstellungen, warnt Sie, wenn ein Import nicht mehr funktioniert, und ändert mit Ihrer Bestätigung eine Einstellung für Sie. Er erspart Ihnen die Suche im Einstellungsmenü, wenn Sie wissen, **was** Sie wollen, aber nicht, **wo** die Einstellung liegt, oder wenn Sie sich fragen, **warum** etwas nicht passiert.

{% hint style="warning" %}
Der Assistent kann Einstellungen Ihrer laufenden Organisation ändern, auch Dokumenttypen ausschalten und ein Feld oder eine Importverbindung löschen. Er ändert nie von sich aus etwas: Sie sehen immer zuerst eine Vorschau und bestätigen. Lesen Sie die Vorschau sorgfältig, besonders die Werte **current → proposed**. Siehe [Einstellungen sicher ändern](#einstellungen-sicher-aendern).
{% endhint %}

## Was er kann

| Sie möchten … | Beispiel | Was Sie erhalten |
|---|---|---|
| Eine Einstellung finden | „Wo finde ich die Einstellungen für den E-Mail-Import?“ | Den Pfad (zum Beispiel Settings / Import) und eine Schaltfläche **Open setting**, die zur Einstellung springt und sie hervorhebt |
| Eine Einstellung verstehen | „Wie aktiviere ich die Barcode-Erkennung?“ | Eine kurze Erklärung zu jeder passenden Einstellung: wann Sie sie einschalten, wann Sie sie ausgeschaltet lassen |
| Ihre Konfiguration prüfen | „Warum ist der Bestellabgleich nicht aktiv?“ | Den aktuellen Wert jeder zugehörigen Einstellung in Ihrer Organisation (**Current: On** oder **Current: Off**) und welche Einstellung Sie blockiert |
| Einen defekten Import erkennen | Eine rote Karte oben im Panel | Welches Postfach oder welche FTP-Verbindung fehlschlägt, wie oft und einen wahrscheinlichen Grund |
| Eine Einstellung sicher ändern | **Switch off** bei einem fehlerhaften Postfach in einer Befund-Karte | Eine Vorschau der Änderung. Nichts wird gespeichert, bevor Sie bestätigen. |
| Eine Seite kennenlernen | **Watch video explanation** | Ein kurzes Video zur aktuellen Seite (nur für ausgewählte Seiten) |

## Fragen stellen

Geben Sie eine Frage in das Feld unten ein („Frage zu Ihren Einstellungen stellen …“) und drücken Sie **Enter**. Der Assistent zeigt, was er gerade tut („Konfiguration wird gelesen …“, „Dokumentation wird durchsucht …“, „Antwort wird geschrieben …“), und Sie können ihn jederzeit mit **Stop** anhalten.

Wenn Sie das Panel auf einer Einstellungsseite öffnen, begrüßt es Sie **für diese Seite** und bietet drei passende Fragen an. Ein Klick auf eine Frage sendet sie sofort. Während einer Unterhaltung bleibt der Chip **Help with this page** unten stehen und fragt „Was kann ich auf dieser Seite konfigurieren?“.

| Seite | Beispielfragen |
|---|---|
| Company Information | „Wie ändere ich unsere Firmenadresse?“, „Wo lade ich unser Logo hoch?“, „Welche Domains sind für unsere Organisation registriert?“ |
| Import | „Ist der E-Mail-Import für uns aktiv?“, „An welche E-Mail-Adresse senden wir Dokumente?“, „Wie richte ich einen FTP- oder SFTP-Import ein?“ |
| Classify & Extract | „Welches KI-Modell wird für die Extraktion verwendet?“, „Ist das Aufteilen von Dokumenten nach Barcodes für uns aktiv?“, „Kann ich für einen Lieferanten ein anderes KI-Modell verwenden?“ |
| Users | „Wie lade ich einen neuen Benutzer ein?“, „Wie mache ich einen Benutzer zum Administrator?“, „Wie deaktiviere ich einen Benutzer?“ |
| Settings overview | „Wie aktiviere ich die Barcode-Erkennung?“, „Warum ist der Bestellabgleich nicht aktiv?“, „Wo finde ich die Einstellungen für den E-Mail-Import?“ |

### Einen Experten wählen

Die Schaltfläche neben dem Fragefeld zeigt **Automatic**, bis Sie einen Experten wählen. Klicken Sie darauf, um **Choose an expert** zu öffnen:

| Experte | Deckt ab |
|---|---|
| Automatic | Basierend auf Ihrer Frage |
| DocBits Table Expert | Zeilen, Spalten und Training |
| PO-Matching | Bestellungen und Wareneingänge |
| Export | Fehler, Mapping und Infor IDM |
| Touchless & readiness | Manuelle Schritte reduzieren |
| Rules & scripts | Validierung entwerfen und testen |
| Document types & fields | Erkennung, Layout und Pflichtfelder |

Wählen Sie einen Experten, wenn Sie den Bereich Ihrer Frage bereits kennen; mit **Automatic** entscheidet der Assistent anhand Ihrer Frage. Solange ein Experte ausgewählt ist und die Unterhaltung leer ist, bietet das Panel eine passende Frage für diesen Experten an. Der Experte bleibt für die von Ihnen gesendeten Fragen ausgewählt, bis Sie zurück zu **Automatic** wechseln oder eine neue Unterhaltung starten. Während eine Antwort läuft, ist die Auswahl nicht verfügbar.

### Beispiel: Eine Einstellung finden

Sie fragen **„Wie ändere ich unsere Firmenadresse?“**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-company-address-de.png" alt="Der Assistent antwortet mit dem Pfad zur Firmenadresse und einer Schaltfläche „Open setting“"><figcaption><p>Die Antwort nennt den Ort, und die Karte gibt Ihnen den genauen Pfad und eine Schaltfläche <strong>Open setting</strong>.</p></figcaption></figure>

Klicken Sie auf **Open setting**: DocBits öffnet die Seite, scrollt zur Einstellung und hebt sie einige Sekunden lang hervor.

### Beispiel: Eine Einstellung mit mehreren Namen verstehen

Sie fragen **„Wie aktiviere ich die Barcode-Erkennung?“**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-barcode-de.png" alt="Der Assistent erklärt die drei Barcode-Einstellungen und wann man jede aktiviert"><figcaption><p>Passt ein Begriff auf mehrere Einstellungen, listet der Assistent jede auf, mit <strong>Enable when</strong> und <strong>Leave off when</strong>.</p></figcaption></figure>

„Barcode-Erkennung“ kann drei verschiedene Einstellungen meinen, daher fragt der Assistent *Meinten Sie: QR Code Extraction, Barcode Assignment oder Split Document on Barcode?* und erklärt jede:

* **QR Code Extraction**: liest unterstützte Barcodes und QR-Codes automatisch während der Verarbeitung. Aktivieren Sie sie, wenn Ihre Dokumente nützliche Codes tragen.
* **Barcode Assignment**: lässt einen Prüfer decodierte Barcode-Werte während der Validierung von Hand Feldern zuordnen. Sie braucht die Extraktion, die den Code zuerst erkennt, und macht die Verarbeitung nicht touchless.
* **Split Document on Barcode**: teilt eine hochgeladene Datei an Trennseiten in einzelne Dokumente auf. Verwenden Sie sie nur, wenn die Trenncodes zuverlässig sind.

### Beispiel: Herausfinden, warum etwas nicht passiert

Sie fragen **„Warum ist der Bestellabgleich nicht aktiv?“**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-po-matching-de.png" alt="Der Assistent zeigt den aktuellen Wert jeder Einstellung zum Bestellabgleich"><figcaption><p>Bei einer „Warum“-Frage liest der Assistent Ihre Konfiguration und zeigt jede Einstellung mit ihrem <strong>Current</strong> Wert.</p></figcaption></figure>

In diesem Beispiel ist der Bestellabgleich für alle vier Dokumenttypen **On**, und die Einstellung **Auto export if PO matched 100%** ist **Off**, daher laufen der automatische Abgleich und Export nicht. Jede Karte zeigt **Current: On / Off** und eine Schaltfläche **Open setting**, sodass Sie es gleich beheben können. Zu den Abgleichregeln und Toleranzen siehe [Purchase Order Matching Rules](../global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md). Um zu sehen, warum Dokumente eines Lieferanten nicht abgeglichen werden, öffnen Sie [Touchless Intelligence: Bestellabgleich-Diagnose](../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### Beispiel: Benutzerdefinierte Validierungsregeln

Auf **Settings → Document Types → Custom Validation Rules** schlägt das Panel Fragen für diese Seite vor, etwa **Welche Validierungsregeln gibt es für diesen Dokumenttyp?** und **Was passiert, wenn eine Validierungsregel fehlschlägt?**

<figure><img src="../../../.gitbook/assets/settings-assistant-in-custom-validation-rules-de.png" alt="Die Seite Custom Validation Rules in den Einstellungen mit der Regelliste in der Mitte und dem Einstellungs-Assistenten mit drei vorgeschlagenen Fragen rechts"><figcaption><p>Die Seite <strong>Custom Validation Rules</strong> mit dem Assistenten rechts. Die Regelliste steht in der Mitte, die drei Vorschläge des Panels lauten: <strong>Welche Validierungsregeln gibt es für diesen Dokumenttyp?</strong>, <strong>Wie lege ich eine neue Validierungsregel an?</strong> und <strong>Was passiert, wenn eine Validierungsregel fehlschlägt?</strong></p></figcaption></figure>

Nutzen Sie den Assistenten hier, um die richtige Einstellung zu finden und zu erfahren, was eine Regel tut. Um eine Regel zu erstellen oder zu ändern, arbeiten Sie auf der Seite selbst: siehe [Custom Validation Rules](../global-settings/document-types/custom-validation-rules.md) und [Duplicate a Custom Validation Rule](../global-settings/document-types/duplicate-a-custom-validation-rule.md). Verwechseln Sie **Custom Validation Rules** (Regeln für die Felder eines Dokumenttyps) nicht mit der **E-Invoice Validation** (die Prüfung von XRechnung-, ZUGFeRD- und Factur-X-Dateien).

### Links und Screenshots in Antworten

* Antworten können **View documentation**-Links enthalten. Sie verweisen nur auf docs.docbits.com und öffnen sich in einem neuen Tab. Sie erscheinen, wenn die Dokumentationssuche in Ihrer Umgebung verfügbar ist.
* Antworten können **Screenshots** aus der Dokumentation zeigen. Klicken Sie auf eine Vorschau, um sie zu vergrößern.
* **Copy answer** (das kleine Kopier-Symbol neben einer Antwort) kopiert den Text.

Liegt eine Frage außerhalb des Einstellungsbereichs, oder findet der Assistent in den DocBits-Informationen, die ihm vorliegen, nichts dazu, sagt er das (*Ich finde nichts zu … in den hier verfügbaren DocBits-Informationen*) und verlinkt auf die nächstliegende Seite. Er rät nicht.

## Befunde: Der Assistent warnt Sie

Wenn etwas in Ihrer Konfiguration nicht mehr funktioniert, erscheint oben im Panel eine **rote Karte**. Sie müssen nicht fragen. Der Assistent prüft erneut, sobald Sie das Panel öffnen und sobald Sie zum Browser-Tab zurückkehren.

<figure><img src="../../../.gitbook/assets/settings-assistant-finding-expanded-de.png" alt="Eine aufgeklappte Befund-Karte, die ein Postfach zeigt, das nach drei fehlgeschlagenen Versuchen ausgeschaltet wurde"><figcaption><p>Ein aufgeklappter Befund: das Postfach, sein Zustand (<strong>Switched off</strong>), die Anzahl der fehlgeschlagenen Versuche und der Grund.</p></figcaption></figure>

Derzeit gibt es zwei Prüfungen:

| Prüfung | Titel der Karte | Was gezählt wird |
|---|---|---|
| E-Mail-Import | „E-Mail-Import: 1 Postfach betroffen“ | Postfächer mit fehlgeschlagenen Anmeldungen |
| FTP-Import | „FTP-Import: 2 Verbindungen betroffen“ | Verbindungen mit fehlgeschlagenen Verbindungs- oder Anmeldeversuchen |

Jede Karte hat drei Schaltflächen:

* **Show errors** (danach **Hide**): listet bis zu zehn betroffene Postfächer oder Verbindungen mit dem Zustand (**Switched off** oder **Retrying**), der Anzahl der fehlgeschlagenen Versuche und dem Grund auf.
* **Open import settings**: öffnet **Settings → Import**.
* **Help me fix this**: startet einen Chat, in dem der Assistent Sie durch den Grund führt.

Die Zusammenfassungszeile sagt Ihnen, wie ernst es ist: *Ausgeschaltet: Von hier wird nichts importiert.* bedeutet, dass nichts ankommt; *Wird weiter versucht, aber Importe schlagen wahrscheinlich fehl.* bedeutet, dass DocBits es weiter versucht, aber die Anmeldung nicht funktioniert; eine Mischung aus beidem wird zum Beispiel als *1 ausgeschaltet, 2 werden weiter versucht.* angezeigt.

### Gründe, die Sie sehen können

| Angezeigter Grund | Was zu tun ist |
|---|---|
| Anmeldung durch Richtlinie blockiert (z. B. Basisauthentifizierung deaktiviert oder App-Passwort/MFA erforderlich) | Bitten Sie Ihren Mail-Administrator um ein App-Passwort oder stellen Sie das Postfach auf moderne Authentifizierung um |
| Anmeldung abgelehnt (Benutzername und Passwort prüfen) | Das Passwort hat sich geändert. Geben Sie das neue in den Importeinstellungen ein |
| Postfach oder Pfad nicht gefunden | Das Postfach wurde umbenannt oder gelöscht. Prüfen Sie die Adresse oder den Ordner |
| Server nicht erreichbar | Prüfen Sie den Servernamen und Ihre Firewall |
| Zeitüberschreitung beim Verbinden | Der Server ist langsam oder blockiert. Versuchen Sie es später erneut |
| Zertifikat- oder TLS-Verbindung fehlgeschlagen | Prüfen Sie die Verschlüsselungseinstellung und das Serverzertifikat |
| Grund konnte nicht ermittelt werden | Öffnen Sie die Importeinstellungen und testen Sie die Verbindung |

### Eine fehlerhafte Verbindung ausschalten oder löschen

In einer aufgeklappten Zeile können Sie **Switch off** (wird nur angezeigt, solange die Verbindung an ist) oder **Delete** verwenden. Beide fragen zuerst nach einer Bestätigung. Nach **Switch off** erscheint eine Ergebniszeile mit einer Schaltfläche **Undo**. **Löschen ist dauerhaft**: *Es wird dauerhaft entfernt und kann nicht wiederhergestellt werden*, und die Ergebniszeile hat kein **Undo**. Hat zwischenzeitlich jemand anderes das Postfach geändert, sehen Sie *Dieses Postfach wurde zwischenzeitlich geändert. Bitte prüfen Sie es und versuchen Sie es erneut.* und es wird nichts geändert.

## Einstellungen sicher ändern

Der Assistent ändert nie von sich aus etwas. Jede Änderung folgt denselben Schritten:

1. **Preview**: Sie sehen die Einstellung, ihren Geltungsbereich (**Organization**) und den Wert **current → proposed**. Es ist noch nichts gespeichert.
2. **Ihre Bestätigung**: Sie klicken auf **Confirm** (oder **Yes**). Das kann nur ein Organisations-Administrator.
3. **Ergebniszeile**: Der Chat zeigt **Changed: (setting) → (value)**.
4. **Undo**: Wo eine Änderung zurückgenommen werden kann, lässt Sie eine Schaltfläche mit Countdown (zum Beispiel „Noch 14 Min. verfügbar“) die Änderung innerhalb von 15 Minuten zurücknehmen. Die Änderung wird außerdem im Protokoll festgehalten.

Hat sich der Wert geändert, seit Sie den Dialog geöffnet haben, sehen Sie *Diese Einstellung hat sich geändert, seit Sie diesen Dialog geöffnet haben. Bitte erneut prüfen.* und es wird nichts angewendet.

**Beispiel (zur Veranschaulichung).** Eine Empfehlungskarte zu **Auto export if PO matched 100%** zeigt neben **Open setting** eine Schaltfläche **Apply**. Sie klicken auf **Apply**; der Dialog **Apply this change?** zeigt *Current: Off → Proposed: On*; Sie klicken auf **Confirm**; **Setting updated.** erscheint mit einer Schaltfläche **Undo**. Karten ohne Schaltfläche **Apply** dienen nur der Navigation: Nutzen Sie **Open setting** und ändern Sie den Wert selbst.

### Was der Assistent ändern kann

| Änderung | Beispielanfrage (zur Veranschaulichung) |
|---|---|
| Eine einzelne Organisationseinstellung (**Apply** bei einer Empfehlung) | „Automatischen Bestellabgleich und Export einschalten“ |
| Dokumenttypen ein- oder ausschalten | „Dokumenttyp Lieferschein deaktivieren“ |
| Eine Zugriffsgruppe umbenennen | „Die Gruppe Einkäufer in Einkauf umbenennen“ |
| Suchmodus eines Nachschlagefelds (Auto oder Manuell) | „Lieferanten manuell statt automatisch suchen“ |
| Ein Feld löschen | „Das Feld Kostenstelle löschen“ |
| Eine inaktive Validierungsregel aus einem Katalog anlegen | Öffnen Sie **Custom Validation Rules** und beschreiben Sie die Prüfung |
| Eine inaktive Transformationsregel anlegen | „Eine Regel anlegen, die Bindestriche aus der USt-IdNr. des Lieferanten entfernt“ |
| Eine Importverbindung ausschalten oder löschen | Nutzen Sie die Schaltflächen in der Befund-Karte |

Das Ausschalten eines Dokumenttyps, das Löschen eines Felds und das Löschen einer Importverbindung wirken sich auf die laufende Verarbeitung aus. Prüfen Sie die Vorschau doppelt. Das Löschen einer Importverbindung kann nicht rückgängig gemacht werden, und bei den anderen Änderungen sollten Sie nicht davon ausgehen, dass **Undo** angeboten wird.

### Regelentwürfe

Bitten Sie um eine **Transformationsregel**, zeigt der Assistent zuerst eine **Rule preview**: den Regelnamen und einen einfachen Satz („Bindestriche aus der USt-IdNr. des Lieferanten entfernen“), das Ziel (Kopffeld, Spalte einer Tabelle, Zeilen einer Tabelle, Dokumentattribut) und einen Test an Beispieldokumenten, zum Beispiel **Applies to 4 of 5 samples** (die Zahlen sind ein Beispiel), wobei jedes Dokument mit **Applies**, **Does not apply** oder **Applies, no change** markiert ist.

Mit **Create rule** speichern Sie sie. Die Regel wird **inaktiv** angelegt: Sie aktivieren sie selbst, nachdem Sie sie geprüft haben. Das Anlegen können Sie 15 Minuten lang rückgängig machen; danach löschen Sie die Regel in der Regelliste.

## Schritt-für-Schritt-Anleitungen

Für größere Aufgaben führt Sie der Assistent Schritt für Schritt:

* [Fehlgeschlagene Exporte retten](rescue-failed-exports.md): `/export`
* [Schritt für Schritt live gehen](go-live-step-by-step.md): `/golive`
* [Einen Lieferanten verbessern](improve-a-supplier.md): `/suppliers`
* [Einstellungen in eine andere Organisation übertragen](bring-settings-to-another-organisation.md): `/transport`
* [Warum kann ich einen Beleg nicht sehen oder ändern?](ask-for-document-access.md): für alle Benutzer, im Dashboard und im Beleg

## Videoerklärungen

Auf ausgewählten Seiten (derzeit **Layouts**, **Users** und **Sub-Organizations**) bietet der Assistent **Watch video explanation** an. Das Video wird im Panel abgespielt, hat Untertitel und ein Transkript (**Show transcript**) und verwendet Ihre Sprache, wenn eine Version dafür existiert.

## Grenzen und Meldungen

Eine Frage kann bis zu 4000 Zeichen lang sein, eine Unterhaltung behält die letzten 50 Beiträge in Ihrem Browser, und über den Assistenten können höchstens 10 Regeln pro Stunde angelegt werden.

| Meldung | Bedeutung |
|---|---|
| Zu viele Anfragen. Bitte kurz warten. | Sie haben schnell viele Fragen gesendet. **Retry** wird nach kurzer Wartezeit aktiv. |
| Nur für Administratoren verfügbar. | Ihr Konto ist kein Organisations-Administrator. |
| Der Assistent ist vorübergehend nicht erreichbar. | Versuchen Sie es in einigen Minuten erneut. |
| Der Assistent antwortet nicht rechtzeitig. | Die Antwort hat nicht rechtzeitig begonnen. Klicken Sie auf **Retry**. |
| Etwas ist schiefgelaufen. Bitte versuchen Sie es erneut. | Ein allgemeiner Fehler. Die **Error ID** kann für den Support kopiert werden. |
| Der Assistent wird gerade eingerichtet | Die Funktion ist in Ihrer Umgebung noch nicht verfügbar. |
| Sie haben die Organisation gewechselt — diese Antwort gilt hier nicht mehr. | Sie haben die Organisation gewechselt, während eine Antwort oder eine Änderung geöffnet war. |

## Tipps

* Fragen Sie nach **einer Sache auf einmal**. „Wo ist der E-Mail-Import und ist er an?“ funktioniert besser als zwei Fragen.
* Sagen Sie, **was Sie erreichen möchten**, nicht den Namen einer Einstellung. „Ich möchte, dass Rechnungen exportiert werden, ohne dass jemand sie ansieht“ findet die richtigen Einstellungen.
* Sie sind unsicher? Nutzen Sie **Open setting** und sehen Sie sich die Seite an.

## Verwandte Seiten

* [Einstellungs-Assistent](README.md)
* [Analyse-Dashboard](../../analytics-dashboard/README.md)
* [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md)

**Wie prüfe ich einen Änderungsvorschlag?** · [Betrieb und Übergabe](../../../practice/50-cases.md#set-9) · [Organisationsadmin · QR-Erkennung ändern](../../../practice/50-cases.md#chat-5)
