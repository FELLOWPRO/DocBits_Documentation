# Faturação eletrónica em França: plataformas autorizadas e PEPPOL

## Regras atuais e calendário

Para as faturas B2B nacionais francesas abrangidas pela reforma, entre empresas sujeitas a IVA, a troca de faturas tem de passar por uma **plataforma autorizada (plateforme agréée, PA; anteriormente PDP)**. O **portal público de faturação (PPF)** assegura as funções de diretório público e de recolha de dados fiscais; não é uma plataforma alternativa de troca de faturas para estas operações.

* **1 de setembro de 2026:** todas as empresas abrangidas têm de poder receber faturas eletrónicas. As grandes empresas (GE) e as empresas de dimensão intermédia (ETI) têm também de emitir faturas eletrónicas e cumprir as suas obrigações de *e-reporting* a partir dessa data.
* **1 de setembro de 2027:** as obrigações de emissão e de *e-reporting* aplicam-se às pequenas e médias empresas (PME) e às microempresas.

A obrigação aplicável depende do âmbito da operação e da categoria da empresa. Consulte as fontes oficiais: [orientações sobre plataformas autorizadas](https://www.impots.gouv.fr/facturation-electronique-et-plateformes-agreees), [calendário de implementação](https://www.impots.gouv.fr/professionnel/questions/partir-de-quand-suis-je-concerne-par-la-reforme-de-la-facturation) e [resposta ministerial](https://www.senat.fr/questions/base/2026/qSEQ260107185.html).

## PEPPOL e interoperabilidade

O PEPPOL pode assegurar o transporte e a interoperabilidade entre sistemas e plataformas ligados. A utilização do PEPPOL não substitui a obrigação de recorrer a uma PA para as trocas de faturas abrangidas pelo mandato francês. Não considere uma ligação PEPPOL, por si só, como prova de que as obrigações francesas de troca e de comunicação de dados estão cumpridas.

Para o catálogo de formatos do DocBits, consulte [Formatos, versões e guias por país dos eDocs](../../administration-and-setup/settings/global-settings/document-types/edi/supported-electronic-documents/README.md).

## Contexto técnico histórico

Os seis diagramas e as descrições de API abaixo são mantidos a partir de material anterior sobre PPF/PDP, como contexto técnico histórico. Utilizam a terminologia e a arquitetura anteriores; não descrevem uma opção atual de trocar faturas B2B obrigatórias através do PPF. Verifique as especificações atuais das PA e do serviço público antes de implementar uma integração.

<figure><img src="../../.gitbook/assets/Picture 1.png" alt="Diagrama do ciclo de vida da faturação eletrónica francesa nas fases de preparação, receção, validação e pagamento, com os estados do fornecedor e do comprador"><figcaption><p>Diagrama histórico do ciclo de vida: preparação e emissão, receção, validação/devolução e pagamento, com as etiquetas de estado do fornecedor e do comprador em cada fase.</p></figcaption></figure>

### Modelo histórico de serviço de API

O modelo de API anterior descrevia o acesso às funções disponíveis a partir das ferramentas informáticas implementadas pelas organizações parceiras, através de dois métodos de integração:

* **Sistemas de informação (SI):** as APIs eram descritas como integradas nos sistemas dos emitentes e destinatários de faturas ou dos respetivos operadores de desmaterialização (OD). Algumas APIs destinavam-se a sistemas PDP, oferecendo uma alternativa à integração por EDI.
* **Software de terceiros:** os editores de software podiam acrescentar uma camada de comunicação aos sistemas dos clientes. As referências anteriores a uma ligação ao PPF pertencem a esse modelo histórico e não são uma via atual de troca de faturas.

<figure><img src="../../.gitbook/assets/Picture 6.png" alt="Diagrama de emitente e destinatário a trocar faturas através de portais de serviço OD-PDP e do PPF, com controlo e recuperação de dados"><figcaption><p>Diagrama histórico de interligação: emitente e destinatário ligam-se através de software de terceiros, portais de serviço e blocos OD/PDP em torno do bloco de controlo e recuperação de dados do PPF.</p></figcaption></figure>

### Diagrama histórico de interligação

Este diagrama ilustra o contexto anterior de interligação entre plataformas. A implementação atual tem de seguir os requisitos das PA; não se afirma aqui qualquer requisito geral de que todas as trocas utilizem uma única rede de transporte.

<figure><img src="../../.gitbook/assets/Picture 2.png" alt="Diagrama de controlos de fluxo, fatura e dados de faturação: as submissões do fornecedor passam por controlos técnicos, aplicacionais e funcionais, com rejeições"><figcaption><p>Diagrama histórico de controlos: são apresentadas verificações técnicas, aplicacionais e funcionais/de negócio para submissões manuais, por API e por EDI, juntamente com os resultados inadmissível, rejeitado e recusado.</p></figcaption></figure>

### Ligação histórica por hub

O modelo anterior de hub descrevia uma solução web ou aplicacional em que **o hub fazia chamadas de API em nome dos seus clientes**. Referia uma conta técnica para cada parceiro e uma aplicação no PISTE, mais uma ligação ao PPF para o hub. Estes são detalhes históricos de arquitetura, não um procedimento de integração atual verificado.

<figure><img src="../../.gitbook/assets/Picture 5.png" alt="Diagrama de parceiros com contas técnicas a ligarem-se através de um hub a uma aplicação no PISTE e a uma ligação"><figcaption><p>Diagrama histórico de hub: parceiros com contas técnicas ligam-se através de um hub a uma aplicação no PISTE e a uma ligação.</p></figcaption></figure>

### Referências históricas

O material anterior citava [o calendário e o enquadramento jurídico anteriores](https://www.ey.com/en_gl/technical/tax-alerts/france-revises-schedule-for-adopting-e-invoicing-reform), [as especificações de 2022](https://www.avalara.com/blog/en/europe/2022/09/france-publishes-updated-specifications-for-e-invoicing-and-e-reporting.html), [uma visão geral da reforma de 2025](https://www.avalara.com/blog/en/europe/2025/01/e-invoicing-reform-france.html), [contexto sobre a interligação de plataformas](https://nymus.be/fr/facturation-electronique-en-france/), [contexto sobre o PEPPOL](https://edicomgroup.com/blog/status-of-b2b-electronic-invoicing-in-france) e [contexto sobre a troca de faturas](https://nymus.be/fr/facturation-electronique-en-france/). Estas ligações e os restantes diagramas são mantidos como contexto histórico. Utilize as fontes oficiais acima para as obrigações atuais, incluindo a distinção entre a troca de faturas através de PA e as funções públicas do PPF. A referência anterior ao artigo 91.º da Lei de Finanças de 2024 não estabelece uma opção atual de troca através do PPF.

<figure><img src="../../.gitbook/assets/Picture 3.png" alt="Fluxograma do processo de emissão desde a receção de fluxos EDI e API, passando por controlos de fluxo, aplicacionais e funcionais, até à fatura emitida"><figcaption><p>Fluxograma histórico de emissão: os fluxos EDI e API recebidos passam por controlos de fluxo, aplicacionais e funcionais antes de os dados de faturação serem incorporados; são também apresentados os caminhos de rejeição, os fluxos de saída 1 e 2 e as notificações do ciclo de vida.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/Picture 4.png" alt="Fluxograma do processo de receção desde a receção de fluxos EDI e API, passando por controlos com rejeição ou recusa, até à fatura disponibilizada"><figcaption><p>Fluxograma histórico de receção: os controlos técnicos, aplicacionais e funcionais incluem regras de negócio específicas, com caminhos de rejeição ou recusa; os dados aceites resultam numa fatura recebida e disponibilizada, a par do fluxo 2 do destinatário e das notificações do ciclo de vida.</p></figcaption></figure>
