# Gruppen und Berechtigungen

Gruppen und Berechtigungen legen fest, was Benutzer in DocBits tun dürfen und welche Dokumente sie sehen dürfen. Sie fassen Benutzer in **Gruppen** zusammen (zum Beispiel ACCOUNTS_PAYABLE oder PROCUREMENT) und geben jeder Gruppe eigene Rechte je Dokumenttyp und Feld. Ein Benutzer erbt die Rechte aller Gruppen, denen er angehört; gewähren mehrere Gruppen unterschiedliche Stufen für dieselbe Aktion, gilt die höchste. Organisationsadministratoren werden durch Gruppen nie eingeschränkt.

Typischer Einsatz: Das Team Kreditorenbuchhaltung soll Rechnungen sehen und bearbeiten, aber nicht löschen, und das Einkaufsteam soll nur Bestellungen sehen. Sie legen je Team eine Gruppe an, fügen die Benutzer hinzu und setzen die Berechtigungen einmal, statt jede Person einzeln zu konfigurieren.

Sie öffnen die Seite unter **Einstellungen → Organisation & Zugriff → Gruppen und Berechtigungen**.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits-Anleitung zu Gruppen und Berechtigungen: Benutzerrollen und Zugriffsrechte festlegen und den Arbeitsbereich absichern
{% endembed %}

<figure><img src="../../../../../.gitbook/assets/groups_and_permissions-de.png" alt="Seite Gruppen und Berechtigungen mit dem Gruppennavigator links und den Details der ausgewählten Gruppe rechts"><figcaption><p>Der Gruppennavigator (links) und die Details der ausgewählten Gruppe (rechts). Namen und Beschreibungen sind ausgeblendet.</p></figcaption></figure>

## Das System ein- oder ausschalten

Der Schalter **Aktivieren/Deaktivieren von Gruppen und Berechtigungen** oben auf der Seite schaltet das gesamte gruppenbasierte System ein oder aus. Der Schalter speichert sofort; es gibt keine Schaltfläche **Speichern**. Solange er ausgeschaltet ist, wird die Gruppenliste nicht angezeigt, die Gruppeneinstellungen bleiben gespeichert, werden aber nicht angewendet, und alle Benutzer haben vollen Zugriff. Was sich ändert und welche Risiken das Ausschalten birgt, beschreibt [Berechtigungen aktivieren](activating-permissions.md).

## Der Gruppennavigator

Die Seite besteht aus zwei Bereichen. Der linke Bereich ist der Gruppennavigator:

| Element | Beschreibung |
|---------|-------------|
| **Gruppe suchen** | Filtert die Gruppenliste während der Eingabe nach Name und Beschreibung. |
| **+ Neu** | Legt eine neue Gruppe an. Siehe [Gruppe anlegen oder bearbeiten](#gruppe-anlegen-oder-bearbeiten). |
| **Gruppeneintrag** | Wählt die Gruppe aus und öffnet ihre Details im rechten Bereich. Solange keine Gruppe ausgewählt ist, zeigt der rechte Bereich *Wählen Sie eine Gruppe aus, um Details anzuzeigen.* |

Jeder Gruppeneintrag hat ein Menü **⋮** (weitere Aktionen). Der Detailbereich rechts bietet dieselben Aktionen als Symbolschaltflächen (Bearbeiten, Zugriffskontrolle verwalten, Löschen) sowie eine Schaltfläche zum Schließen.

| Aktion | Beschreibung |
|--------|-------------|
| **Bearbeiten** | Name und Beschreibung der Gruppe ändern. |
| **Zugriffskontrolle verwalten** | Öffnet die Berechtigungsmatrix der Gruppe, in der Berechtigungen je Dokumenttyp und Feld festgelegt werden. Siehe [Zugriffskontrolle](access-control.md). |
| **Löschen** | Entfernt die Gruppe nach einer Bestätigung. |

## Gruppe anlegen oder bearbeiten

1. Klicken Sie im Gruppennavigator auf **+ Neu**. Um eine vorhandene Gruppe zu ändern, öffnen Sie ihr Menü **⋮** und wählen **Bearbeiten**.
2. Geben Sie einen **Namen der Gruppe** (erforderlich, bis zu 80 Zeichen) und optional eine **Beschreibung** ein. Der Name darf nur Buchstaben, Ziffern und Unterstriche enthalten; Leerzeichen und Sonderzeichen sind nicht erlaubt, verwenden Sie also einen Namen wie ACCOUNTS_PAYABLE.
3. Klicken Sie auf **Speichern**. Die neue Gruppe erscheint im Navigator.
4. Wählen Sie die Gruppe aus und fügen Sie ihre Benutzer in der Karte **Gruppenmitglieder** hinzu: Wählen Sie **Benutzer hinzufügen**, wählen Sie den Benutzer und klicken Sie auf **Speichern**. Die Option **Aus anderen Gruppen entfernen** nimmt den Benutzer gleichzeitig aus allen anderen Gruppen heraus; lassen Sie sie ausgeschaltet (Standard), wenn der Benutzer seine anderen Gruppen behalten soll. Die Mitgliederliste hat eine eigene Suche. Um ein Mitglied zu entfernen, verwenden Sie die Löschaktion in der Zeile des Mitglieds; sie wirkt sofort.
5. Öffnen Sie **⋮ → Zugriffskontrolle verwalten** und legen Sie fest, was die Gruppe je Dokumenttyp und Feld tun darf (siehe [Zugriffskontrolle](access-control.md)).

<figure><img src="../../../../../.gitbook/assets/group-create-dialog-error-20261207-de.png" alt="Dialog Neue Gruppe erstellen mit einem Gruppennamen mit Leerzeichen und Ausrufezeichen und der Meldung Leerzeichen und Sonderzeichen sind nicht erlaubt"><figcaption><p>Der Gruppenname akzeptiert nur Buchstaben, Ziffern und Unterstriche. Alles andere wird mit einer Meldung abgelehnt.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/group-add-user-dialog-20261207-de.png" alt="Dialog Benutzer hinzufügen für eine Gruppe mit dem Feld Benutzer auswählen und der Option Aus anderen Gruppen entfernen"><figcaption><p>Einen Benutzer zu einer Gruppe hinzufügen. Die Option **Aus anderen Gruppen entfernen** steht standardmäßig auf **Nein**.</p></figcaption></figure>

Wenn ein Benutzer ein Dokument oder eine Aktion nicht sehen kann, obwohl er es sollte, siehe [Fehlerbehebung](troubleshooting.md).

## Zugriff auf Menü-Reiter

Administratoren sehen im Detailbereich einer Gruppe einen Abschnitt **Menü-Reiter**. Er legt für diese Gruppe fest, welche Menü-Reiter die Mitglieder der Gruppe sehen dürfen:

* Aktivieren Sie einen Reiter, um ihn dieser Gruppe zu erteilen.
* Deaktivieren Sie einen Reiter, um ihn dieser Gruppe zu entziehen.
* Jeder Klick wird sofort gespeichert; eine kurze Meldung bestätigt es.

Jede Gruppe wird für sich konfiguriert, sodass zwei Gruppen unterschiedliche Menü-Reiter sehen können. Die Liste enthält nur Reiter, die ein Administrator an eine Gruppe vergeben darf, derzeit das **Analyse-Dashboard**.

{% hint style="info" %}
**Leer = nur Organisationsadministratoren.** Ist für eine Gruppe kein Reiter aktiviert, sehen die Mitglieder dieser Gruppe keinen der geschützten Reiter; nur Organisationsadministratoren behalten den Zugriff darauf.
{% endhint %}
