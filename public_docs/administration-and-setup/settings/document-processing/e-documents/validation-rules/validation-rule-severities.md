# Regel-Schweregrade

> Einzelne Produkttexte können in dieser Version noch Englisch oder sprachlich fehlerhaft sein. Die Anleitung erklärt die Bedeutung; die Screenshots zeigen die unveränderte Oberfläche.

Jede Validierungsregel hat einen Schweregrad. Sie können den Schweregrad jeder Regel für Ihre Organisation ändern. Diese Seite gehört zur [E-Rechnungs-Prüfung](./). Nur Organisationsadministratoren können die Schweregrade ändern.

<figure><img src="../../../../../.gitbook/assets/einvoice-rule-table-de.png" alt="Regeltabelle mit den tatsächlichen Beschriftungen der Oberfläche. Einzelne Produkttexte können in dieser Version noch Englisch oder sprachlich fehlerhaft sein. Die Anleitung erklärt die Bedeutung; die Screenshots zeigen die unveränderte Oberfläche."><figcaption><p>Regeltabelle mit den tatsächlichen Beschriftungen der Oberfläche. Einzelne Produkttexte können in dieser Version noch Englisch oder sprachlich fehlerhaft sein. Die Anleitung erklärt die Bedeutung; die Screenshots zeigen die unveränderte Oberfläche.</p></figcaption></figure>

Die Regeltabelle listet jede Validierungsregel auf. Filtern Sie nach **Layer** (der Prüfgruppe, zu der eine Regel gehört), **Profile** (dem E-Rechnungs-Profil) oder **Version** oder suchen Sie nach Code oder Feld. Für jede Regel können Sie den **Severity** über das Dropdown überschreiben, um ihn an die Richtlinien Ihrer Organisation anzupassen. Wenn Sie zum Beispiel eine Regel von `ERROR` auf `WARNING` herabstufen, stoppt ein Finding dieser Regel das Dokument nicht mehr; es erscheint nur noch im Prüfbericht.

Die Bedeutung von **FATAL**, **ERROR**, **WARNING** und **INFO** ist unter [Validierungs-Setup und akzeptierte Versionen](validation-setup.md#schweregrade) erklärt. Ein geänderter Schweregrad erscheint außerdem im [Prüfbericht](validation-report.md) in der Spalte **Your organisation**.

{% hint style="warning" %}
Stufen Sie eine Regel nur herab, wenn Sie sicher sind, dass das Finding für Ihren Prozess harmlos ist. Die Regeln stammen aus den offiziellen Standards. Wenn Sie den Schweregrad einer Regel senken, werden Rechnungen akzeptiert, die gegen den Standard verstoßen; das kann relevant sein, wenn die Rechnung rechtlich gültig sein muss, zum Beispiel für steuerliche Zwecke.
{% endhint %}

Die Schweregrade, die die Standards definieren, sind die Standardwerte. Die Überschreibungen, die Sie setzen, gelten nur für Ihre Organisation, und jede Änderung wird im [Änderungsprotokoll](validation-change-log.md) festgehalten.
