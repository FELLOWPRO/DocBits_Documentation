# Admin-Privilegien

DocBits kennt zwei Administratorrollen, die je Benutzer auf der Seite [Benutzer](README.md) (**Einstellungen → Organisation & Zugriff → Benutzer**) festgelegt werden: **Admin** und **System Admin**. Diese Seite erklärt den Unterschied, damit Sie die richtige Rolle dem richtigen Konto geben.

## Administrator und Systemadministrator <a href="#admin-vs-system-admin" id="admin-vs-system-admin"></a>

Beide klingen ähnlich, erfüllen aber unterschiedliche Aufgaben.

### Admin – eine Person, die Ihre Organisation verwaltet

Ein **Admin** ist eine reale Person in Ihrem Team, die DocBits verwalten darf. Admins können:

* Alle Bereiche der **Einstellungen** öffnen und ändern, wie Ihre Organisation arbeitet.
* Neue Benutzer hinzufügen, bearbeiten, aktivieren oder deaktivieren und festlegen, wer ebenfalls Admin wird.
* Gruppen, Berechtigungen, Integrationen und Workflows einrichten.

Sie können **so viele Admins haben, wie Sie benötigen**, und die Admin-Rolle jederzeit jedem Benutzer zuweisen oder entziehen. Die meisten Administratoren in Ihrem Team sind von diesem Typ.

### System Admin – das Konto, mit dem DocBits selbstständig arbeitet

Ein **System Admin** ist **ein besonderes Konto pro Organisation**, das DocBits für Aktionen nutzt, die **automatisch und ohne Zutun einer Person ablaufen** – zum Beispiel, wenn Dokumente per E-Mail importiert, in ein anderes System exportiert oder im Hintergrund von einem verbundenen Dienst weitergereicht werden.

Stellen Sie es sich als das „Roboter“-Konto der Organisation vor. Wenn das System etwas von sich aus tut, geschieht dies **als System Admin**, damit automatische Aktivitäten leicht zu erkennen sind und nicht mit der Arbeit Ihrer realen Teammitglieder vermischt werden.

Ein System Admin ist in dreierlei Hinsicht besonders:

* **Er ist immer zugleich ein Admin.** Mit der Auswahl von System Admin erhält dieses Konto automatisch auch vollständige Admin-Rechte.
* **Es gibt nur einen pro Organisation.** Sobald ein System Admin existiert, können Sie keinen weiteren Benutzer als System Admin kennzeichnen.
* **Er lässt sich beim Anlegen des Benutzers oder später festlegen.** Aktivieren Sie **System-Administrator** im Dialog **Benutzer hinzufügen** oder **Benutzer bearbeiten**. Hat die Organisation bereits einen System Admin, lehnt DocBits einen zweiten ab; deaktivieren Sie zuerst das Kontrollkästchen beim aktuellen System Admin. Den System-Admin-Status Ihres eigenen Kontos können Sie nicht ändern.

> **Empfehlung:** Legen Sie für diesen Zweck ein eigenes Konto an – zum Beispiel `system@your-company.com` – und kennzeichnen Sie es als System Admin. So erscheint alles, was DocBits automatisch erledigt, in Ihren Protokollen und im Dokumentenverlauf eindeutig als **System Admin**, getrennt von Ihren realen Benutzern.

### Auf einen Blick

| | Admin | System Admin |
|---|---|---|
| Voller Zugriff zur Verwaltung der Organisation | Ja | Ja |
| Wie viele möglich sind | So viele wie nötig | Nur einer |
| Nach dem Anlegen des Benutzers änderbar | Ja, jederzeit | Ja, im Dialog „Benutzer bearbeiten“ (nicht für das eigene Konto) |
| Für automatische Aktionen im Hintergrund genutzt | Nein | Ja |
| Verfügt immer über Admin-Rechte | – | Ja |

## Empfehlungen

* **Halten Sie die Zahl der Admins klein.** Vergeben Sie Admin-Rechte nur an Personen, die die Organisation tatsächlich verwalten. Admins können alle Einstellungen öffnen, daher ist jeder zusätzliche Admin ein zusätzliches Risiko. Prüfen Sie die Spalte **Administrator** auf der Seite „Benutzer“ von Zeit zu Zeit.
* **Schützen Sie Admin-Konten mit einem zweiten Faktor.** Verwenden Sie die [Zwei-Faktor-Authentifizierung](../../company-information/two-factor-authentication.md), damit ein gestohlenes Passwort allein nicht genügt.
* **Verwenden Sie ein eigenes System-Admin-Konto** (zum Beispiel `system@your-company.com`) und nutzen Sie es nicht für die tägliche Arbeit.
* **Prüfen Sie, was Admins getan haben.** Das [Access Audit](../../../log-settings/access-audit.md) protokolliert Aktionen zum Erstellen, Ändern und Löschen in Ihrer Organisation; der Reiter **Sign-ins** unter [Activity & Audit](login-analytics.md) zeigt, wann sich Personen angemeldet haben und welche Versuche fehlgeschlagen sind.
