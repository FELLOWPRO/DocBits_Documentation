# Genehmigungsstempel

Der Genehmigungsstempel kennzeichnet ein Dokument als genehmigt. Ist die Option eingeschaltet und genehmigt ein Prüfer ein Dokument, setzt DocBits einen Stempel auf die Dokumentseite, der den Namen des Genehmigers sowie Datum und Uhrzeit der Genehmigung zeigt. Wer das Dokument oder das von Ihrem Workflow erzeugte Dokument-PDF öffnet, sieht, wer es wann freigegeben hat, ohne den Genehmigungsverlauf zu öffnen.

Der Stempel wird einmal je Dokument angebracht: Trägt das Dokument bereits einen Genehmigungsstempel, fügt eine weitere Genehmigung keinen zweiten hinzu. Er ist eine optionale Ergänzung des [Genehmigungsworkflows](README.md) und getrennt von **Zweite Genehmigung** und [Genehmigungsverlauf](approval-history.md); das Einschalten des einen schaltet die anderen nicht ein.

## Den Stempel einschalten

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Wählen Sie auf der Karte des Dokumenttyps, zum Beispiel **Rechnung**, das **Zahnrad-Symbol**, um **Weitere Einstellungen** zu öffnen.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-86-document-type-card-de-20261031.png" alt="Karte des Dokumenttyps Rechnung mit dem Zahnrad-Symbol, das Weitere Einstellungen öffnet"><figcaption><p>Das Zahnrad-Symbol auf der Dokumenttyp-Karte öffnet Weitere Einstellungen.</p></figcaption></figure>

3. Klappen Sie **Genehmigung & Ablehnung** auf und schalten Sie **Genehmigungsstempel** ein. Der Schalter steht neben **Erste Genehmigung**, **Zweite Genehmigung** und **Genehmigungsverlauf**. Die Einstellung wird gespeichert, sobald Sie den Schalter umlegen, und gilt nur für diesen Dokumenttyp.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-86-approval-stamp-panel-de-20261031.png" alt="Karte Genehmigung und Ablehnung mit dem Schalter Genehmigungsstempel neben den übrigen Genehmigungsoptionen"><figcaption><p>Die Karte Genehmigung &#x26; Ablehnung. Der Genehmigungsstempel ist hier ausgeschaltet.</p></figcaption></figure>

Der Stempel wird gesetzt, wenn ein Dokument genehmigt wird; er erscheint daher nur bei Dokumenten, die einen Genehmigungsschritt durchlaufen.

## Was Sie prüfen sollten

* Genehmigen Sie ein Testdokument dieses Typs mit einem berechtigten Konto, öffnen Sie es erneut und prüfen Sie, ob der Stempel den erwarteten Namen und das erwartete Datum zeigt.
* Lädt oder exportiert Ihr Prozess das Dokument als PDF, prüfen Sie auch diese Datei, denn das PDF, das Ihr Workflow verwendet, entscheidet, ob der Stempel dort sichtbar ist.
* Fehlt der Stempel, prüfen Sie den Dokumenttyp, den Genehmigungsstatus des Dokuments und den Schalter.

{% hint style="info" %}
Der Stempel enthält den Namen des genehmigenden Benutzers. Berücksichtigen Sie das, bevor Sie genehmigte Dokumente an externe Parteien weitergeben.
{% endhint %}
