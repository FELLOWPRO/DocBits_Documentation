# Lieferantenportal

Mit dem **Lieferantenportal** stellt ein Administrator den Lieferanten seines Unternehmens einen Zugang zu **DocBits** bereit. Der Admin aktiviert das Portal und richtet ein, welche Lieferanten es nutzen und welche Informationen sie sehen dürfen.

Ein eingeladener Lieferant registriert sich und meldet sich mit seinem eigenen Zugang an. Dort kann er die für ihn freigegebenen Informationen und beispielsweise den Status seiner Bestellungen und Rechnungen einsehen. Welche Funktionen verfügbar sind, bestimmt die Konfiguration der Organisation.

## Video: Lieferantenportal und Zugang vorbereiten

Ein Administrator erklärt die Portaloption und die Tarifauswahl, die Vorbereitung einer Einladung und den Registrierungseinstieg. Aktivierung, Versand, Registrierung und Freigabe werden als getrennte Schritte erklärt.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/supplier-portal-access-admin/v1/de.mp4" %}

[Video mit deutschen Untertiteln und Kapitelauswahl öffnen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/supplier-portal-access-admin/v1/de.html)

## Admin: Portal aktivieren

1. Gehen Sie zu **Einstellungen → Modul → Dokumentenintegration** (Seitenleistengruppe **Dokumentenverarbeitung**).
2. Klappen Sie die Karte **Versand & Lieferant** auf und aktivieren Sie **Lieferanten-Portal**.
3. Beim Einschalten öffnet sich ein Abonnementdialog. Prüfen Sie den angezeigten Plan und bestätigen Sie; die Einstellung wird erst nach Ihrer Bestätigung gespeichert. Das Ausschalten wird direkt gespeichert.

<figure><img src="../../../.gitbook/assets/dbdc-49-module-de-20261031.png" alt="Modul Versand und Lieferant mit aktiviertem Lieferanten-Portal in der Beispielorganisation."><figcaption><p>Die Option Lieferanten-Portal ist in diesem Beispiel bereits aktiviert. Der Schalter steuert die Verfügbarkeit für die Organisation; er sendet keine Einladung und registriert keinen Lieferanten.</p></figcaption></figure>

## Admin: Portal einrichten

Richten Sie das Portal vor dem Versand der ersten Einladungen für Ihre Organisation ein:

- [Allgemeine Lieferanteneinstellungen](../../settings/supplier-setting/supplier-general-settings.md): Zusätzliche Einladungsfelder, Status, Logo und Datenschutzhinweise.
- [E-Mail-Vorlagen](../../settings/supplier-setting/editing-email-templates.md): Inhalt und Darstellung der Einladungsnachrichten.
- [Lieferantenlayout](../../settings/supplier-setting/supplier-layout.md): Felder für die Lieferantenregistrierung und die interne Lieferantenverwaltung. Wählen Sie den passenden Layouttyp.
- [Lieferantenberechtigungen](../../settings/supplier-setting/supplier-permissions.md): Interne Mitarbeitende Lieferantengruppen zuordnen. Diese internen Zuständigkeiten sind vom eigenen Portalzugang eines Lieferanten getrennt.

<figure><img src="../../../.gitbook/assets/dbdc-49-general-invitation-fields-de-20261031.png" alt="Zusätzliche Einladungsfelder aktiviert, im Feldauswahlfeld ist Assigned User ausgewählt."><figcaption><p>Zusätzliche Einladungsfelder sind in diesem Beispiel bereits aktiviert. Die Feldauswahl zeigt Assigned User. Richten Sie die Felder ein, die Ihre Organisation braucht, bevor Sie Einladungen vorbereiten.</p></figcaption></figure>

## Admin: Lieferanten-Dashboard durchsuchen und filtern

Öffnen Sie das **Lieferanten-Dashboard** für die interne Verwaltung der Lieferanten. Mit den Statussummen oben zeigen Sie **Alle Lieferanten**, **Genehmigung ausstehend** oder **Anstehende Registrierung** an. Über das Suchfeld suchen Sie nach Lieferantenname oder -nummer.

Über das Filtersymbol im Suchfeld grenzen Sie die Liste nach **Lieferantengruppen**, **Status** und **Erstellt am** ein. **Lieferant pro Seite** steuert die Seitengröße; **Filter löschen** entfernt die aktiven Suchfilter. Dies sind Bedienelemente der Lieferantenliste, keine Bestellfilter.

<figure><img src="../../../.gitbook/assets/dbdc-49-filters-de-20261031.png" alt="Lieferantenfilter für Lieferantengruppen, Status, Erstellungsdatum und Lieferanten pro Seite mit Filter löschen."><figcaption><p>Das Filtermenü grenzt die Lieferantenliste ein. Erstellt am verwendet eine Datumsauswahl; Lieferant pro Seite steuert die Anzahl der Lieferanten auf einer Seite.</p></figcaption></figure>

## Admin: sichtbare Spalten auswählen

