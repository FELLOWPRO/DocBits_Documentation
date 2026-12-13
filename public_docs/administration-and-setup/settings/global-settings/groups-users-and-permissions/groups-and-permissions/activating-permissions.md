# Berechtigungen aktivieren

Das gruppenbasierte Berechtigungssystem wird mit einem einzigen Schalter, **Aktivieren/Deaktivieren von Gruppen und Berechtigungen**, oben unter **Einstellungen → Organisation & Zugriff → Gruppen und Berechtigungen** ein- oder ausgeschaltet. Der Schalter wirkt auf alle Benutzer der Organisation gleichzeitig und wird sofort gespeichert; ändern Sie ihn daher bewusst.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits-Anleitung zu Gruppen und Berechtigungen: Benutzerrollen und Zugriffsrechte festlegen und den Arbeitsbereich absichern
{% endembed %}

| | Eingeschaltet | Ausgeschaltet |
|---|---|---|
| Gruppenliste auf der Seite | Wird angezeigt; Sie können Gruppen anlegen und Berechtigungen setzen | Wird nicht angezeigt |
| Zugriff der Benutzer | Benutzer ohne Administratorrechte erhalten nur, was ihre Gruppen erlauben; gehört ein Benutzer mehreren Gruppen an, gilt je Aktion die höchste Berechtigung | Gruppenberechtigungen werden nicht angewendet; alle Benutzer haben vollen Zugriff |
| Organisationsadministratoren | Nie eingeschränkt | Nie eingeschränkt |

## Das Berechtigungssystem einschalten

<figure><img src="../../../../../.gitbook/assets/s50-image-173-de.png" alt="Deutscher Schalter zum Aktivieren oder Deaktivieren von Gruppen und Berechtigungen. Im Beispiel ist er eingeschaltet."><figcaption><p>Deutscher Schalter zum Aktivieren oder Deaktivieren von Gruppen und Berechtigungen. Im Beispiel ist er eingeschaltet.</p></figcaption></figure>

* Ist das Berechtigungssystem eingeschaltet, werden die Zugriffsberechtigungen von Benutzern und Gruppen angewendet.
* Benutzer erhalten nur Zugriff auf das, was die Berechtigungen ihrer Gruppen ausdrücklich erlauben.
* Administratoren verwalten die Berechtigungen je Gruppe und stellen sicher, dass nur autorisierte Personen die Daten ansehen oder bearbeiten können.

<figure><img src="../../../../../.gitbook/assets/s50-image-176-de.png" alt="Zugriffskontrolle einer Gruppe mit deutschen Spaltenüberschriften. Die Produktwerte Owner, Everyone und No Access bleiben englisch."><figcaption><p>Zugriffskontrolle einer Gruppe mit deutschen Spaltenüberschriften. Die Produktwerte Owner, Everyone und No Access bleiben englisch.</p></figcaption></figure>

{% hint style="warning" %}
Bevor Sie das System in einer produktiven Organisation einschalten, richten Sie zuerst die Gruppen und ihre Berechtigungen ein und testen Sie sie mit einem Testbenutzer ohne Administratorrechte. Ein Dokumenttyp, den keine Gruppe aktiviert hat, steht Benutzern ohne Administratorrechte nicht zur Verfügung. Ein Benutzer, der keiner Gruppe angehört, ist im Dashboard auf die von ihm hochgeladenen oder ihm zugewiesenen Dokumente beschränkt; prüfen Sie daher, ob jeder Benutzer in der richtigen Gruppe ist.
{% endhint %}

## Benutzer auf eigene oder zugewiesene Dokumente beschränken

Dafür gibt es keinen eigenen Schalter. Setzen Sie in der [Zugriffskontrolle](access-control.md) der Gruppe den Bereich einer Aktion wie **Liste** oder **View** auf **Owner**, **Assignee** oder **Owner & Assignee**. Die Mitglieder sehen oder bearbeiten dann nur Dokumente, die sie hochgeladen haben oder die ihnen oder einer ihrer Gruppen zugewiesen sind. Dokumente, die niemandem zugewiesen sind, sind für solche Mitglieder unsichtbar; prüfen Sie daher Ihren Zuweisungsprozess, bevor Sie diese Bereiche verwenden.

## Das Berechtigungssystem ausschalten

* Ist das Berechtigungssystem ausgeschaltet, bleiben die Gruppeneinstellungen gespeichert, werden aber nicht angewendet, und alle Benutzer haben vollen Zugriff.
* Das kann nützlich sein, wenn vorübergehend eine offene Zusammenarbeit erforderlich ist.
* Das Risiko von Datenlecks oder unbefugtem Zugriff steigt, weil Benutzer möglicherweise vertrauliche Informationen öffnen können, für die sie nicht berechtigt sind.

Das Ein- oder Ausschalten des Berechtigungssystems ist eine wichtige Entscheidung, die sich nach Ihren Sicherheitsanforderungen und der Arbeitsweise Ihrer Organisation richtet. Wo Datenschutz und Zugriffskontrolle entscheidend sind, lassen Sie das System eingeschaltet. Schalten Sie es nur vorübergehend und mit Vorsicht aus.

## Verwandte Seiten

* [Zugriffskontrolle](access-control.md) für die Berechtigungsmatrix.
* [Fehlerbehebung](troubleshooting.md), wenn Benutzer Dokumente oder Aktionen nicht sehen.

**Wie aktiviere ich Gruppenrechte?** · [Betrieb und Übergabe](../../../../../practice/50-cases.md#set-9)
