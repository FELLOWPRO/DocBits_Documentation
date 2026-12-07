# Ein Microsoft-365-Postfach mit einer eigenen Entra-App verbinden (Tenant)

Mit dieser Anleitung verbinden Sie ein organisationseigenes Microsoft-365-Postfach über eine Microsoft-Entra-Anwendung, die Sie selbst registrieren und kontrollieren (**OAuth Office365 - Tenant**). Das unterscheidet sich von der Standardoption **OAuth Office365**, bei der sich ein Benutzer mit einem Gerätecode anmeldet und keine eigene Entra-Anwendung nötig ist; siehe [Importieren](README.md#neue-oauth-office365-verbindung-hinzufugen). Ein Administrator braucht Zugriff auf den vorgesehenen Entra-Tenant und die passende DocBits-Organisation. Klären Sie Postfach, Dokumentziel und Verantwortlichen für die Zugangsdaten, bevor Sie den Import aktivieren.

## 1. Die Entra-Anwendung vorbereiten <a href="#register-app-on-azure-a-d" id="register-app-on-azure-a-d"></a>

Öffnen Sie im [Microsoft Entra Admin Center](https://entra.microsoft.com/) im vorgesehenen Tenant **Identity → Applications → App registrations → New registration**. Wählen Sie einen wiedererkennbaren Namen und den Kontotyp, den Ihr Identitätsadministrator freigegeben hat. Eine Anwendung, die nur innerhalb Ihrer Organisation verwendet wird, nutzt normalerweise die Einzelmandanten-Option. Notieren Sie ihre **Directory (tenant) ID** und **Application (client) ID**. Die Schritte im Portal finden Sie in den [aktuellen Registrierungsanweisungen](https://learn.microsoft.com/en-us/graph/auth-register-app-v2) von Microsoft.

Das DocBits-Tenant-Formular verlangt ein Client Secret. Erstellen Sie das Secret unter **Certificates & secrets** gemäß der freigegebenen Ablaufrichtlinie und notieren Sie seinen **Value**, solange er verfügbar ist. Bewahren Sie ihn sicher auf und legen Sie vor dem Ablauf fest, wer für die Erneuerung verantwortlich ist. Tragen Sie diesen Value in DocBits unter **Client App Value** ein. Halten Sie Secrets aus Screenshots, Tickets und Dokumentation heraus.

Lassen Sie Public-Client-Flows für diese Einrichtung mit Secret deaktiviert, es sei denn, Ihr Identitätsadministrator hat eine eigene Anforderung festgelegt. Die [Hinweise von Microsoft zu Clienttypen](https://learn.microsoft.com/en-us/entra/identity-platform/msal-client-applications) erklären, warum öffentliche Client-Anwendungen Anwendungs-Secrets nicht sicher aufbewahren können.

## 2. Berechtigung und Postfachumfang freigeben

Lassen Sie vom Microsoft-365-Administrator die Mail-Operationen und den Postfachumfang für diese Anwendung freigeben. Die Microsoft-Graph-**Anwendungsberechtigung Mail.ReadWrite** erlaubt Zugriff auf E-Mails und deren Änderung ohne angemeldeten Benutzer und erfordert die Zustimmung eines Administrators. Mail.ReadWrite gewährt keine Berechtigung zum Senden von E-Mails; Sendefunktionen erfordern eine eigene Berechtigungsprüfung.

{% hint style="warning" %}
Eine nicht eingeschränkte Anwendungsberechtigung Mail.ReadWrite umfasst Postfächer der gesamten Organisation. Beschränken Sie sie auf das vorgesehene Postfach, bevor Sie die Quelle aktivieren.
{% endhint %} Siehe die [Berechtigungsreferenz von Microsoft Graph](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadwrite).

Prüfen Sie den eingeschränkten Postfachzugriff gemeinsam mit dem Exchange-Administrator anhand von [RBAC for Applications](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac). Entra-Berechtigungen und Exchange-RBAC-Berechtigungen addieren sich: Eine zusätzliche eingeschränkte RBAC-Berechtigung allein verengt eine bestehende tenantweite Entra-Berechtigung nicht. Lassen Sie den Administrator den tatsächlichen Zugriff auf das vorgesehene Postfach bestätigen, bevor Sie die Quelle aktivieren.

## 3. Die DocBits-Tenant-Verbindung konfigurieren

Öffnen Sie in der vorgesehenen DocBits-Organisation **Settings** → **Document Processing** → **Import** → **Email Import** und wählen Sie **New**.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-overview-en-20261030.png" alt="Der Abschnitt Email Import mit New, dem Importprotokoll-Symbol und den Tabellenüberschriften; Tabellendaten und die generierte Eingangsadresse sind abgedeckt."><figcaption><p>New öffnet den E-Mail-Einrichtungsassistenten. Vorhandene Tabellendaten und die generierte Eingangsadresse sind in dieser Dokumentationsabbildung abgedeckt.</p></figcaption></figure>

Wählen Sie unter **Protocol** die Option **OAuth Office365 - Tenant** und für das vorgesehene Ziel **Document Routing**. Füllen Sie die Tenant-Felder aus, die Ihr Administrator bereitstellt:

| DocBits-Feld     | Eintrag                                                               |
| ---------------- | --------------------------------------------------------------------- |
| Tenant ID        | Directory (tenant) ID des vorgesehenen Entra-Tenants.                 |
| Client App ID    | Application (client) ID der registrierten Anwendung.                  |
| Client App Value | Der Value des Client Secrets aus dieser Registrierung.                |
| Tenant Type      | Die Cloud-Umgebung des Tenants, zum Beispiel Commercial oder GCC High. Wählen Sie den Wert, der zu Ihrer Microsoft-365-Cloud passt; das Dropdown in DocBits listet die verfügbaren Typen. |

<figure><img src="../../../../.gitbook/assets/dbdc-198-email-tenant-wizard-en-20261030.png" alt="Der Assistent mit OAuth Office365 - Tenant, DocBits-Routing, drei leeren Zugangsdatenfeldern, Tenant-Typ Commercial, Test connection und Save."><figcaption><p>Die Tenant-Variante hat ein eigenes Zugangsdatenformular. Dieses Beispiel verwendet die DocBits-Route und den Tenant-Typ Commercial; alle drei Zugangsdatenfelder sind leer. Test connection und Save wurden für diese Dokumentationsaufnahme nicht verwendet.</p></figcaption></figure>

Verwenden Sie **Test connection** mit den autorisierten Tenant-Zugangsdaten, bevor Sie **Save** wählen. Der Test kontaktiert den konfigurierten Dienst; Save übermittelt die Tenant-Konfiguration. Ein erfolgreicher Verbindungstest belegt nicht, dass eine Nachricht oder ein Dokument importiert wurde. Wenn Sie das Formular nur ansehen, verwenden Sie **Cancel** oder das Schließen-Symbol.

## 4. Die gespeicherte Quelle prüfen

Verwenden Sie bei einem genehmigten Rollout ein dafür vorgesehenes Testpostfach und einen harmlosen Beispielanhang. Senden Sie nach dem Speichern der Quelle eine Testnachricht an dieses Postfach, prüfen Sie die Liste Email Import und die Importprotokolle und bestätigen Sie, dass das Dokument am gewählten Ziel ankommt. Prüfen Sie Optionen für gemeinsame Postfächer und das Verschieben von Nachrichten bei Bedarf mit dem Administrator. Halten Sie Route, Postfach und den Verantwortlichen für den Secret-Ablauf im internen Runbook fest, ohne das Secret.
