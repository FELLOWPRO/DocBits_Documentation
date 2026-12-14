# Administration

Unter Einstellungen, Organisation, Funktionen sehen Sie den Status jeder Funktion. **An:** Die Organisation erlaubt die Funktion. **Aus:** Die Funktion wird angeboten, ist aber ausgeschaltet; prüfen Sie die Voraussetzungen, danach kann ein Administrator sie einschalten. **Noch nicht verfügbar:** Die Funktion wird in Ihrer Umgebung derzeit nicht angeboten und lässt sich nicht einschalten. [Multi-Agenten im Einsatz](multi-agent.md)

Diese Seite richtet sich an Administratoren. Sie listet alles auf, was Sie für Company Brain einrichten, und wo Sie es finden. Mitglieder ohne Administratorrechte nutzen den Chat, die Wissensbasen und die Agenten, die Sie bereitstellen.

## Company Brain einschalten

1. Öffnen Sie **Einstellungen** → **Module** → **Dokumentenintegration**.
2. Suchen Sie die Karte **Company Brain** und schalten Sie sie ein.

Danach erscheint der Eintrag **Company Brain** im linken Menü. Öffnen Sie über die Schaltfläche auf der Karte die Einstellungen. Unter „Organisation“ finden Sie die Funktionen für Ihre Organisation, etwa Gedächtnis und Wissensgraph.

## Der Reiter Organisation

Alles Weitere, was Sie für die ganze Organisation festlegen, finden Sie unter **Company Brain** → **Einstellungen** → **Organisation**. Nur Administratoren sehen diesen Reiter. Daneben enthält **Meine Einstellungen** Ihre persönlichen Einstellungen. Siehe [Freigaben und Zugriffsstufen](approvals.md).

Der Reiter hat drei Teile: Modelleinstellungen, **Branchenvorlagen** und **Funktionen**.

### Modelleinstellungen

Die Liste zeigt die Modelle Ihrer Organisation nach Typ: Chat, Embedding, ReRank und Vision. Die Standardmodelle von DocBits sind **DocBits Fast**, **DocBits Vision**, **DocBits Embedding** und **DocBits Reranker**. Ein eigenes Modell fügen Sie über die Schaltfläche zum Hinzufügen eines Modells hinzu. Ein eigenes Modell gilt für die ganze Organisation einschließlich aller Unterorganisationen. Jedes Mitglied kann es nutzen, und niemand kann den Schlüssel lesen. Fragen und Dokumentinhalte gehen an den Anbieter dieses Modells.

### Branchenvorlagen

Neun Karten, eine je Branche. **Einschalten** legt für Ihre ganze Organisation drei Wissensbasen und drei Agenten an. **Ausschalten** entfernt die Agenten wieder. Wissensbasen und Dokumente bleiben. Siehe [Branchenvorlagen](industry-templates/README.md).

<figure><img src="../../.gitbook/assets/cb-templates-de.png" alt="Bereich Branchenvorlagen mit den Karten Bau, Chemie, Elektro, Handel, Lebensmittel, Life Sciences, Maschinenbau, Recht und Verträge und Transport, jeweils mit dem Hinweis 3 Agenten und 3 Wissensbasen und einer Schaltfläche Einschalten"><figcaption><p>Die neun Branchenvorlagen. Die Karten ausgeschalteter Vorlagen bieten Einschalten an.</p></figcaption></figure>

### Funktionen

Manche Funktionen senden Daten aus DocBits heraus oder laufen außerhalb Ihrer Organisation. Jede ist ausgeschaltet, bis Sie sie einschalten, und die Einstellung gilt für die ganze Organisation einschließlich aller Unterorganisationen. Die Funktionen stellen Sie nur hier ein, nicht in den Moduleinstellungen.

<figure><img src="../../.gitbook/assets/cb-functions-de.png" alt="Bereich Funktionen mit Schaltern für Websuche, Websuche ohne Rückfrage, Import von Webadressen, Datenquellen und weitere Funktionen"><figcaption><p>Die Funktionen von Company Brain. Jeder Schalter gilt für die ganze Organisation.</p></figcaption></figure>

