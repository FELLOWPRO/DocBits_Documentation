# Unterorganisationen

Mit Unterorganisationen teilen Sie eine DocBits-Organisation in Teile auf, zum Beispiel nach Abteilung, Standort oder Geschäftsbereich, sodass Benutzer und Dokumente getrennt bleiben. Verwenden Sie sie für Mehrmandanten-Szenarien, in denen jede Einheit nur mit ihren eigenen Dokumenten arbeiten soll. Sie öffnen sie unter **Einstellungen → Organisation & Zugriff → Unter-Organisationen**. Die Seite steht nur Administratoren zur Verfügung.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/sub_organizations/v1/de.mp4" %}

<figure><img src="../../../../../.gitbook/assets/sub_organizations.png" alt="Liste der Unterorganisationen mit den Spalten Name, Beschreibung und Aktionen und der Schaltfläche Neu"><figcaption><p>Einstellungen → Organisation & Zugriff → Unter-Organisationen.</p></figcaption></figure>

## Unterorganisationen oder Gruppen?

| Verwenden Sie … | Wenn Sie … möchten |
|---|---|
| **Unterorganisationen** | Personen und Dokumente nach Unternehmenseinheit trennen. Ein Benutzer arbeitet jeweils in einer Unterorganisation und sieht die Dokumente dieser Einheit. |
| **[Gruppen und Berechtigungen](../groups-and-permissions/README.md)** | steuern, was Benutzer tun dürfen (anzeigen, bearbeiten, genehmigen, löschen) und auf welche Dokumente sie innerhalb der Organisation zugreifen dürfen. |

Beides lässt sich kombinieren. Legen Sie keine Unterorganisation an, nur um einzuschränken, was eine Rolle tun darf; verwenden Sie dafür eine Gruppe.

## Wichtigste Vorteile

* **Strukturierte Organisation**: Gruppieren Sie Benutzer und Dokumente nach Abteilung, Standort oder Geschäftsbereich.
* **Klare Zuordnung**: Ein Benutzer sieht die Dokumente der Unterorganisation, der er zugeordnet ist. Unterorganisationen tragen keine eigenen Rechte; was ein Benutzer tun darf, legen Sie mit [Gruppen und Berechtigungen](../groups-and-permissions/README.md) fest.

## Liste der Unterorganisationen

| Spalte | Beschreibung |
|--------|-------------|
| **Name** | Der Name der Unterorganisation. |
| **Beschreibung** | Eine kurze Beschreibung des Zwecks der Unterorganisation; bei leerem Feld wird „-“ angezeigt. |
| **Aktionen** | Zeilenmenü mit **Verwalten von Benutzern**, **Bearbeiten** und **Löschen**. |

<figure><img src="../../../../../.gitbook/assets/sub-organizations-row-menu-20261207-de.png" alt="Liste der Unterorganisationen mit geöffnetem Zeilenmenü Aktionen, das Verwalten von Benutzern, Bearbeiten und Löschen anbietet"><figcaption><p>Das Zeilenmenü **Aktionen** mit **Verwalten von Benutzern**, **Bearbeiten** und **Löschen**. Einige Namen und Beschreibungen sind Platzhalter.</p></figcaption></figure>

Verwenden Sie die Leiste **Suche Unterorganisation**, um Unterorganisationen nach Namen zu finden; die Liste filtert bereits während der Eingabe. Die Spalten lassen sich sortieren und per Ziehen neu anordnen; DocBits merkt sich Ihre Sortierung.

## Eine Unterorganisation erstellen

1. Klicken Sie oben rechts auf die Schaltfläche **+ Neu**.
2. Geben Sie den **Feld Namen** (den Namen der Unterorganisation, erforderlich) und optional eine **Beschreibung** ein.
3. Klicken Sie auf **Speichern**.

Regeln für den Namen:

* DocBits speichert den Namen in **Großbuchstaben**, egal was Sie eingeben („north“ wird zu NORTH).
* Das Formular akzeptiert Buchstaben, Ziffern, Unterstriche und Leerzeichen; andere Zeichen wie ein Bindestrich werden abgelehnt.
* Der Name muss innerhalb Ihrer Organisation eindeutig sein; andernfalls meldet DocBits, dass bereits eine andere Unterorganisation mit diesem Namen existiert.
* Der Name darf bis zu 80 Zeichen lang sein, die Beschreibung bis zu 255.

Das Anlegen einer Unterorganisation fügt nur Name und Beschreibung hinzu; Einstellungen oder Dokumente einer anderen Einheit werden nicht kopiert.

