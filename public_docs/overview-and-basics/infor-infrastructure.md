# Infor-Infrastruktur

### Offener Port 443 & sichere Kommunikation

Wir verstehen, wie wichtig eine sichere Datenübertragung ist. Deshalb verwenden wir den offenen Port 443, den Standardport für HTTPS, um sicherzustellen, dass alle übertragenen Daten verschlüsselt und sicher sind. Unsere SSL-gesicherten Verbindungen garantieren, dass Ihre Daten bei jedem Schritt des Prozesses geschützt sind.

<figure><img src="../.gitbook/assets/secure.svg" alt="Open Port 443 & Secure Communication - DocBits"><figcaption><p>Sichere Datenübertragung</p></figcaption></figure>

### Kommunikation mit der Datenbank

Bei der Datenbankkommunikation gehen wir keine Risiken ein. Unser Kubernetes-Setup und unsere Datenbanken befinden sich in derselben Virtual Private Cloud (VPC). Das bedeutet, dass wir auf die Datenbank ausschließlich über die lokale IP zugreifen und so sicherstellen, dass die übertragenen Daten das lokale Netzwerk niemals verlassen. Es ist wie eine private Autobahn nur für Ihre Daten.

### Spaces

Mit DocBits ist die Dokumentenverwaltung ein Kinderspiel. Alle hochgeladenen Dokumente werden sicher in einem dedizierten „Space“ gespeichert. Wir verwenden SSL-Verschlüsselung für den Datenverkehr und erfordern mehrere Schlüssel für den Dateizugriff, sodass Ihre Dokumente so sicher sind wie in einem Tresor.

### Sicherheit des Datenverkehrs

Die Verbindung zu unseren Servern erfolgt ausschließlich über HTTPS. Die übertragenen Daten werden verschlüsselt.

### Infor Cloud

<figure><img src="../.gitbook/assets/DocBits_II_infra_cloud.webp" alt="Cloud architecture diagram: browser and Infor LN or M3 connect through a firewall on port 443 to a Kubernetes cluster with S3 storage and PostgreSQL"><figcaption></figcaption></figure>

### Infor On-Prem

Flexibilität ist entscheidend, und wir bieten sowohl Cloud- als auch On-Premise-Lösungen an. Mit unserer On-Premise-Option müssen keine Ports geöffnet werden, sodass die Sicherheit Ihres Netzwerks uneingeschränkt erhalten bleibt. Ob in der Cloud oder im eigenen Haus – wir haben für Sie die passende Lösung.

<figure><img src="../.gitbook/assets/DocBits_II_infra-on-prem-1024x355.webp" alt="On-premise architecture diagram: local file storage, watchdog, scanner and local Infor connect through a cloud firewall on port 443 and Kubernetes"><figcaption></figcaption></figure>

**Passende Anleitungen** · [Verbinden Sie DocBits mit Infor SSO](../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md) · [Infrastruktur](../administration-and-setup/settings/infrastructure.md)
