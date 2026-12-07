# Häufige Probleme beheben

| Symptom | Wahrscheinliche Ursache und was zu tun ist |
| --- | --- |
| **Konfigurieren Sie** speichert den Identitätsanbieter nicht. | Es wurde keine Metadatendatei ausgewählt. Wählen Sie zuerst mit **Import** die XML-Datei des Identitätsanbieters aus; eine Mandanten-ID allein genügt nicht. |
| Die Konfiguration wird akzeptiert, aber die Anmeldung schlägt fehl. | Möglicherweise haben Sie die DocBits-Service-Provider-Metadaten statt der Metadaten des Identitätsanbieters hochgeladen. Exportieren Sie die XML aus Ihrem Identitätsanbieter und importieren Sie diese Datei. |
| Der Identitätsanbieter weist die Anfrage ab. | Vergleichen Sie Entitäts-ID, SSO URL (Assertion-Consumer-URL) und SLO URL beim Identitätsanbieter mit den Werten in den **SSO-Dienstanbieter-Einstellungen**. Jede Adresse muss vollständig sein, einschließlich Schema, Host und Pfad. |
| Die Anmeldung funktioniert, aber der Benutzer landet in der falschen Organisation oder hat falsche Zugriffsrechte. | Prüfen Sie, ob die E-Mail-Adresse des Benutzers im Identitätsanbieter mit dem DocBits-Benutzer übereinstimmt, und prüfen Sie die Zuordnung des Benutzers beim Identitätsanbieter. |
| SSO hat früher funktioniert und funktioniert nicht mehr. | Zertifikat oder Metadaten des Identitätsanbieters sind möglicherweise abgelaufen oder erneuert worden. Exportieren Sie die aktuellen Metadaten und importieren Sie sie erneut. |
| Die Abmeldung beendet die Sitzung in anderen Anwendungen nicht. | Single Log-Out funktioniert nur, wenn sowohl der Identitätsanbieter als auch DocBits es unterstützen und konfiguriert haben. |

Wenn Sie die Ursache nicht finden, halten Sie Ihre Administratorsitzung offen, notieren Sie den Zeitpunkt der fehlgeschlagenen Anmeldung und den Benutzer und wenden Sie sich an den DocBits-Support oder den Administrator Ihres Identitätsanbieters.

Die Einrichtungsanleitungen finden Sie unter [Single Sign-On (SSO) konfigurieren](configuring-single-sign-on-sso/README.md).
