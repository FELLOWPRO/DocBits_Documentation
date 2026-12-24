# Itens de linha na exportação

O que acontece à tabela de itens de linha quando um documento é aprovado e exportado depende do método de exportação. Esta página explica quais as colunas que saem do DocBits, quais são obrigatórias e porque é que uma exportação pode mostrar menos linhas do que o ecrã de validação.

## Dois tipos de exportação

Os nomes dos métodos de exportação na tabela são os identificadores técnicos dos tipos de exportação que configura em [Exportação](.). Os métodos JSON/XML (webhook, SFTP) enviam a tabela tal como está. Os métodos Infor enviam o que o DocBits deriva dela para o ERP.

| Método de exportação | O que é enviado para a tabela |
|---|---|
| **webhook**, **watcher**, **sftp**, **infor_sftp** (JSON / XML) | A tabela tal como está no ecrã de validação: todas as [colunas de tabela](../../global-settings/document-types/table-columns/README.md) não ocultas de todas as linhas, com valor, valor formatado e confiança. |
| **infor-m3-cloud**, **infor-m3-toml-cloud**, **infor-idm-***, **infor-gls840-onpremise**, **infor-m3-oc-charges-onpremise** (BODs Infor ERP / SAP) | Não a tabela em bruto. O DocBits constrói a partir dela **linhas de receção** e **linhas de custo** (ver abaixo) e mapeia-as para os campos do BOD com o mapeamento configurado em [Exportação para Infor](../../../../infor-integration-and-configuration/exporting-to-infor/README.md). |

## Linhas de receção e linhas de custo (exportações Infor)

Uma linha de fatura no ERP é ou uma **linha de receção**, que liquida uma receção de ordem de compra, ou uma **linha de custo**, que contabiliza um valor numa conta do razão com dimensões. O DocBits decide por linha de fatura:

* As **linhas de receção** vêm da **correspondência de PO**. Cada linha de fatura que foi associada a uma linha da ordem de compra (Dashboard → PO Match, ou automaticamente com *PO auto match*) torna-se uma linha de receção com o número da ordem de compra, a linha da ordem, a linha de receção e a quantidade e o valor correspondidos. Uma fatura sem correspondência de PO **não tem linhas de receção**; a pré-visualização da exportação mostra então `receipt_lines: []`, o que está correto, não é um bug.
* As **linhas de custo** vêm do **registo contabilístico** que o passo de contabilidade de custos (ou o Auto Accounting) cria: conta do razão, dimensões, valor, quantidade por linha. Uma fatura sem registo contabilístico não tem linhas de custo.
* As **linhas de imposto** são construídas a partir dos valores de imposto do cabeçalho, não da tabela.

Assim, nas exportações Infor, a tabela de itens de linha é a *entrada* da correspondência de PO e da contabilidade; o que o ERP recebe é o resultado desses dois passos. Uma linha que não tem correspondência de PO nem foi contabilizada não chega ao ERP.

{% hint style="warning" %}
Para que a correspondência de PO funcione, a tabela tem de ter as colunas predefinidas **item number, unit price, quantity and total amount**. Se uma delas estiver oculta, o ecrã de validação mostra *Line Item Table is missing Mandatory column for PO* e não é possível construir linhas de receção.
{% endhint %}

## Colunas obrigatórias e a caixa de diálogo de aprovação

Antes de um documento poder ser aprovado, o DocBits verifica a tabela:

1. Todas as colunas marcadas como **Is Required** (**Settings → Document Types → Table Columns**) têm de ter um valor em todas as linhas.
2. Todas as linhas têm de passar a **verificação do total da linha**: `total = quantity × unit price + charges − discount` dentro da tolerância permitida. As regras de validação fornecidas permitem 0,02; a verificação integrada, que é executada quando as regras de validação estão desativadas, permite 0,05 por predefinição. As linhas que falham são assinaladas; a mensagem indica o valor esperado e o valor real.
3. A **soma dos totais das linhas** é comparada com o valor líquido no cabeçalho. Uma diferença gera um aviso, que retém o documento até selecionar **Reconhecer**.

A caixa de diálogo de aprovação lista o que ainda falta. Com **Pular validação de tabela** (Tipos de documentos → Mais configurações), um administrador pode fazer com que a tabela de um tipo de documento seja tratada como válida; os totais das linhas e as colunas obrigatórias deixam então de bloquear o documento, embora as mensagens possam continuar a aparecer nas linhas. As verificações do cabeçalho mantêm-se.

Detalhes das mensagens: [Resolução de Problemas de Extração de Tabelas](../../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md#mensagens-na-tabela).

## Tabela vazia

* As **exportações JSON / XML** omitem uma tabela sem linhas. Se o documento não tiver outra tabela, o JSON padrão contém `tables: []`. O sistema recetor tem de lidar com uma tabela em falta.
* As **exportações Infor** sem linhas de receção nem linhas de custo enviam apenas o cabeçalho e as linhas de imposto. A maioria dos ERPs rejeita uma fatura sem linhas; configure o Auto Accounting ou uma linha de custo predefinida para esses tipos de documento, ou encaminhe-os para uma exportação diferente.
* Um tipo de documento **sem tabela** (nenhuma tabela configurada) nunca envia dados de linhas; isso é o esperado para tipos de documento como confirmações de encomenda, que são correspondidos ao nível do cabeçalho.

## Verificar antes de aprovar

Se o ERP comunicar linhas em falta, verifique primeiro os dois dados de entrada: a linha da fatura teve correspondência com uma linha da ordem de compra ou existe para ela um registo contabilístico? O suporte ou o seu parceiro DocBits também pode ler a pré-visualização da exportação do documento.

Para parceiros com acesso à API ou ao MCP: a ferramenta MCP `get_export_preview(doc_id)` devolve um resumo. Não é o ficheiro enviado ao ERP.

| Parte da pré-visualização | Conteúdo |
| --- | --- |
| `fields` | Os campos de cabeçalho com valor e valor formatado |
| `invoice_data` → `receipt_lines`, `line_charges`, `tax_lines` | Preenchidos apenas a partir de linhas de fatura com correspondência a uma ordem de compra. Sem correspondência, os três estão vazios. |
| `invoice_data` → `header_charges` | Encargos ao nível do cabeçalho que resultam da correspondência com a ordem de compra |
| `invoice_data` → `cost_lines` | A chave está presente, mas sempre vazia para a fatura. O DocBits cria as linhas de custo a partir do registo contabilístico durante a exportação. |
| `debit_note_data`, `credit_note_data` | A mesma estrutura para notas de débito e de crédito. Aqui, `cost_lines` pode estar preenchido, com diferenças da correspondência com a ordem de compra. |

Por isso, `cost_lines` vazio na pré-visualização não prova que falte o registo contabilístico, e `tax_lines` vazio não prova que a exportação não tenha linhas de imposto. A pré-visualização não tem uma entrada `tables`. Para exportações JSON ou XML, leia a tabela com `get_extracted_tables(doc_id)`.

## Páginas relacionadas

* [Exportação](.): configurações e métodos de exportação
* [Colunas da Tabela](../../global-settings/document-types/table-columns/README.md)
* [Exportação para Infor](../../../../infor-integration-and-configuration/exporting-to-infor/README.md): mapeamentos de campos BOD para linhas de receção, de custo e de imposto
