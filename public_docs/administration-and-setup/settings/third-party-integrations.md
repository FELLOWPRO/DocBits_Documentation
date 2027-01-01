# Drittanbieter-Integrationen

Über **Drittanbieter-Integrationen** verbinden Sie DocBits mit externen Systemen wie Infor ION oder Vertex Tax. Nur Administratoren der Organisation können Verbindungen ändern.

Öffnen Sie **Einstellungen** und wählen Sie in der Seitenleiste unter **System & Administration** den Eintrag **Drittanbieter-Integrationen**. Jede Integration hat eine eigene Kachel. Über die Schaltfläche zum Hinzufügen sehen Sie, welche Verbindungen verfügbar sind und welche bereits bestehen.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-sidebar-de.png" alt="In der Seitenleiste ist Drittanbieter-Integrationen zwischen Integration &amp; SSO und Watchdog ausgewählt." width="242"><figcaption></figcaption></figure>

## Infor ION

Wählen Sie **Infor ION**. Über das Infor ION API Gateway kann DocBits ERP-Daten aus Infor M3, LN oder CSD lesen und Dokumente in Infor Document Management (IDM) suchen. Mit einem optionalen **Verbindungsnamen** wie `Infor PROD` machen Sie die Verbindung für Ihr Team erkennbar.

### Verbindungsart auswählen

Unter **How should DocBits connect to Infor?** legen Sie fest, wie sich DocBits bei Infor anmeldet.

| Verbindungsart | Voraussetzung | Anmeldung |
|---|---|---|
| **Infor APIs** | Infor API Gateway | Ein gemeinsames Dienstkonto für die Organisation |
| **Infor MCP servers** | Infor Velocity Suite | Jede Person meldet sich mit ihrem eigenen Infor-Konto an. |

Es ist immer nur eine Verbindungsart aktiv. Die Karte kennzeichnet die aktuell verwendete Variante. Erst mit **Speichern** wechseln Sie zur anderen Variante. Die bisherigen Einstellungen bleiben erhalten, sodass Sie zurückwechseln können.

### Infor APIs einrichten

1. Geben Sie bei Bedarf einen Namen ein.
2. Ziehen Sie die Datei `.ionapi` aus Infor ION API in den Bereich **Zugangsdaten** oder klicken Sie dort, um sie auszuwählen. DocBits akzeptiert nur Dateien mit dieser Endung und überträgt die Datei an den Server. Den Inhalt zeigt DocBits anschließend nicht an. Sie können die Datei später ersetzen oder entfernen.
3. Aktivieren Sie unter **Infor systems** die benötigten Systeme.
   * **Infor LN** liefert Bestellungen, Wareneingänge, Artikel und Geschäftspartner.
   * **Infor M3** liefert Bestellungen, Lieferungen, Artikel und Lieferanten.
   * **Infor Document Management (IDM)** ermöglicht die Suche nach Dokumentdetails und funktioniert mit beiden Systemen.
4. Tragen Sie für die aktivierten Systeme die Firma und gegebenenfalls die Division ein. Für CSD darf die Firmenkennung höchstens acht Buchstaben oder Ziffern enthalten. Wenn Sie ein Feld leeren und speichern, wird der bisherige Wert entfernt.
5. Klicken Sie auf **Speichern** und dann auf **Verbindung testen**. Der Test verwendet die zuletzt gespeicherten Angaben.

Bestehende Verbindungen zu Infor CSD (CloudSuite Distribution, früher SX.e) bleiben erhalten. Für CSD können Sie derzeit keine einzelnen APIs aktivieren.

Im **Verbindungsstatus** sehen Sie, ob die Verbindung eingerichtet, getestet oder fehlerhaft ist. Die Karte zeigt außerdem Mandant, Host, letzten Test und Verschlüsselungsstatus. Fehlt auf dem Server der Schlüssel, speichert DocBits die Zugangsdaten unverschlüsselt. Sobald ein Schlüssel verfügbar ist, verschlüsselt DocBits sie beim nächsten Speichern.

### Lesezugriff für einzelne APIs festlegen

Wenn Sie unter **Infor systems** ein System ein- oder ausschalten, klicken Sie auf **Speichern**, um die Liste **Verfügbare APIs** zu aktualisieren. Anfangs sind alle APIs ausgeschaltet. Aktivieren Sie nur die APIs, die Ihre Organisation braucht. Die Risikostufen helfen bei der Auswahl. Ein hohes Risiko weist auf sensible Daten wie Preise oder Zahlungen hin.

**Jeder API-Schalter wirkt sofort.** Sie müssen die Änderung nicht noch einmal speichern. DocBits liest die freigegebenen Daten über das Dienstkonto der Verbindung. Organisationsadministratoren können sie über die MCP-Schnittstelle von DocBits abrufen. Der Zugriff ist auf das Lesen beschränkt.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-apis-de.png" alt="Verfügbare APIs für Infor M3 und Infor IDM mit Hinweis zum sofortigen Speichern und den drei Risikostufen" width="800"><figcaption></figcaption></figure>

### Infor MCP-Server einrichten

Wählen Sie **Infor MCP servers** und aktivieren Sie die Server, die Ihr Infor-Mandant anbietet.

* **Infor LN** liefert Bestellungen, Artikel und Geschäftspartner.
* **Infor M3** liefert M3-Daten. Aktivieren Sie dafür die benötigten Werkzeuge in Infor.
* **Infor IDM** ermöglicht die Dokumentensuche.

Klicken Sie auf **Speichern**. Jede Person meldet sich mit dem eigenen Infor-Konto an. Eine Datei mit der Endung `.ionapi` ist dafür nicht erforderlich.

### Verbindung löschen

**Löschen** entfernt die gespeicherten Zugangsdaten und Einstellungen der Infor APIs. Um diese Verbindung wieder zu nutzen, müssen Sie sie neu einrichten. Wenn Ihre Organisation die Infor MCP-Server verwendet, bleiben diese aktiv.

## Vertex Tax

Öffnen Sie **Einstellungen** → **Drittanbieter-Integrationen** → **Vertex Tax**. Die weiteren Schritte finden Sie unter [Vertex Tax prüfen](global-settings/document-types/more-settings/vertex-tax-verification.md).
