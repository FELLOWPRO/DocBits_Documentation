# Allgemeine Lieferanteneinstellungen

<figure><img src="../../../.gitbook/assets/settings-supplier-general-20261208-de.png" alt="Allgemeine Einstellungen des Lieferanten mit dem Schalter für zusätzliche Einladungsfelder und dem Abschnitt Status mit den Workflow- und Konfigurationsstatus"><figcaption><p>Unter Allgemein schalten Sie zusätzliche Einladungsfelder ein. Im Abschnitt Status legen Sie fest, welche Status das Lieferantenportal verwendet.</p></figcaption></figure>

### Übersicht

Die Seite **Allgemeine Lieferanteneinstellungen** konfiguriert, wie das Lieferantenportal für Ihre Lieferanten aussieht und sich verhält. Öffnen Sie sie unter **Einstellungen → Lieferanteneinstellungen → Allgemeine Lieferanteneinstellungen**. Sie steht Administratoren zur Verfügung. Sie enthält sechs Abschnitte:

* **Allgemein** – drei Module, die den Onboarding-Workflow der Lieferanten prägen:
  * **Lieferantenportal Zusätzliche Einladungsfelder**: fügt dem Registrierungsformular der Lieferanten zusätzliche Felder hinzu.
  * **Status**: legt die Workflow-Status fest, die ein Lieferant durchlaufen kann, und wer jeden davon genehmigen darf.
  * **Lieferanten-ID-Gruppierung**: gruppiert mehrere Lieferanten-IDs, sodass sie als ein Lieferant behandelt werden.
* **Logo hochladen** – das Firmenlogo, das im Lieferantenportal und in Einladungs-E-Mails angezeigt wird.
* **Politik und Erklärung zum Datenschutz** – Ihre Richtlinien- und Datenschutzerklärung für das Lieferantenportal, als PDF angezeigt.
* **Referenzdokumente zur Lieferantenregistrierung** – Referenzdokumente, die Lieferanten während der Registrierung einsehen können.

Die Abschnitte sind erst sinnvoll, wenn das Modul **Lieferantenportal** aktiviert ist; wie Sie es aktivieren, beschreibt das [Lieferantenportal](../../setup/supplier-portal/README.md).

### Lieferantenportal Zusätzliche Einladungsfelder

Standardmäßig registrieren sich Lieferanten mit den Standardfeldern des Lieferantenlayouts. In diesem Abschnitt können Sie während der Registrierung zusätzlich Felder aus Ihren Lieferantenstammdaten abfragen (zum Beispiel **USt-IdNr.**, **Website**, **IBAN** oder **Ansprechpartner**).

1. Schalten Sie den Schalter **Lieferantenportal Zusätzliche Einladungsfelder** ein.
2. Wählen Sie in der erscheinenden Dropdown-Liste **Felder** ein oder mehrere Felder aus. Die Liste enthält die Felder, die für den Stammdatentyp Lieferant definiert sind; ist sie leer, wurden die Lieferantenstammdatenfelder in Ihrer Organisation noch nicht eingerichtet.
3. Die Auswahl wird automatisch gespeichert. Eingeladene Lieferanten sehen die ausgewählten Felder nun im Registrierungsformular.

### Status

