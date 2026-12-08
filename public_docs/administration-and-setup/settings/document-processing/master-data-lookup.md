---
description: Consultar, pesquisar, importar e manter os dados mestres que o DocBits utiliza para validar documentos, e controlar durante quanto tempo as ordens de compra fechadas são conservadas.
---

# Pesquisar Dados Mestres

**Pesquisar Dados Mestres** (inglês: **Lookup Master Data**) é o local onde vê e mantém os dados de referência com os quais o DocBits compara os valores extraídos dos documentos: fornecedores, ordens de compra, receções de mercadorias e as suas próprias listas. Dados mestres corretos tornam fiáveis o PO matching, a validação de fornecedores e o preenchimento automático de campos. Abra a página em **Configurações → Processamento de Documentos → Pesquisar Dados Mestres** (grupo **Processamento de Documentos** da barra lateral). A página está disponível apenas para administradores.

<figure><img src="../../../../.gitbook/assets/master-data-overview-20261207-pt.png" alt="Página Pesquisar Dados Mestres com os grupos Dados de entrada do BOD, Dados da API do ERP, Importado e Dados Mestres do DocBits à esquerda e a tabela Fornecedor com pesquisa, Ações e paginação à direita"><figcaption><p>A página <strong>Pesquisar Dados Mestres</strong>: os quatro grupos de dados à esquerda (<strong>Dados de entrada do BOD</strong>, <strong>Dados da API do ERP</strong>, <strong>Importado</strong>, <strong>Dados Mestres do DocBits</strong>) e a tabela <strong>Fornecedor</strong> à direita. Os valores da tabela estão ocultados.</p></figcaption></figure>

Páginas relacionadas no mesmo menu: [Lista de Valores](list-of-values.md) e [Gerenciamento de regras](rule-manager/README.md).

## Fontes de dados

O painel esquerdo agrupa os seus dados mestres em quatro categorias. Cada grupo contém uma tabela por tipo de dados mestres.

| Fonte | O que contém | O que pode fazer |
|-------|--------------|------------------|
| **Dados de entrada do BOD** | Dados recebidos do seu ERP como mensagens BOD: Fornecedor, Contas De Fornecedores, Ordem De Compra, Cabeçalho Do Pedido De Compra, Purchase_order_address, Receber Entrega e Linhas De Recebimento De Entrega. | Consultar e pesquisar. O conteúdo é preenchido pela importação BOD, consulte [Importar dados mestres](../../../infor-integration-and-configuration/importing-customer-master-data/README.md). |
| **Dados da API do ERP** | Dados dos seus próprios endpoints de API ([Dados Mestres Personalizados](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)). | O ícone de engrenagem só aparece quando o módulo **Custom Master Data** está ativo (**Configurações → Processamento de Documentos → Módulos → Integração de documentos**). Abre a caixa de diálogo **Dados Mestres Personalizados** com **Criar modelo** e **Criar ponto final**. |
| **Importado** | Tabelas que carrega por si como ficheiros CSV. | Clique em **+** para abrir a caixa de diálogo **Carregar CSV** (veja abaixo). |
| **Dados Mestres do DocBits** | Dados mestres mantidos dentro do DocBits, por exemplo Supplier_item_number_mapping_2 e Customer_item_alias. | Consultar e pesquisar. |

## Tabela de dados

Ao selecionar uma tabela, esta abre-se à direita. Os separadores podem ser fechados e reordenados com arrastar e largar.

* **Pesquisar por coluna** e **Procurar Texto** — escolha uma coluna (a lista contém todas as colunas da tabela) e introduza o texto a procurar. Use esta função para descobrir os nomes exatos das colunas de uma tabela.
* **Cabeçalhos das colunas** — ordene com as setas; o menu da coluna oferece outras opções.
* **Paginação** — controlos para a primeira, anterior, seguinte e última página.
* **Ações** — menu com quatro entradas:

