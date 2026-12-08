---
description: Configurar um modelo de dados mestres personalizado ou um endpoint de API no DocBits.
---

# Dados Mestres Personalizados

Os Dados Mestres Personalizados (inglês: Custom Master Data) permitem ligar o DocBits a um dos seus próprios endpoints de API e usar os dados devolvidos como dados mestres — por exemplo a sua própria tabela de fornecedores ou de artigos — a par dos dados que o DocBits mantém por si. Antes de começar, prepare com o administrador de integração o URL da API, os dados de autenticação e um exemplo de resposta.

## Ativar os Dados Mestres Personalizados

Os Dados Mestres Personalizados são um módulo. Para os ativar, aceda a **Configurações → Processamento de Documentos → Módulos → Document Integration** e ative o interruptor **Custom Master Data** na secção **Document type configuration**.

<div align="left"><figure><img src="../../.gitbook/assets/site-extra-modules-document-integration-pt.png" alt="Módulos de integração de documentos: scripts, digitalização, códigos de barras e dados mestres personalizados. A etiqueta Select do seletor de códigos de barras mantém-se em inglês na versão ilustrada."><figcaption><p>O interruptor Custom Master Data na secção Document type configuration de Document Integration</p></figcaption></figure></div>

Para mais informações sobre os módulos, consulte [Módulos](../../administration-and-setup/settings/document-processing/module/README.md).

## Abrir a caixa de diálogo Custom Master Data

Com o módulo ativo, aceda a **Configurações → Processamento de Documentos → Pesquisar Dados Mestres**. Na lista de grupos de dados mestres, à esquerda, clique no ícone de **definições** junto a **Dados da API do ERP** para abrir a caixa de diálogo **Dados Mestres Personalizados**. O ícone de mais junto a **Importado** serve para carregar ficheiros CSV, não para endpoints de API.

<div align="left"><figure><img src="../../.gitbook/assets/site-extra-master-data-overview-pt.png" alt="Página Pesquisar Dados Mestres com a lista de grupos de dados mestres à esquerda"><figcaption><p>Pesquisar Dados Mestres — o ícone de definições junto a Dados da API do ERP abre a caixa de diálogo Custom Master Data</p></figcaption></figure></div>

A caixa de diálogo lista as suas tabelas de dados mestres personalizados com **Nome**, **Mode**, **Método** e **Tipo De Corpo**, e oferece duas formas de adicionar uma nova:

- **Criar modelo** — define uma predefinição reutilizável que pode escolher ao criar endpoints.
- **Criar ponto final** — liga uma tabela de dados mestres que o DocBits preenche a partir da sua API.

<div align="left"><figure><img src="../../.gitbook/assets/custom-master-data-dialog-20261207-pt.png" alt="Caixa de diálogo Dados Mestres Personalizados com os botões Criar modelo e Criar ponto final e a lista de endpoints existentes"><figcaption><p>A caixa de diálogo Dados Mestres Personalizados com Criar modelo e Criar ponto final</p></figcaption></figure></div>

Cada ligação existente tem quatro ações de linha:

* **Edit** abre a configuração do endpoint.
* **Trigger Endpoint** executa a chamada à API imediatamente, em vez de esperar pela próxima consulta automática.
* **Clear data** elimina todos os registos do conjunto de dados, incluindo registos de outras fontes, como um carregamento CSV. A configuração do endpoint é mantida, pelo que pode acioná-lo novamente; até lá, as consultas que usam o conjunto de dados não devolvem resultados.
* **Delete** remove a ligação do DocBits. A fonte de dados do seu lado não é alterada.

## Criar um template

Clique em **Create Template** para definir uma predefinição que pode reutilizar em vários endpoints. Os templates são geridos na página **Create Preset** (**Configurações → Pesquisar Dados Mestres → Create Preset**).

O primeiro passo é **Select Preset**: escolha se a predefinição deve usar o ficheiro **ION API** da sua organização ou **OAUTH2**. Com ION API, carrega o ficheiro JSON ION API da organização no ecrã seguinte; com OAUTH2, introduz as credenciais ao configurar a predefinição.

<div align="left"><figure><img src="../../.gitbook/assets/DocBits_CMD_7.png" alt="Página Create Preset com o passo Select Preset a oferecer ION API e OAUTH2" width="375"><figcaption><p>Create Preset — Select Preset: ION API ou OAUTH2</p></figcaption></figure></div>