Öffnen Sie neben Aktualisieren die Spalteneinstellungen, um die Liste der verfügbaren Spalten zu sehen. Wählen Sie Felder unter **Unsichtbare Spalten** oder **Sichtbare Spalten** und verschieben Sie sie mit den Pfeilen zwischen den Listen. Mit den Ziehgriffen ordnen Sie die sichtbaren Felder; **Fertig** übernimmt die Auswahl für die Organisation. **Abbrechen** schließt den Dialog ohne Übernahme. Zu den verfügbaren Spalten gehören Lieferantenidentität, Gruppe, Status, Ansprechpartner und Datumsangaben; bei einer breiten Tabelle erreichen Sie weitere Spalten durch horizontales Scrollen.

<figure><img src="../../../.gitbook/assets/dbdc-49-columns-de-20261031.png" alt="Dialog für die Spalteneinstellungen der Lieferanten mit verfügbaren Spalten sowie den Aktionen Abbrechen und Fertig."><figcaption><p>Die Spalteneinstellungen legen fest, welche Lieferantenfelder im Dashboard erscheinen. Prüfen Sie die Auswahl vor Fertig; Abbrechen lässt die aktuellen Einstellungen unverändert.</p></figcaption></figure>

## Admin: Ablauf-Analytik anzeigen

Über **Analytik**, das Diagrammsymbol neben den Spalteneinstellungen, blenden Sie die Ablaufübersicht ein oder aus. Die Karten zeigen **Abgelaufen** sowie die anstehenden Ablaufzeiträume von einem, zwei, drei oder sechs Monaten und einem Jahr. Eine ausgewählte Karte grenzt die Lieferantenliste auf den jeweiligen Ablaufzeitraum ein. Diese Zähler beschreiben die Ablaufdaten der Lieferanten, nicht die Leistung bei Bestellungen.

<figure><img src="../../../.gitbook/assets/dbdc-49-analytics-de-20261031.png" alt="Analytik mit Karten für abgelaufene und anstehende Abläufe oberhalb der abgedeckten Lieferantenliste."><figcaption><p>Die Analytik ergänzt über der Lieferantentabelle Ablaufzähler. Öffnen Sie die Ansicht, um die Zeiträume zu prüfen, und wählen Sie eine Karte, wenn Sie die entsprechend gefilterte Lieferantenliste brauchen.</p></figcaption></figure>

## Admin: Lieferanten einladen

Öffnen Sie die Lieferantenverwaltung. Prüfen Sie vor einer Einladung Firma, Lieferantengruppe, Ansprechperson und E-Mail-Adresse. Beim Speichern eines neuen Lieferanten wird der Versand der Registrierungseinladung angefordert; das ist mehr als das Ablegen eines Entwurfs. Für bestehende Lieferanten verwenden Sie die passende Einladungsaktion. Eine Versandbestätigung belegt weder die Zustellung der E-Mail noch eine abgeschlossene Registrierung.

<figure><img src="../../../.gitbook/assets/dbdc-49-dashboard-de-20261031.png" alt="Internes Lieferanten-Dashboard mit Statussummen, Suche und Werkzeugleiste; bestehende Lieferantenzeilen sind abgedeckt."><figcaption><p>Das interne Dashboard bietet Statussummen, Suche, Aktualisieren, Spalteneinstellungen, Analytik und Lieferant hinzufügen. Bestehende Lieferantenzeilen sind in diesem Dokumentationsbild abgedeckt.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc-49-invitation-de-20261031.png" alt="Leerer Dialog Lieferant hinzufügen mit Lieferantengruppe, Firma, Kontaktfeldern sowie Speichern und Abbrechen."><figcaption><p>Lieferant hinzufügen fragt Lieferantengruppe, Lieferantenname und die Kontaktdaten des Ansprechpartners ab. Weitere Felder hängen von Ihrer Konfiguration ab. Speichern fordert eine Registrierungseinladung an; Abbrechen schließt das Formular, ohne etwas zu senden.</p></figcaption></figure>

## Admin: Lieferantendetails im Lieferanten-Dashboard öffnen

Interne Mitarbeitende öffnen dieselbe Ansicht **Lieferantendetails**, die ein Lieferant ausfüllt. Klicken Sie im Lieferanten-Dashboard auf die Zeile eines Lieferanten. Die Lieferantendetails öffnen sich mit ihren sechs Bereichen und dem Status des Lieferanten. Dort prüfen Sie die eingereichten Angaben, pflegen sie anschließend und geben den Lieferanten frei.

## Lieferant: registrieren und auf DocBits zugreifen

Der Lieferant öffnet seine Einladung, erstellt beziehungsweise verwendet den vorgesehenen persönlichen Zugang und durchläuft die konfigurierten Registrierungsschritte. Danach kann er die für ihn freigegebenen Informationen in DocBits einsehen. Der genaue Ablauf und die verfügbaren Funktionen richten sich nach der Organisation.

[Zur Registrierung für Lieferanten](supplier-registration.md).

## Zugang und Status richtig einordnen

Portal aktiviert, Einladung versendet, Registrierung abgeschlossen und Freigabe erteilt sind unterschiedliche Zustände. Ein Lieferantendatensatz oder gespeicherte Stammdaten beweisen nicht, dass der Portalzugang bereit ist. Die Lieferantenansicht richtet sich nach den zugewiesenen Berechtigungen und unterscheidet sich von der internen Admin-Ansicht.