Der Abschnitt **Status** legt den Workflow fest, den eine Lieferantenregistrierung durchläuft. Das linke Panel listet alle Status der Reihe nach auf; das rechte Panel konfiguriert den ausgewählten Status. Wie sich Aktivierungs-, Einladungs-, Registrierungs- und Genehmigungszustände unterscheiden, beschreibt [Lieferantenportal – Zugriff und Status verstehen](../../setup/supplier-portal/README.md#understand-access-and-status).

* **Status neu anordnen**: Ziehen Sie einen Status am Griff links. Die neue Reihenfolge wird automatisch gespeichert.
* **Status auswählen**: Klicken Sie in der Liste auf einen Status, um ihn in das Panel **Konfigurationsstatus** zu laden. Eingebaute Status sind gesperrt: Ihr Name und ihre Genehmigungseinstellungen können nicht geändert werden, und sie können nicht gelöscht werden.
* **Status-Name**: Geben Sie einen Namen ein, um einen neuen benutzerdefinierten Status anzulegen (wenn keiner ausgewählt ist) oder den ausgewählten benutzerdefinierten Status umzubenennen.
* **Genehmigungsstatus**: Schalten Sie **Markieren Sie dies als Status, der Genehmigung erfordert** ein, wenn ein Lieferant diesen Status nur nach ausdrücklicher Genehmigung verlassen darf. Der Status trägt dann in der Liste ein Kennzeichen *Genehmigung*.
* **Wer kann die Genehmigung erteilen?**: Sobald ein Status eine Genehmigung erfordert, wählen Sie, welche Rollen sie erteilen dürfen: **Admin-Benutzer**, den **Referent** (den Benutzer, der den Lieferanten eingeladen hat), den **Zugewiesener Benutzer** und beliebig viele **Benutzergruppen**.
* **Änderungen speichern** speichert den ausgewählten Status; **Zurücksetzen** leert das Formular.
* **Einen benutzerdefinierten Status löschen**: Klicken Sie auf das Papierkorb-Symbol daneben und bestätigen Sie. Eingebaute Status können nicht gelöscht werden.

### Lieferanten-ID-Gruppierung

<figure><img src="../../../.gitbook/assets/settings-supplier-id-20261208-de.png" alt="Feld Lieferanten-ID-Gruppierung und die Schaltfläche Neue Gruppe erstellen"><figcaption><p>Über Neue Gruppe erstellen fügen Sie eine weitere Lieferanten-ID-Gruppe hinzu.</p></figcaption></figure>

Verwenden Sie die **Lieferanten-ID-Gruppierung**, wenn derselbe Lieferant in Ihrem System unter mehreren Lieferanten-IDs erscheint (zum Beispiel nach einer Fusion oder über mehrere Werke hinweg). Alle IDs einer Gruppe werden im Lieferantenportal als ein einziger Lieferant behandelt.

1. Geben Sie im Eingabefeld die Lieferanten-IDs durch Kommas getrennt ein (zum Beispiel `1001, 1002`).
2. Klicken Sie auf **Neue Gruppe erstellen**. Jede Gruppe braucht mindestens zwei IDs; andernfalls erscheint eine Warnung und es wird keine Gruppe angelegt.
3. Jede Gruppe erscheint als Zeile mit ID-Chips, beschriftet mit **GROUP 1**, **GROUP 2** usw. Änderungen werden automatisch gespeichert.
4. **Eine Gruppe bearbeiten**: Klicken Sie auf ihre Zeile, passen Sie die kommagetrennte Liste an und klicken Sie dann auf **Save** (oder **Cancel**, um zu verwerfen).
5. **Eine Gruppe löschen**: Klicken Sie auf das Papierkorb-Symbol am Zeilenende.

### Logo hochladen

Das Logo kennzeichnet Ihr Unternehmen im Lieferantenportal und in Einladungs-E-Mails, damit Lieferanten erkennen, dass das Portal von Ihnen stammt.

1. Wählen Sie im Abschnitt **Logo hochladen** das Dateifeld und dann eine Bilddatei von Ihrem Computer.
2. Neben dem Feld erscheint eine Vorschau des Bildes.
3. Wählen Sie **Speichern**, um das Logo zu übernehmen. Wählen Sie **Speichern**, ohne ein Bild gewählt zu haben, fordert DocBits Sie auf, zuerst ein Bild hochzuladen.

Verwenden Sie ein Bild mit transparentem oder weißem Hintergrund, das auch in kleiner Größe lesbar ist, und prüfen Sie das Ergebnis nach dem Speichern im Lieferantenportal. Die Seite nennt keine erforderliche Bild- oder Dateigröße; wird ein Logo abgelehnt oder sieht es falsch aus, versuchen Sie eine kleinere Datei in einem gängigen Bildformat wie PNG oder JPEG.

### Politik und Erklärung zum Datenschutz

Dieser Abschnitt zeigt die Richtlinien- und Datenschutzerklärung Ihres Lieferantenportals, damit Lieferanten sehen können, wie mit ihren Daten umgegangen wird. Das Dokument wird als PDF-Vorschau angezeigt. Wurde noch keine Erklärung hochgeladen, weist der Abschnitt darauf hin.

1. Laden Sie im Abschnitt **Politik und Erklärung zum Datenschutz** das Dokument hoch.
2. Prüfen Sie die angezeigte Vorschau.

Lassen Sie das Dokument vor dem Hochladen von Ihrer Rechtsabteilung prüfen und halten Sie es aktuell, wenn sich Ihre Richtlinien ändern.

### Referenzdokumente zur Lieferantenregistrierung

<figure><img src="../../../.gitbook/assets/settings-supplier-reference-20261208-de.png" alt="Referenzdokumente zur Lieferantenregistrierung mit Upload und der Tabelle für Name, Dateityp und Aktionen"><figcaption><p>Über Upload stellen Sie ein Dokument für die Lieferantenregistrierung bereit.</p></figcaption></figure>

Dieser Abschnitt enthält Dokumente, die Lieferanten bei der Registrierung unterstützen – zum Beispiel ein Formular zur USt-Registrierung oder eine Vorlage für eine Gewerbeerlaubnis. Hochgeladene Dokumente werden in einer Tabelle mit den Spalten **Name** und **Dateityp** aufgelistet.

* **Hochladen**: Klicken Sie auf **Upload** und wählen Sie die Datei. Sie erscheint in der Tabelle, sobald der Upload abgeschlossen ist.
* **Vorschau**: Klicken Sie auf das Augensymbol neben einem Dokumentnamen, um das Dokument in einem Vorschaufenster zu öffnen.
* **Link kopieren**: Verwenden Sie die Kopieren-Aktion in der Spalte **Aktionen**, um einen Link zum Dokument in die Zwischenablage zu kopieren, zum Beispiel um ihn in eigene Anleitungen aufzunehmen.
* **Löschen**: Verwenden Sie die Löschen-Aktion in der Spalte **Aktionen** und bestätigen Sie die Abfrage.