No passo **Configure Preset**, atribua um nome à predefinição sem espaços, escolha o tipo de corpo e o método do pedido, e introduza o URL base e o URL da chamada à API. Os restantes separadores descrevem a própria chamada:

- **Params** — parâmetros de consulta como pares chave/valor.
- **Headers** — campos de cabeçalho HTTP como pares chave/valor.
- **Authorization** — o tipo de autenticação e os respetivos dados JSON; o campo de carregamento aceita um ficheiro JSON de autenticação.
- **Body** — o corpo do pedido, enviado nos métodos que o utilizam.

Continue com **Select Tabledata Path** e **Create Table with Response**, como descrito abaixo para um endpoint, e termine com **Done**. A predefinição guardada aparece depois no passo **Select Preset** do assistente de endpoints.

## Criar um endpoint

Clique em **Create Endpoint** para ligar uma tabela de dados mestres. O assistente tem quatro passos.

### Passo 1 — Select Preset

Escolha o ponto de partida: **Blank** para configurar tudo por si, **ION API** para preencher previamente a autenticação a partir do ficheiro ION API da sua organização, **OAUTH2** para preencher previamente a autenticação OAuth2, ou um dos seus templates guardados.

<div align="left"><figure><img src="../../.gitbook/assets/DocBits_CMD_10.png" alt="Página Create com o passo Select Preset a oferecer Blank, ION API, OAuth2 e templates guardados" width="375"><figcaption><p>Create Endpoint — Select Preset: Blank, ION API, OAuth2 ou um template guardado</p></figcaption></figure></div>

### Passo 2 — Configure API Endpoint

Introduza um **Endpoint Name** sem espaços; este nome passa a ser o nome da sua tabela de dados mestres.

Ative **Dynamic Lookup Population Based on Document Fields** se a consulta deve depender do documento em processamento. O DocBits preenche então marcadores na chamada à API — no URL, nos parâmetros de consulta ou nos cabeçalhos — com valores do documento atual, de modo que a chamada possa devolver dados que correspondam a esse documento.

Selecione o **Body Type** e o **Method** da chamada e introduza o **Base URL**. Os separadores abaixo descrevem a chamada:

- **Params** — parâmetros de consulta como pares chave/valor; com a população dinâmica da consulta, os valores podem provir de campos do documento.
- **Headers** — campos de cabeçalho HTTP como pares chave/valor, adicionados com **Add New**.
- **Authorization** — o tipo de autenticação e os respetivos dados JSON. Os tipos disponíveis dependem da predefinição selecionada.
- **Body** — o corpo do pedido nos métodos que o enviam. **Beautify** formata o JSON para facilitar a leitura.

<div align="left"><figure><img src="../../.gitbook/assets/DocBits_CMD_8.png" alt="Passo Configure API Endpoint com Endpoint Name, Dynamic Lookup Population Based on Document Fields, Body Type, Method, Base URL e os separadores Params, Headers, Authorization e Body" width="375"><figcaption><p>Create Endpoint — Configure API Endpoint</p></figcaption></figure></div>

Use **Continue** para avançar; **Back** regressa ao passo anterior sem perder as suas entradas.

### Passo 3 — Select Tabledata Path

Introduza o **JSON path**, em notação de pontos, do campo da resposta da API que contém os dados da tabela. A página mostra a resposta da API ao lado dos dados extraídos, para que possa verificar se o caminho seleciona as entradas corretas. Para mais informações sobre a notação de pontos, consulte [Writing JSONPath expressions](https://docs.hevodata.com/sources/engg-analytics/streaming/rest-api/writing-jsonpath-expressions/).

### Passo 4 — Create Table with Response

Mapeie os valores da resposta para as colunas que pretende criar: introduza um nome para a coluna e o valor correspondente da resposta e clique em **Add**. Use **Test Extraction** para verificar se o DocBits lê os valores esperados antes de guardar.

Por fim, clique em **Done** para que a sua nova tabela de dados mestres seja criada e preenchida.

<div align="left"><figure><img src="../../.gitbook/assets/DocBits_CMD_9.png" alt="Mapeamento dos valores da resposta para as colunas da tabela" width="375"><figcaption><p>Create Table with Response — mapear os valores da resposta para colunas</p></figcaption></figure></div>

Para ajuda na procura e utilização dos dados mestres após a configuração, consulte [Pesquisar Dados Mestres](../../administration-and-setup/settings/document-processing/master-data-lookup.md).
