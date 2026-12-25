# Infor Infrastruttura

### Porta 443 Aperta & Comunicazione Sicura

Comprendiamo l'importanza del trasferimento sicuro dei dati. Ecco perché utilizziamo la porta 443 aperta, la porta standard per HTTPS, garantendo che tutti i dati trasferiti siano crittografati e sicuri. Le nostre connessioni protette da SSL garantiscono che i tuoi dati siano al sicuro durante ogni fase del processo.

<figure><img src="../.gitbook/assets/inforInfratructure1.svg" alt="Open Port 443 & Secure Communication - DocBits"><figcaption></figcaption></figure>

### Comunicazione Con Il Database

Quando si tratta di comunicazione con il database, non prendiamo rischi. La nostra configurazione Kubernetes e i database risiedono all'interno della stessa Virtual Private Cloud (VPC). Questo significa che accediamo al database solo tramite IP locale, garantendo che i dati trasmessi non lascino mai la rete locale. È come avere un'autostrada privata solo per i tuoi dati.

### Spazi

La gestione dei documenti è semplice con Docbits. Tutti i documenti caricati sono archiviati in modo sicuro in uno ‘Spazio’ dedicato. Utilizziamo la crittografia SSL per il traffico dati e richiediamo più chiavi per l'accesso ai file, assicurandoci che i tuoi documenti siano sicuri come una cassaforte.

### Sicurezza del traffico di rete

Le connessioni ai nostri server utilizzano esclusivamente HTTPS. I dati vengono crittografati durante la trasmissione.

### Infor Cloud

<figure><img src="../.gitbook/assets/inforInrastructure2.webp" alt="Cloud architecture diagram: browser and Infor LN or M3 connect through a firewall on port 443 to a Kubernetes cluster with S3 storage and PostgreSQL"><figcaption></figcaption></figure>

### Infor On-Prem

La flessibilità è fondamentale e offriamo sia soluzioni cloud che on-premise. Con la nostra opzione on-premise, non è necessario aprire alcuna porta, garantendo che la sicurezza della tua rete rimanga intatta. Che tu sia nel cloud o stia mantenendo tutto in casa, abbiamo tutto ciò di cui hai bisogno.

<figure><img src="../.gitbook/assets/inforInfrastructure3.webp" alt="On-premise architecture diagram: local file storage, watchdog, scanner and local Infor connect through a cloud firewall on port 443 and Kubernetes"><figcaption></figcaption></figure>

**Guide correlate** · [Collegare DocBits a Infor SSO](../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md) · [Infrastruttura](../administration-and-setup/settings/infrastructure.md)