<figure><img src="../../../../../.gitbook/assets/s150-edit_user_in_sub_organization-de.png" alt="Dialog zum Anlegen einer Unterorganisation mit den Feldern Name und Beschreibung"><figcaption><p>Der Dialog zum Anlegen einer Unterorganisation.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/sub-organization-create-error-20261207-de.png" alt="Dialog Neue Unterorganisation anlegen mit einem Bindestrich im Namen und der Meldung Feld kann nur Zeichen enthalten"><figcaption><p>Ein Name mit einem nicht erlaubten Zeichen, hier ein Bindestrich, wird mit einer Meldung unter dem Feld abgelehnt.</p></figcaption></figure>

## Benutzer einer Unterorganisation verwalten

Wählen Sie im Menü **Aktionen** der Zeile **Verwalten von Benutzern**, um die Benutzer der Unterorganisation zu sehen. Der Dialog hat ein Suchfeld für den Benutzernamen und eine Schaltfläche **Benutzer hinzufügen**.

<figure><img src="../../../../../.gitbook/assets/manage_users_in_sub_organization-20261207.png" alt="Liste der Benutzer einer Unterorganisation"><figcaption><p>Die Benutzer einer Unterorganisation.</p></figcaption></figure>

Um einen Benutzer hinzuzufügen, wählen Sie ihn im Dialog **Benutzer hinzufügen** aus. Die Option **Aus anderen Unterorganisationen entfernen** legt fest, ob der Benutzer gleichzeitig aus seinen anderen Unterorganisationen herausgenommen wird; lassen Sie sie ausgeschaltet, wenn der Benutzer in mehreren Einheiten arbeiten soll.

<figure><img src="../../../../../.gitbook/assets/sub-organization-add-user-20261207-de.png" alt="Dialog Benutzer hinzufügen über der Benutzerliste einer Unterorganisation mit dem Feld Benutzer auswählen und dem Kontrollkästchen Aus anderen Unterorganisationen entfernen"><figcaption><p>Einen Benutzer zu einer Unterorganisation hinzufügen. Die Namen in der Liste hinter dem Dialog sind Platzhalter.</p></figcaption></figure>

Um einen Benutzer aus der Unterorganisation herauszunehmen, öffnen Sie im Dialog das Zeilenmenü des Benutzers und wählen **Löschen**. Dadurch wird nur die Zuordnung entfernt; das Benutzerkonto bleibt bestehen. Die Benutzerkonten selbst (Name, Rechte, Aktivstatus) bearbeiten Sie auf der Seite [Benutzer](../users/README.md).

## Eine Unterorganisation bearbeiten oder löschen

* **Bearbeiten** im Menü **Aktionen** der Zeile ändert **Name** und **Beschreibung**.
* **Löschen** fragt vor dem Entfernen der Unterorganisation nach einer Bestätigung. Die Unterorganisation wird als gelöscht markiert und verschwindet aus der Liste, aber nichts wird mit ihr verschoben oder gelöscht: Benutzerzuordnungen, Dokumente und Konfiguration werden nicht migriert. Ein Benutzer, der gerade in der gelöschten Unterorganisation arbeitet, wird zur Hauptorganisation zurückgeschaltet. Sie können das Löschen auf dieser Seite nicht rückgängig machen; prüfen Sie daher vor dem Löschen, welche Benutzer und Dokumente zur Einheit gehören.

## Organisationsübergreifende Option anzeigen

Diese Einstellung ist ein Schalter oben auf der Seite Unter-Organisationen. Sie gilt für die gesamte Organisation und wird sofort gespeichert. Ist sie eingeschaltet, lässt sich im Organisationsumschalter (der erscheint, sobald Unterorganisationen existieren) **CROSS** auswählen, und das Dashboard zeigt dann die Dokumente aller Unterorganisationen in einer kombinierten Ansicht statt nur einer.

### So verwenden Sie Cross

1. Navigieren Sie zum **Dashboard**.
2. Wählen Sie oben rechts, wo zwischen Unterorganisationen gewechselt werden kann, **CROSS** aus.
3. Die Seite wird neu geladen und zeigt Dokumente aus allen Unterorganisationen an.
4. Um zur Ansicht einer einzelnen Unterorganisation zurückzukehren, wählen Sie im Umschalter eine Unterorganisation aus.

<figure><img src="../../../../../.gitbook/assets/cross_org_switcher.png" alt="Umschalter für Cross-Unterorganisationen"><figcaption><p>Auswahl von Cross im Organisations-Umschalter oben rechts</p></figcaption></figure>

Dies ist nützlich für Administratoren, die einen zentralen Überblick über alle Dokumente in der Organisation benötigen.
