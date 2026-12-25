# Infrastructure Infor

### Ouvrir le Port 443 & Communication Sécurisée

Nous comprenons l'importance du transfert de données sécurisé. C'est pourquoi nous utilisons le port 443, le port standard pour HTTPS, garantissant que toutes les données transférées sont cryptées et sécurisées. Nos connexions sécurisées par SSL garantissent que vos données sont en sécurité à chaque étape du processus.

<figure><img src="../.gitbook/assets/inforInfratructure1.svg" alt="Open Port 443 & Secure Communication - DocBits"><figcaption></figcaption></figure>

### Communication Avec La Base De Données

En ce qui concerne la communication avec la base de données, nous ne prenons aucun risque. Notre configuration Kubernetes et nos bases de données résident dans le même Cloud Privé Virtuel (VPC). Cela signifie que nous accédons à la base de données uniquement via une IP locale, garantissant que les données transmises ne quittent jamais le réseau local. C'est comme avoir une autoroute privée juste pour vos données.

### Espaces

La gestion des documents est un jeu d'enfant avec Docbits. Tous les documents téléchargés sont stockés en toute sécurité dans un 'Espace' dédié. Nous utilisons le cryptage SSL pour le trafic de données et exigeons plusieurs clés pour l'accès aux fichiers, veillant à ce que vos documents soient aussi sécurisés qu'un coffre-fort.

### Sécurité du trafic réseau

Les connexions à nos serveurs utilisent uniquement HTTPS. Les données sont chiffrées pendant leur transmission.

### Infor Cloud

<figure><img src="../.gitbook/assets/inforInrastructure2.webp" alt="Cloud architecture diagram: browser and Infor LN or M3 connect through a firewall on port 443 to a Kubernetes cluster with S3 storage and PostgreSQL"><figcaption></figcaption></figure>

### Infor On-Prem

La flexibilité est essentielle, et nous offrons à la fois des solutions cloud et sur site. Avec notre option sur site, il n'est pas nécessaire d'ouvrir des ports, garantissant que la sécurité de votre réseau reste intacte. Que vous soyez dans le cloud ou que vous gardiez les choses en interne, nous avons ce qu'il vous faut.

<figure><img src="../.gitbook/assets/inforInfrastructure3.webp" alt="On-premise architecture diagram: local file storage, watchdog, scanner and local Infor connect through a cloud firewall on port 443 and Kubernetes"><figcaption></figcaption></figure>

**Guides associés** · [Connecter DocBits avec Infor SSO](../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md) · [Infrastructure](../administration-and-setup/settings/infrastructure.md)
