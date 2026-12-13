# Infor Infrastructure

### Open Port 443 & Secure Communication

We understand the importance of secure data transfer. That’s why we use open port 443, the standard port for HTTPS, ensuring that all data transferred is encrypted and secure. Our SSL-secured connections guarantee that your data is safe during every step of the process.

<figure><img src="../.gitbook/assets/secure.svg" alt="Open Port 443 &#x26; Secure Communication - DocBits"><figcaption><p>Secure Data Transfer</p></figcaption></figure>

### Communication With The Database

When it comes to database communication, we don’t take any chances. Our Kubernetes setup and databases reside within the same Virtual Private Cloud (VPC). This means we only access the database via local IP, ensuring that the transmitted data never leaves the local network. It’s like having a private highway just for your data.

### Spaces

Document handling is a breeze with Docbits. All uploaded documents are securely stored in a dedicated ‘Space’. We use SSL encryption for data traffic and require multiple keys for file access, making sure your documents are as secure as a vault.

### Traffic Security

Connections to our servers use HTTPS only. Data is encrypted in transit.

### Infor Cloud

<figure><img src="../.gitbook/assets/DocBits_II_infra_cloud.webp" alt="Cloud architecture diagram: browser and Infor LN or M3 connect through a firewall on port 443 to a Kubernetes cluster with S3 storage and PostgreSQL"><figcaption></figcaption></figure>

### Infor On-Prem

Flexibility is key, and we offer both cloud and on-premise solutions. With our on-premise option, there’s no need to open any ports, ensuring that your network security remains uncompromised. Whether you’re in the cloud or keeping things in-house, we’ve got you covered.

<figure><img src="../.gitbook/assets/DocBits_II_infra-on-prem-1024x355.webp" alt="On-premise architecture diagram: local file storage, watchdog, scanner and local Infor connect through a firewall to the cloud firewall on port 443 and Kubernetes"><figcaption></figcaption></figure>

**Related guides** · [Connect DocBits with Infor SSO](../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md) · [Infrastructure](../administration-and-setup/settings/infrastructure.md)
