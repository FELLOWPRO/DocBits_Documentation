# Infraestrutura Infor

### Porta 443 Aberta & Comunicação Segura

Entendemos a importância da transferência segura de dados. É por isso que usamos a porta 443 aberta, a porta padrão para HTTPS, garantindo que todos os dados transferidos sejam criptografados e seguros. Nossas conexões seguras por SSL garantem que seus dados estejam seguros em cada etapa do processo.

<figure><img src="../.gitbook/assets/inforInfratructure1.svg" alt="Open Port 443 & Secure Communication - DocBits"><figcaption></figcaption></figure>

### Comunicação Com O Banco de Dados

Quando se trata de comunicação com o banco de dados, não corremos riscos. Nossa configuração de Kubernetes e bancos de dados residem dentro da mesma Nuvem Privada Virtual (VPC). Isso significa que acessamos o banco de dados apenas via IP local, garantindo que os dados transmitidos nunca deixem a rede local. É como ter uma rodovia privada apenas para seus dados.

### Espaços

O manuseio de documentos é fácil com o Docbits. Todos os documentos enviados são armazenados com segurança em um ‘Espaço’ dedicado. Usamos criptografia SSL para o tráfego de dados e exigimos várias chaves para acesso aos arquivos, garantindo que seus documentos estejam tão seguros quanto um cofre.

### Segurança do tráfego

A comunicação com nossos servidores usa apenas HTTPS. Os dados são criptografados durante a transmissão.

### Infor Cloud

<figure><img src="../.gitbook/assets/inforInrastructure2.webp" alt="Cloud architecture diagram: browser and Infor LN or M3 connect through a firewall on port 443 to a Kubernetes cluster with S3 storage and PostgreSQL"><figcaption></figcaption></figure>

### Infor On-Prem

A flexibilidade é fundamental, e oferecemos soluções tanto em nuvem quanto on-premise. Com nossa opção on-premise, não há necessidade de abrir portas, garantindo que a segurança da sua rede permaneça intacta. Seja na nuvem ou mantendo as coisas internas, estamos aqui para ajudar.

<figure><img src="../.gitbook/assets/inforInfrastructure3.webp" alt="On-premise architecture diagram: local file storage, watchdog, scanner and local Infor connect through a cloud firewall on port 443 and Kubernetes"><figcaption></figcaption></figure>

**Guias relacionados** · [Conectar DocBits com Infor SSO](../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md) · [Infraestrutura](../administration-and-setup/settings/infrastructure.md)
