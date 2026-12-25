# Infor Infrastruktura

### Otwórz port 443 i bezpieczna komunikacja

Rozumiemy znaczenie bezpiecznego transferu danych. Dlatego używamy otwartego portu 443, standardowego portu dla HTTPS, co zapewnia, że wszystkie przesyłane dane są szyfrowane i bezpieczne. Nasze połączenia zabezpieczone SSL gwarantują, że Twoje dane są bezpieczne na każdym etapie procesu.

<figure><img src="../.gitbook/assets/inforInfratructure1.svg" alt="Open Port 443 & Secure Communication - DocBits"><figcaption></figcaption></figure>

### Komunikacja z bazą danych

Jeśli chodzi o komunikację z bazą danych, nie podejmujemy żadnych ryzyk. Nasza konfiguracja Kubernetes i bazy danych znajdują się w tej samej Wirtualnej Chmurze Prywatnej (VPC). Oznacza to, że uzyskujemy dostęp do bazy danych tylko za pomocą lokalnego adresu IP, co zapewnia, że przesyłane dane nigdy nie opuszczają lokalnej sieci. To jak posiadanie prywatnej autostrady tylko dla Twoich danych.

### Przestrzenie

Zarządzanie dokumentami jest łatwe z Docbits. Wszystkie przesłane dokumenty są bezpiecznie przechowywane w dedykowanej „Przestrzeni”. Używamy szyfrowania SSL dla ruchu danych i wymagamy wielu kluczy do uzyskania dostępu do plików, co zapewnia, że Twoje dokumenty są tak bezpieczne jak w sejfie.

### Bezpieczeństwo ruchu sieciowego

Połączenia z naszymi serwerami korzystają wyłącznie z HTTPS. Dane są szyfrowane podczas przesyłania.

### Infor Cloud

<figure><img src="../.gitbook/assets/inforInrastructure2.webp" alt="Cloud architecture diagram: browser and Infor LN or M3 connect through a firewall on port 443 to a Kubernetes cluster with S3 storage and PostgreSQL"><figcaption></figcaption></figure>

### Infor On-Prem

Elastyczność jest kluczowa, a my oferujemy zarówno rozwiązania w chmurze, jak i lokalne. Dzięki naszej opcji lokalnej nie ma potrzeby otwierania jakichkolwiek portów, co zapewnia, że bezpieczeństwo Twojej sieci pozostaje nienaruszone. Niezależnie od tego, czy jesteś w chmurze, czy trzymasz wszystko w firmie, mamy Cię pod opieką.

<figure><img src="../.gitbook/assets/inforInfrastructure3.webp" alt="On-premise architecture diagram: local file storage, watchdog, scanner and local Infor connect through a cloud firewall on port 443 and Kubernetes"><figcaption></figcaption></figure>

**Powiązane instrukcje** · [Połącz DocBits z Infor SSO](../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md) · [Infrastruktura](../administration-and-setup/settings/infrastructure.md)
