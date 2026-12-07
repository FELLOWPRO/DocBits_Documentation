# Modelle und Labels

### Überblick

Die Einstellung **Models & Labels** schaltet den Bereich **AI Models** in DocBits frei. Wenn sie aktiviert ist, erscheint auf der Einstellungsseite **Classify & Extract** ein zusätzlicher Reiter **AI Models**, auf dem Sie die benutzerdefinierten KI-Modelle verwalten, die zum Erkennen und Extrahieren von Daten aus Ihren Dokumenten verwendet werden.

Ein **Modell** ist hier ein benutzerdefiniertes KI-Modell, das Ihre Organisation zusätzlich zu den integrierten Modellen verwendet, um Daten aus den eigenen Dokumenttypen zu erkennen und zu extrahieren. Weitere Extraktionseinstellungen finden Sie unter [Klassifizierung und Extraktion](../classification-and-extraction/README.md) und [KI-Modell](../classification-and-extraction/ai-model.md).

Diese Einstellung ist **standardmäßig deaktiviert**.

### Was bewirkt die Einstellung?

* **Aktiviert** — Auf der Seite Classify & Extract (Einstellungen → Dokumentenverarbeitung → Classify & Extract) wird ein Reiter **AI Models** angezeigt. Dort können Sie die benutzerdefinierten Modelle Ihrer Organisation einsehen und verwalten.
* **Deaktiviert** — Der Reiter AI Models ist ausgeblendet und die Verwaltung benutzerdefinierter Modelle ist nicht verfügbar.

{% hint style="info" %}
Diese Einstellung steuert den Zugang zur **Verwaltung benutzerdefinierter KI-Modelle**. Sie ist für Organisationen gedacht, die eigene Extraktionsmodelle trainieren oder pflegen.
{% endhint %}

### Verwendung

1. Gehen Sie zu **Einstellungen**.
2. Wählen Sie **Dokumentenverarbeitung**.
3. Wählen Sie **Modul** und öffnen Sie **Document Integration**.
4. Öffnen Sie den Abschnitt **Dokumenttyp**.
5. Finden Sie **Models & Labels** und schalten Sie den Schalter ein.
6. Der Reiter **AI Models** erscheint dann auf der Seite **Classify & Extract** (**Einstellungen → Dokumentenverarbeitung → Classify & Extract**), wo Sie Ihre benutzerdefinierten Modelle verwalten können.

Nur Administratoren können Moduleinstellungen ändern.

### Wann diese Funktion nutzen

* **Benutzerdefinierte KI-Modelle**: Wenn Ihre Organisation eigene trainierte Modelle für Klassifizierung oder Extraktion verwendet.
* **Fortgeschrittene Setups**: Wenn ein Team Modelle als Teil der Dokumentverarbeitung pflegt und optimiert.
* **Ausgeschaltet lassen** bei Standard-Setups, die nur die integrierten Modelle nutzen.
