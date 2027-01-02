# Einstellungs-Assistent

Der **Settings Assistant** (Einstellungs-Assistent) ist ein Chat-Panel im Bereich Einstellungen. Sie stellen eine Frage in normaler Sprache, er liest die Konfiguration Ihrer Organisation, antwortet und führt Sie direkt zur richtigen Einstellung. Er kann Sie auch warnen, wenn etwas in Ihrer Konfiguration nicht mehr funktioniert, und mit Ihrer Bestätigung eine Einstellung für Sie ändern. Außerdem findet er die passende Hilfeseite auf docs.docbits.com.

Am meisten hilft er, wenn Sie wissen, **was** Sie wollen („Dokumente nicht mehr nach Barcodes trennen“), aber nicht, **wo** die Einstellung liegt, oder wenn Sie sich fragen, **warum** etwas nicht passiert („Warum ist der Bestellabgleich nicht aktiv?“).

<figure><img src="../../../.gitbook/assets/settings-assistant-panel-open-de.png" alt="Das Panel des Einstellungs-Assistenten auf der rechten Seite des Einstellungsbereichs mit einer Begrüßung für die aktuelle Seite, drei Beispielfragen und dem Fragefeld"><figcaption><p>Der Einstellungs-Assistent auf der Seite Unternehmensinformationen: eine Begrüßung für die aktuelle Seite, drei Beispielfragen und das Fragefeld.</p></figcaption></figure>

Was Sie fragen können und was er ändern kann, beschreibt [Einstellungs-Assistent: Was der Chat kann](settings-assistant-chat.md).

## Wer ihn nutzen kann

* Der **Organisations-Administrator** schaltet den Assistenten für die gesamte Organisation ein oder aus. Er ist **standardmäßig ausgeschaltet**.
* Ist er eingeschaltet, kann jeder Administrator, der **Einstellungen** öffnen kann, das Panel für sich ein- oder ausblenden.
* Änderungen (eine Empfehlung anwenden, eine Importverbindung ausschalten oder löschen, eine Regel anlegen) sind **Organisations-Administratoren** vorbehalten. Andere Benutzer erhalten die Meldung _Nur für Administratoren verfügbar._

## Einschalten

1. Gehen Sie zu **Einstellungen → Organisation & Zugriff → Unternehmensinformationen**.
2. Öffnen Sie den Abschnitt **Assistenten**.
3. Schalten Sie **Einstellungs-Assistenten aktivieren** ein.

<figure><img src="../../../.gitbook/assets/settings-assistant-org-switch-de.png" alt="Der Abschnitt Assistenten in den Unternehmensinformationen mit den Schaltern für den Einstellungs-Assistenten, den Validierungs-Assistenten und die Erklärstimme"><figcaption><p>Der Abschnitt Assistenten. Der Einstellungs-Assistent hat einen eigenen Schalter; der Validierungs-Assistent und die Erklärstimme sind eigene Funktionen.</p></figcaption></figure>

Eine kurze Meldung bestätigt **Einstellungs-Assistent aktiviert**. Solange der Schalter aus ist, erscheinen das Panel und seine Schaltfläche nirgends.

{% hint style="warning" %}
Der **Validierungs-Assistent** im selben Abschnitt ist eine andere Funktion. Er erklärt blockierende Felder in einem Dokument und kann keine Einstellung ändern. Das Umschalten des einen wirkt sich nicht auf den anderen aus.
{% endhint %}

## Das Panel öffnen und schließen

Auf jeder Seite des Einstellungsbereichs blendet eine kleine **Wunderlampen-Schaltfläche** neben dem Suchfeld der Einstellungen den Assistenten ein oder aus.

