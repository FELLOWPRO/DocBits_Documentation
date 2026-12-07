# Benachrichtigungsrouting

<figure><img src="../../../../.gitbook/assets/einvoice-notification-routing-de.png" alt="Benachrichtigungs-Routen"><figcaption><p>Zuordnung von Validierungs-Findings zu Agenten</p></figcaption></figure>

Wenn eine eingehende E-Rechnung die Validierung nicht besteht, kann DocBits den Lieferanten über das Problem benachrichtigen. Mit dem **Benachrichtigungsrouting** legen Sie fest, welcher Benachrichtigungs-Agent (ein KI-Workforce-Agent, der die Nachricht vorbereitet) welche Art von Finding bearbeitet, sodass zum Beispiel Bankdaten-Probleme und USt-ID-Probleme jeweils eine passende Nachricht erhalten.

Öffnen Sie die Seite unter **Settings** → **Document Processing** → **E-Documents** → **Notification Routing**. Sie wirkt nur, wenn **Validate incoming e-invoices** in den [E-Dokumente-Einstellungen](README.md) eingeschaltet ist.

Jedes blockierende Finding löst genau einen Agenten aus: denjenigen, dessen Finding-Code-Präfix am genauesten übereinstimmt (das längste passende Präfix). Ein Finding-Code, der zum Beispiel mit einem Präfix für deutsche Geschäftsregeln beginnt, wird von der Route für **Deutsche Geschäftsregeln** bearbeitet. Ein Finding, das zu keiner Route passt, geht an den Standard-Agenten für Lieferantenbenachrichtigungen.

## Benachrichtigungs-Routen

Legen Sie fest, wer welche Art von Rechnungsproblem bearbeitet. Alles, was nicht aufgeführt ist, geht an den Standard-Agenten:

| Route | Abgedeckte Findings |
|-------|---------------------|
| **Kolumbianische Geschäftsregeln** | Findings zu kolumbianischen Geschäftsregeln. |
| **Deutsche Geschäftsregeln** | Findings zu deutschen Geschäftsregeln. |
| **IBAN-/Bankkonto-Prüfungen** | Findings zu Zahlungsdaten (IBAN-Prüfsumme, Länge, Land). |
| **USt-ID-Prüfungen** | Findings zum Format der USt-IdNr. |
| **Alles andere** | Der Standard-Rückfall für alles, was oben nicht zutrifft. |

Wählen Sie für jede Route den bearbeitenden Agenten aus dem Dropdown. Über **Erweitert (eigene Code-Regeln)** können Sie bei Bedarf nach einem exakten Finding-Code routen, wenn Sie eine feinere Steuerung brauchen als bei den Routen oben.

{% hint style="warning" %}
Prüfen Sie die Zuordnung, bevor Sie sie ändern: Verweist eine Route auf den falschen Agenten, erhalten Lieferanten eine Nachricht, die nicht zum Problem passt.
{% endhint %}

## Verfügbare Agenten

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-de.png" alt="Registry der verfügbaren Agenten"><figcaption><p>Schreibgeschützte Registry der KI-Workforce-Agenten</p></figcaption></figure>

Der Abschnitt **Verfügbare Agenten** ist eine schreibgeschützte Registry der mit Ihrer Installation ausgelieferten KI-Workforce-Agenten, zum Beispiel:

| Agent | Zweck |
|-------|-------|
| **Standard-Lieferantenbenachrichtigung** | Allgemeine Lieferanten-E-Mail; der Auffang-Agent, wenn kein spezifischerer Agent passt. |
| **Banking Bot** | Spezialisierte Vorlage für Zahlungsdaten-Findings (IBAN/BIC-Korrekturen). |
| **Tax Bot** | Lieferantenbenachrichtigung speziell für USt-/Steuer-ID. |
| **Compliance Bot** | Benachrichtigungs-Agent für Compliance-Findings. |

Jeder Agent zeigt außerdem die Finding-Code-Präfixe, die er standardmäßig bearbeitet.