<figure><img src="../../../../.gitbook/assets/master-data-actions-menu-20261207-pt.png" alt="Menu Ações de uma tabela de dados mestres com Baixar como CSV, Atualizar alias, Ocultar colunas vazias e Atualizar rótulo de coluna personalizado"><figcaption><p>O menu <strong>Ações</strong> de uma tabela.</p></figcaption></figure>

  * **Baixar como CSV** — exporta a tabela.
  * **Atualizar alias** — escolha uma tabela (**Select Table**) e introduza um **Alias**, um nome de apresentação, para que os usuários reconheçam a tabela.
  * **Ocultar colunas vazias** — oculta as colunas sem valores, o que facilita a leitura de tabelas largas.
  * **Atualizar rótulo de coluna personalizado** — atribui um cabeçalho com significado às colunas genéricas (por exemplo Custom Field 1 / `custom_field_1`). Isto altera apenas a etiqueta apresentada, não os dados.

## Carregar um ficheiro CSV

Use **+** junto a **Importado** para carregar a sua própria tabela.

<figure><img src="../../../../.gitbook/assets/master-data-upload-csv-20261207-pt.png" alt="Caixa de diálogo Carregar CSV com Tipo de dados, Arquivo, Delimitador, Sobre Conflito, Substituir tudo e Gerar ID automaticamente"><figcaption><p>A caixa de diálogo <strong>Carregar CSV</strong> com as predefinições: delimitador <code>;</code> e <strong>Sobre Conflito</strong> REPLACE.</p></figcaption></figure>

| Campo | Significado | Predefinição |
|-------|-------------|--------------|
| **Tipo de dados** | A tabela para a qual os dados são carregados. | – |
| **Arquivo** | O ficheiro CSV a carregar. | – |
| **Delimitador** | Caractere que separa as colunas no ficheiro (`;` ou `,`). Escolha o que o seu ficheiro utiliza, caso contrário as colunas não são separadas corretamente. | `;` |
| **Sobre Conflito** | O que acontece quando já existe uma linha com o mesmo ID. **REPLACE** substitui a linha existente; **IGNORE** mantém a linha existente e adiciona apenas as novas. | REPLACE |
| **Substituir tudo** | Elimina os dados existentes da tabela antes do carregamento, de modo que a tabela fique depois exatamente com o conteúdo do ficheiro. Use apenas para atualizações completas; os dados antigos não podem ser restaurados. | Desativado |
| **Gerar ID automaticamente** | Deixa o DocBits criar os IDs das linhas em vez de os ler do ficheiro. | Desativado |

## Configurações

Clique em **Configurações** (ícone de engrenagem) no canto inferior esquerdo do painel de fontes de dados. Não existe botão de guardar: cada alteração é guardada de imediato.

<figure><img src="../../../../.gitbook/assets/master-data-settings-20261207-pt.png" alt="Separador Configurações com o interruptor BOD do fornecedor e o Assistente para Exclusão de Pedidos de Compra com a lista Excluir pedido de compra após aberta"><figcaption><p>O separador <strong>Configurações</strong> com a lista <strong>Excluir pedido de compra após</strong> aberta. Nada foi selecionado.</p></figcaption></figure>

### BOD do fornecedor

**Permitir sincronização de várias contas de fornecedores** — controla o que acontece quando um BOD de fornecedor contém vários elementos `<FinancialParty>` (normalmente porque o fornecedor tem vários IBAN ou contas bancárias).

* **Ativado**: todas as entradas `<FinancialParty>` são guardadas, para que vários atributos financeiros possam ser armazenados para o fornecedor.
* **Desativado** (predefinição): apenas o último elemento `<FinancialParty>` é guardado; os anteriores (por exemplo IBAN adicionais) são ignorados.

A configuração aplica-se aos BOD importados após a alteração. Ative-a apenas se validar com várias contas bancárias por fornecedor.

### Assistente para Exclusão de Pedidos de Compra

**Excluir pedido de compra após** — mantém os seus dados de ordens de compra reduzidos ao remover automaticamente ordens de compra antigas e fechadas.

* **Opções**: 90D, 180D, 1 ano, 2, 3, 4 ou 5 anos.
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