<figure><img src="../../../.gitbook/assets/settings-assistant-in-company-settings-de.png" alt="Die Seite Unternehmensinformationen in den Einstellungen mit der Einstellungsnavigation links, der Seite in der Mitte und dem Panel des Einstellungs-Assistenten rechts"><figcaption><p>Der Assistent sitzt auf der rechten Seite jeder Einstellungsseite. Die Schaltfläche zum Ein- und Ausblenden ist das Lampensymbol neben <strong>Einstellungen durchsuchen</strong> oben in der Navigation.</p></figcaption></figure>

* Das Panel merkt sich Ihre Wahl pro Benutzer.
* Auf einem breiten Bildschirm (ab 1280 Pixel) steht es neben der Seite, und Sie können seinen Rand ziehen, um die Breite zu ändern. Auf einem schmalen Bildschirm öffnet es sich als Überlagerung; **Esc** oder ein Klick außerhalb schließt es.
* **Neuer Chat** (das Sprechblasensymbol in der Kopfzeile) leert die Unterhaltung. Die Unterhaltung übersteht ein Neuladen der Seite, aber kein geschlossenes Browser-Tab.

## Die erste Frage stellen

1. Öffnen Sie **Einstellungen** und gehen Sie in den Bereich, für den Sie Hilfe brauchen. Ist das Panel ausgeblendet, wählen Sie die Lampen-Schaltfläche.
2. Klicken Sie auf eine der drei vorgeschlagenen Fragen für die aktuelle Seite oder schreiben Sie Ihre eigene Frage und drücken Sie **Enter**. Zum Beispiel: „Wo kann ich die Validierungsregeln für Rechnungen ändern?“
3. Lesen Sie die Antwort. Mit **Open setting** springen Sie zur Einstellung, über den Dokumentationslink erreichen Sie das vollständige Vorgehen.

Nennen Sie die Einstellung oder die Aufgabe, die Sie abschließen möchten. Hat eine Antwort keine brauchbare Quelle, formulieren Sie die Frage genauer oder suchen Sie direkt in der [DocBits-Dokumentation](https://docs.docbits.com/deutsch).

## Was der Assistent weiß

* **Ihre Konfiguration.** Er liest die Einstellungen Ihrer Organisation, um Fragen wie „Ist der E-Mail-Import für uns aktiv?“ zu beantworten. Er liest nicht den Inhalt Ihrer hochgeladenen Rechnungen oder anderer Geschäftsdokumente. Um diese zu durchsuchen, verwenden Sie die [Volltextsuche](../document-processing/module/fulltext-search.md).
* **Die öffentlichen Hilfeseiten.** Dokumentationslinks verweisen auf docs.docbits.com. Die Dokumentationssuche nutzt die **englischen** und **deutschen** Hilfeseiten; verwendet Ihre DocBits-Oberfläche eine andere Sprache, greift der Assistent auf englische Ergebnisse zurück, und die verlinkte Seite zeigt ihre eigene Sprache. Eine neu veröffentlichte Seite kann kurze Zeit brauchen, bis sie im Assistenten erscheint.

## Fehlerbehebung

| Problem | Ursache und Lösung |
|---|---|
| Im Einstellungsbereich gibt es keine Lampen-Schaltfläche | Der Schalter der Organisation ist aus. Ein Organisations-Administrator schaltet ihn unter **Unternehmensinformationen → Assistenten** ein. |
| Der Abschnitt **Assistenten** fehlt in den Unternehmensinformationen | Nur Organisations-Administratoren sehen ihn. |
| Das Panel meldet **Der Assistent wird gerade eingerichtet** | Die Funktion ist in Ihrer Umgebung noch nicht verfügbar. |
| Das Panel ist da, aber Antworten lauten _Nur für Administratoren verfügbar._ | Ihr Konto ist kein Organisations-Administrator. |

## Verwandte Seiten

* [Einstellungs-Assistent: Was der Chat kann](settings-assistant-chat.md)
* [Unternehmensinformationen](../global-settings/company-information/README.md)

**Warum fehlt die Glühbirne?** · [Verbindungen und Rechte](../../../practice/50-cases.md#set-4)
