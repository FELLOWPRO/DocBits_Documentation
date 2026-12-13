# AI Model

## Visão geral

A definição **AI Model** permite definir qual o modelo de IA usado por predefinição para a **extração de campos** e a **extração de tabelas** durante o processamento de documentos.\
A escolha do modelo afeta a qualidade da extração, o tempo de processamento e o custo em tokens. Os custos dependem das condições da sua subscrição.

## Como aceder

1.  Navegue para **Settings** → **Document Processing** → **Classification and Extraction** → **General**

    <figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/site-complete-global-ai-model-options-en.png" alt="A secção Extraction das definições de Classification and Extraction com o menu AI Model aberto"><figcaption><p><em>Imagem · inglês</em> — O menu <strong>AI Model</strong> nas definições de Extraction.</p></figcaption></figure>
2.  Expanda **Extraction** e localize a definição **AI Model**.



## Opções de modelo de IA

O menu atual oferece **Full**, **Fast**, **Nexus**, **Nexus Flash**, **Auto** e **Auto Nexus**. São nomes de níveis de produto, não nomes de modelos de fornecedores. As opções disponíveis, os modelos subjacentes e os custos em tokens podem mudar, por isso consulte as condições da sua subscrição para os custos atuais.

| Opção | Quando usar |
| --- | --- |
| **Full** | Layouts complexos em que a qualidade da extração é o mais importante; verifique o tempo de processamento e o custo. |
| **Fast** | Documentos do dia a dia em que a rapidez conta; o nome não é garantia para todos os documentos. |
| **Nexus** | Nível alternativo; compare-o com a mesma amostra de documentos antes de mudar. |
| **Nexus Flash** | Variante mais rápida do nível Nexus; verifique a qualidade e a latência nos seus layouts. |
| **Auto** | O DocBits seleciona um nível automaticamente; verifique os resultados e os custos. |
| **Auto Nexus** | Seleção automática dentro dos níveis Nexus; verifique os resultados e os custos. |

As regras exatas de seleção das opções automáticas não são descritas aqui. Antes de mudar o modelo, execute a mesma amostra de documentos representativos com cada candidato.

Quando o modelo de extração atual não tem sobreposição, a sua definição de modelo recorre à configuração da organização. Um valor específico do fornecedor não definido não significa universalmente Fast. Compare uma amostra fixa antes de mudar de modelo; uma mudança de modelo por si só não garante validação de campos, conciliação com encomendas, aprovação ou exportação bem-sucedida.



## Tabela de atribuição de modelos de IA

O **ecrã de validação** oferece um ponto de entrada para o modelo específico do fornecedor. A sua sobreposição é guardada para a organização e o modelo de extração atual (`tfidf_id`); não atualiza incondicionalmente todos os modelos nem documentos históricos do mesmo fornecedor.\
\
Para mais informações, consulte a documentação correspondente [aqui](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md).

A tabela de atribuição resume as preferências de extração relacionadas com o modelo. As colunas variam conforme a versão do produto; use os cabeçalhos atuais para inspecionar a associação de fornecedor, o modelo, as opções de extração e as informações de auditoria:

* **Supplier ID** – O identificador único do fornecedor
* **AI Model** – O nível configurado para esta entrada de modelo
* **Use Structured Extraction (AI)**, quando presente – A preferência de extração estruturada desta entrada
* **E-Text** – Indica se a funcionalidade E-Text está ativa
* **Created By / Modified By / Created On / Modified On** – Quem definiu a entrada e quando
* **Action** – Contém a opção para eliminar a entrada



### Eliminar entrada: remover sobreposições do modelo

Antes de um administrador eliminar uma entrada, deve identificar o respetivo modelo de extração e todas as preferências que contém. A eliminação pode remover várias sobreposições do modelo, não apenas a definição de modelo:

1.  Clique nos três pontos na coluna **Action**, junto à entrada do fornecedor, e selecione **Delete**.


2.  Aparece uma caixa de confirmação — confirme que pretende eliminar a entrada.



Após a eliminação, o processamento seguinte lê a configuração da organização aplicável e os valores de recurso para este modelo. Outros modelos associados ao mesmo fornecedor podem manter sobreposições independentes. A eliminação não reprocessa automaticamente documentos históricos.

## Definições e sobreposições

O Structured Output é uma definição separada do nível de modelo. Altere-a em **More options** no documento; a confirmação guarda a sobreposição e reinicia esse documento. Os indicadores na lista de definições são só de leitura. Eliminar uma entrada de preferência pode remover várias sobreposições de uma vez. Consulte [Structured Output para tabelas](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