| Funktion | Was sie tut |
| --- | --- |
| **Websuche** | Der Assistent darf im Internet suchen. Die Suchanfragen verlassen DocBits. Siehe [Websuche aktivieren und steuern](web-search-admin.md). |
| **Websuche ohne Rückfrage** | Ein Suchtext, der aus der Frage selbst stammt, wird ohne Rückfrage gesendet. Setzt voraus, dass die Websuche an ist. |
| **Import von Webadressen** | Seiten von Webadressen können in Wissensbasen übernommen werden. DocBits ruft diese Adressen im Internet ab. |
| **Datenquellen** | Externe Dienste als Quelle für Dokumente anbinden. Dabei werden Daten mit diesen Diensten ausgetauscht. |
| **Code-Umgebung** | Der Assistent führt Programmcode in einer abgeschotteten Umgebung aus und kann damit Dateien erstellen. |
| **Skills** | Zusätzliche Fähigkeiten für den Assistenten installieren und ausführen. Sie stammen aus externen Quellen. Setzt die Code-Umgebung voraus. |
| **Lokaler Browser** | Der Assistent darf einen Browser auf einem verbundenen Computer steuern und dort Webseiten öffnen. |
| **Gedächtnis** | Der Assistent merkt sich Angaben zu Personen über Gespräche hinweg und speichert sie. |
| **Spracheingabe** | Gesprochene Eingaben werden an einen Sprachdienst gesendet und in Text umgewandelt. |
| **Eigene Modelle** | Eigene KI-Modelle mit eigenem Schlüssel nutzen. |
| **Kanäle** | Den Assistenten von außen erreichbar machen, zum Beispiel über Chat-Dienste. |
| **MCP-Dienste** | Externe Werkzeugdienste, die der Assistent aufrufen darf. Fragen und Daten werden an diese Dienste gesendet. |
| **Bilder und Dokumente mit Bildern** | Bilder aus Fragen und Dokumenten werden zur Beschreibung an den KI-Dienst der Plattform gesendet. Fotos können Personen zeigen. |
| **Wissensgraph** | Entitäten und Beziehungen werden mit dem KI-Modell aus Dokumenten gewonnen und mit der Wissensbasis gespeichert. Nötig für Vertragsparteien und Graph-Fragen. Siehe [Wissensgraph](knowledge-graph.md). |
| **Automatischer Import von DocBits-Dokumenten** | Dokumente der gewählten Arten werden in eine Wissensbasis kopiert, wenn sie den gewählten Status erreichen. Wird ein Dokument in DocBits gelöscht, entfällt die Kopie. |
| **Rechnungs-Durchlaufzeiten** | Der Assistent kann nachschlagen, wohin die Tage einer Rechnung gingen. Siehe [Rechnungs-Durchlaufzeiten einrichten](invoice-processing-times-setup.md). |
| **Mengeneinheiten-Abgleich** | Der Assistent vergleicht Rechnung, Bestellung, Wareneingang und Frachtbrief Zeile für Zeile. Nur lesend. Siehe [Mengeneinheiten-Abgleich einrichten](uom-reconcile-setup.md). |
| **Lieferketten-Untersuchungen** | Fünf Untersuchungswerkzeuge für Bestelländerungen, Wareneingang, Fälligkeiten, Abgleich und Lieferantenqualität. Nur Untersuchung, keine Buchungen. |

Bei manchen Schaltern steht **Noch nicht verfügbar.** Diese Funktion wird in Ihrer Umgebung nicht angeboten. Selbst angelegte Modelle sind nur nutzbar, solange **Eigene Modelle** auf **An** steht. Wir sagen Websuche, Kanäle, Code-Umgebung, Datenquellen oder einen bestimmten Kanal oder Anschluss für Ihre Umgebung nicht zu; maßgeblich ist, was unter Funktionen angezeigt wird. In unserer Entwicklungsumgebung zeigte **Eigene Modelle** zuletzt **An**, während **Websuche**, **Kanäle**, **Code-Umgebung** und **Datenquellen** **Noch nicht verfügbar.** zeigten.

<!-- Beleg: Oberfläche dev (Company Brain, Settings, Organisation, Functions), Stand 14.12.2026 (Ticket CORE-7990). Eigene Modelle An; Websuche, Kanäle, Code-Umgebung und Datenquellen Noch nicht verfügbar. Nicht als Zusage für andere Umgebungen formuliert. -->

## Unterorganisationen

Eine Wissensbasis gehört zu einer Unterorganisation. So bleiben Dokumente und Antworten zwischen den Einheiten einer Organisation getrennt.

* In der übergeordneten Organisation können Sie lesen und zuordnen, aber nichts anlegen oder hochladen. Legen Sie Wissensbasen an und laden Sie Dokumente in einer Unterorganisation hoch.
* Wissensbasen ohne Unterorganisation sind mit **Organisationsweit** gekennzeichnet und in der Ansicht einer Unterorganisation schreibgeschützt. Das Banner „organisationsweite Wissensbasen ohne Unterorganisation – in dieser Ansicht schreibgeschützt“ hat die Schaltfläche **Zuordnen**. Eine Karte bietet **Einer Sub-Organisation zuweisen** an.
* Agenten und Automatisierungen folgen derselben Zuordnung. Ein Mitglied sieht die Wissensbasen, Agenten und Automatisierungen der Unterorganisation, in der es arbeitet.
* Funktionen und Vorlagen gelten für die ganze Organisation einschließlich jeder Unterorganisation.

## Rollen

* **Administrator:** schaltet das Modul, die Branchenvorlagen und die Funktionen ein und aus und legt die Obergrenze der Zugriffsstufe fest.
* **Contributor (Standardrolle für Mitglieder):** lädt hoch, bearbeitet und löscht eigene Wissensbasen und legt neue an.
* **Viewer:** liest und fragt. Hochladen, Bearbeiten, Löschen, Anlegen und Herunterladen sind gesperrt.

## Checkliste für den Start

1. Schalten Sie **Company Brain** unter **Einstellungen** → **Module** → **Dokumentenintegration** ein.
2. Öffnen Sie **Company Brain** → **Einstellungen** → **Organisation** und schalten Sie die Vorlage Ihrer Branche ein.
3. Entscheiden Sie, welche Funktionen Sie brauchen. Lassen Sie den Rest aus.
4. Prüfen Sie die **Höchste Zugriffsstufe** unter **Meine Einstellungen** → **Assistent**.
5. Legen Sie eine Unterorganisation an oder wählen Sie eine, und laden Sie die ersten Dokumente hoch.
6. Stellen Sie drei Fragen, deren Antwort Sie kennen, und eine zu etwas, das nicht in den Dokumenten steht.
