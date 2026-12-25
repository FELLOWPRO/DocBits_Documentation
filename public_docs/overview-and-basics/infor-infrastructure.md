# Infor Infrastructuur

### Open Poort 443 & Veilige Communicatie

We begrijpen het belang van veilige gegevensoverdracht. Daarom gebruiken we open poort 443, de standaardpoort voor HTTPS, wat ervoor zorgt dat alle overgedragen gegevens versleuteld en veilig zijn. Onze SSL-beveiligde verbindingen garanderen dat uw gegevens veilig zijn tijdens elke stap van het proces.

<figure><img src="../.gitbook/assets/secure.svg" alt="Open Port 443 & Secure Communication - DocBits"><figcaption><p>Veilige gegevensoverdracht</p></figcaption></figure>

### Communicatie Met De Database

Als het gaat om databasecommunicatie nemen we geen risico's. Onze Kubernetes-configuratie en databases bevinden zich binnen dezelfde Virtual Private Cloud (VPC). Dit betekent dat we alleen via een lokaal IP-adres toegang tot de database hebben, waardoor de verzonden gegevens nooit het lokale netwerk verlaten. Het is alsof je een privé snelweg hebt alleen voor jouw gegevens.

### Ruimtes

Documentbeheer is een fluitje van een cent met Docbits. Alle geüploade documenten worden veilig opgeslagen in een speciale ‘Ruimte’. We gebruiken SSL-versleuteling voor dataverkeer en vereisen meerdere sleutels voor bestandsaccess, zodat uw documenten net zo veilig zijn als een kluis.

### Beveiliging van netwerkverkeer

Verbindingen met onze servers gebruiken uitsluitend HTTPS. De gegevens worden tijdens de overdracht versleuteld.

### Infor Cloud

<figure><img src="../.gitbook/assets/DocBits_II_infra_cloud.webp" alt="Cloud architecture diagram: browser and Infor LN or M3 connect through a firewall on port 443 to a Kubernetes cluster with S3 storage and PostgreSQL"><figcaption></figcaption></figure>

### Infor On-Prem

Flexibiliteit is de sleutel, en we bieden zowel cloud- als on-premise oplossingen. Met onze on-premise optie is er geen behoefte om poorten te openen, waardoor de netwerkbeveiliging intact blijft. Of je nu in de cloud bent of alles intern houdt, wij hebben je gedekt.

<figure><img src="../.gitbook/assets/DocBits_II_infra-on-prem-1024x355.webp" alt="On-premise architecture diagram: local file storage, watchdog, scanner and local Infor connect through a cloud firewall on port 443 and Kubernetes"><figcaption></figcaption></figure>

**Gerelateerde handleidingen** · [DocBits met Infor-SSO verbinden](../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md) · [Infrastructuur](../administration-and-setup/settings/infrastructure.md)
