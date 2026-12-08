---
description: Consultar, pesquisar, importar e manter os dados mestres que o DocBits utiliza para validar documentos, e controlar durante quanto tempo as ordens de compra fechadas são conservadas.
---

# Pesquisar Dados Mestres

**Pesquisar Dados Mestres** (inglês: **Lookup Master Data**) é o local onde vê e mantém os dados de referência com os quais o DocBits compara os valores extraídos dos documentos: fornecedores, ordens de compra, receções de mercadorias e as suas próprias listas. Dados mestres corretos tornam fiáveis o PO matching, a validação de fornecedores e o preenchimento automático de campos. Abra a página em **Configurações → Processamento de Documentos → Pesquisar Dados Mestres** (grupo **Processamento de Documentos** da barra lateral). A página está disponível apenas para administradores.

<figure><img src="../../../.gitbook/assets/site-extra-master-data-overview-pt.png" alt="Consulta de dados mestres: fontes e tabela de fornecedores com valores ocultos."><figcaption><p>Consulta de dados mestres: fontes e tabela de fornecedores com valores ocultos.</p></figcaption></figure>

Páginas relacionadas no mesmo menu: [Listas de valores](list-of-values.md) e [Gestão de regras](rule-manager/README.md).

## Fontes de dados

O painel esquerdo agrupa os seus dados mestres em quatro categorias. Cada grupo contém uma tabela por tipo de dados mestres.

| Fonte | O que contém | O que pode fazer |
|-------|--------------|------------------|
| **Dados de entrada do BOD** | Dados recebidos do seu ERP como mensagens BOD: Supplier, Supplier Accounts, Purchase Order, Purchase Order Header, Purchase_order_address, Receive Delivery e Receive Delivery Lines. | Consultar e pesquisar. O conteúdo é preenchido pela importação BOD, consulte [Importar dados mestres](../../../infor-integration-and-configuration/importing-customer-master-data/README.md). |
| **Dados da API do ERP** | Dados dos seus próprios endpoints de API ([Dados Mestres Personalizados](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)). | O ícone de engrenagem só aparece quando o módulo **Custom Master Data** está ativo (**Configurações → Processamento de Documentos → Módulos → Integração de documentos**). Abre a caixa de diálogo **Custom Master Data** com **Create Template** e **Create Endpoint**. |
| **Importado** | Tabelas que carrega por si como ficheiros CSV. | Clique em **+** para abrir a caixa de diálogo **Upload CSV** (veja abaixo). |
| **Dados Mestres do DocBits** | Dados mestres mantidos dentro do DocBits, por exemplo Supplier_item_number_mapping_2 e Customer_item_alias. | Consultar e pesquisar. |

## Tabela de dados

Ao selecionar uma tabela, esta abre-se à direita. Os separadores podem ser fechados e reordenados com arrastar e largar.

* **Pesquisar por coluna** e **Search String** — escolha uma coluna (a lista contém todas as colunas da tabela) e introduza o texto a procurar. Use esta função para descobrir os nomes exatos das colunas de uma tabela.
* **Cabeçalhos das colunas** — ordene com as setas; o menu da coluna oferece outras opções.
* **Paginação** — controlos para a primeira, anterior, seguinte e última página.
* **Ações** — menu com quatro entradas:
  * **Download as CSV** — exporta a tabela.
  * **Update alias** — escolha uma tabela (**Select Table**) e introduza um **Alias**, um nome de apresentação, para que os usuários reconheçam a tabela.
  * **Hide Empty Columns** — oculta as colunas sem valores, o que facilita a leitura de tabelas largas.
  * **Update custom column label** — atribui um cabeçalho com significado às colunas genéricas (por exemplo Custom Field 1 / `custom_field_1`). Isto altera apenas a etiqueta apresentada, não os dados.

## Carregar um ficheiro CSV

Use **+** junto a **Importado** para carregar a sua própria tabela.

| Campo | Significado | Predefinição |
|-------|-------------|--------------|
| **Data Type** | A tabela para a qual os dados são carregados. | – |
| **File** | O ficheiro CSV a carregar. | – |
| **Delimiter** | Caractere que separa as colunas no ficheiro (`;` ou `,`). Escolha o que o seu ficheiro utiliza, caso contrário as colunas não são separadas corretamente. | `;` |
| **On Conflict** | O que acontece quando já existe uma linha com o mesmo ID. **REPLACE** substitui a linha existente; **IGNORE** mantém a linha existente e adiciona apenas as novas. | REPLACE |
| **Replace All** | Elimina os dados existentes da tabela antes do carregamento, de modo que a tabela fique depois exatamente com o conteúdo do ficheiro. Use apenas para atualizações completas; os dados antigos não podem ser restaurados. | Desativado |
| **Auto Generate Id** | Deixa o DocBits criar os IDs das linhas em vez de os ler do ficheiro. | Desativado |

## Configurações

Clique em **Settings** (ícone de engrenagem) no canto inferior esquerdo do painel de fontes de dados. Não existe botão de guardar: cada alteração é guardada de imediato.

<figure><img src="../../../.gitbook/assets/site-extra-master-data-settings-pt.png" alt="Configurações de sincronização de fornecedores e conservação de ordens de compra."><figcaption><p>Configurações de sincronização de fornecedores e conservação de ordens de compra.</p></figcaption></figure>

### BOD de fornecedores

**Allow Multiple Supplier Accounts Sync** — controla o que acontece quando um BOD de fornecedor contém vários elementos `<FinancialParty>` (normalmente porque o fornecedor tem vários IBAN ou contas bancárias).

* **Ativado**: todas as entradas `<FinancialParty>` são guardadas, para que vários atributos financeiros possam ser armazenados para o fornecedor.
* **Desativado** (predefinição): apenas o último elemento `<FinancialParty>` é guardado; os anteriores (por exemplo IBAN adicionais) são ignorados.

A configuração aplica-se aos BOD importados após a alteração. Ative-a apenas se validar com várias contas bancárias por fornecedor.

### Assistente de eliminação de pedidos de compra

**Excluir pedido de compra após** — mantém os seus dados de ordens de compra reduzidos ao remover automaticamente ordens de compra antigas e fechadas.

* **Opções**: 3 meses, 6 meses, 1, 2, 3, 4 ou 5 anos (em algumas versões, os dois primeiros aparecem como 90D e 180D).
* **Predefinição**: 6 meses. Aplica-se também a organizações que nunca alteraram a configuração.
* **O que é eliminado**: ordens de compra (e as respetivas linhas) com o estado *fechado*, quando a última alteração à ordem é anterior ao período selecionado. As ordens abertas nunca são eliminadas.
* **Quando**: a verificação é executada automaticamente a cada 12 horas.
* **Efeito**: a eliminação é permanente; as ordens eliminadas não podem ser restauradas e deixam de estar disponíveis para o PO matching.

{% hint style="warning" %}
Escolha um período mais longo do que aquele em que ainda podem chegar faturas para uma ordem. Se uma fatura chegar depois de a respetiva ordem fechada ter sido eliminada, o DocBits não consegue associá-la à ordem.
{% endhint %}

## Vídeos tutoriais

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/pt.mp4" %}
Fontes de dados mestres, listas de valores e configurações de dados mestres no DocBits
{% endembed %}

{% embed url="https://youtu.be/hn_bkeUMxJg" %}
Vídeo tutorial sobre Pesquisar Dados Mestres
{% endembed %}
