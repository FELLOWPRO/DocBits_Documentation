---
description: "Diagnostique e corrija o tipo de documento das notas de crédito eletrónicas sem perder os mapeamentos específicos da organização."
---

# Nota de crédito eletrónica reconhecida como fatura

Uma nota de crédito eletrónica pode aparecer como **Invoice** mesmo que o XML original contenha um código de nota de crédito. Verifique a configuração efetiva antes de considerar que se trata de um defeito do produto. Uma **TRANSFORMATION** específica da organização tem prioridade sobre a predefinição desse formato eDoc. Assim, uma constante como `<INVOICE_TYPE>Invoice</INVOICE_TYPE>` pode sobrepor-se à classificação predefinida.

## Resposta curta

1. **Causa:** o código de tipo no XML original indica nota de crédito (por exemplo, `381`), mas a Transformation ativa da sua organização escreve o tipo `Invoice` como valor fixo.
2. **Onde:** **Definições → Processamento de documentos → Tipos de documento → Fatura → E-Doc**, formato do documento afetado, passo **Transformação**.
3. **O que fazer:** abra a versão ativa, altere a condição de classificação num **rascunho**, teste-o com uma nota de crédito e uma fatura e só depois ative o rascunho. Os detalhes seguem abaixo.

Esta página destina-se a administradores que mantêm as regras de E-Doc. As secções técnicas (códigos de tipo, XPath, ferramentas MCP) destinam-se à pessoa que edita as regras.

## Verificar a classificação das notas de crédito eletrónicas

O vídeo mostra uma verificação apenas de leitura no DocBits, usando FACTURX 1.0.05 / ZUGFeRD 2.1 como exemplo. Os mapeamentos e as versões podem variar na sua organização. Verifique sempre a Transformation ativa do formato detetado. A interface pode ser ligeiramente diferente da do vídeo; os passos abaixo seguem a administração de E-Doc atual, descrita em [Documentos eletrónicos e configuração de EDI](README.md).

A folha de estilos de exemplo apresentada no vídeo contém ramos para os códigos 381 e 389. Verifique na Transformation real quais os códigos preservados pela sua versão; a lista geral de códigos não comprova a sua cobertura em todos os mapeamentos históricos.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_credit_note/v2/pt.mp4" %}

[Verificar a classificação das notas de crédito eletrónicas](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_credit_note/v2/pt.mp4)

[WebVTT](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_credit_note/v2/pt.vtt)

## Verificar o código do documento

Consulte o código do tipo no XML original, e não apenas no PDF ou no título do documento. A localização depende da sintaxe XML. O CII utiliza `ExchangedDocument/TypeCode`; o UBL utiliza `InvoiceTypeCode` ou `CreditNoteTypeCode`. Tenha em conta os espaços de nomes XML ao verificar um XPath.

| Código | Significado | Verificação da classificação |
| --- | --- | --- |
| `380` | Fatura comercial | Invoice |
| `381` | Nota de crédito | Credit Note |
| `261` | Nota de crédito emitida por autofaturação | Credit Note no mapeamento predefinido (FACTURX/ZUGFeRD) |
| `383` | Nota de débito | Não mapear para Credit Note apenas por ajustar uma fatura |
| `384` | Fatura corrigida | Não mapear para Credit Note apenas por corrigir uma fatura |

O mapeamento predefinido de notas de crédito FACTURX/ZUGFeRD inclui **381 e 261**. Um requisito de negócio que mencione apenas o código 381 não faz dos códigos 383 ou 384 códigos de nota de crédito. Confirme qualquer desvio pretendido com o responsável pela integração contabilística.

## Identificar onde o valor muda

1. **Identifique o formato real.** Abra **Definições → Tipos de documento → Fatura → E-Doc**. Abra o país e selecione o formato detetado para o documento afetado, por exemplo, **FACTURX** em Alemanha. Um PDF ZUGFeRD pode conter XML Factur-X; verificar as regras de outro formato não explica o comportamento deste documento.
2. **Verifique a origem efetiva e a versão.** Abra o cartão **Transformação**. O menu pendente de versões no cabeçalho mostra as versões e o respetivo estado. Registe a versão ativa e a sua origem (predefinida ou específica da organização). Um rascunho mais recente não está necessariamente ativo. Para um documento histórico, identifique a origem e a versão utilizadas naquele processamento; a versão ativa atual pode ser diferente. Compare a versão da organização com a predefinida; não pressuponha que está a ser utilizada a predefinição.
3. **Examine o XML transformado.** Para FACTURX/ZUGFeRD, procure `INVOICE_TYPE` no XSLT efetivo. Para um código original 381, uma saída fixa de `<INVOICE_TYPE>Invoice</INVOICE_TYPE>` constitui um problema de configuração. Teste a transformação proposta e examine a saída; o resultado pretendido para uma nota de crédito é `Credit Note`. Preserve todos os outros mapeamentos específicos de que a organização necessita.
4. **Verifique os Extraction Paths.** Confirme que o campo do DocBits com o ID `invoice_type` lê o nó de classificação pretendido no **XML transformado**. FACTURX/ZUGFeRD utiliza frequentemente `INVOICE_TYPE`; XRechnung pode manter `TypeCode` (CII), `InvoiceTypeCode` ou `CreditNoteTypeCode` (UBL). Examine a origem efetiva e a saída antes de escolher um caminho. Após uma reestruturação do XML, os caminhos que apontavam para o ficheiro original podem deixar de ser válidos. Consulte o [guia de Extraction Paths](edi/edi-extraction-paths-file-guide.md).
5. **Verifique o processamento posterior.** Examine os scripts que podem atribuir um valor a `invoice_type` e compare o campo guardado, o painel e o conteúdo da exportação. Uma transformação correta, por si só, não garante que um script posterior mantenha o valor. Uma **Preview** renderizada mostra a apresentação; não comprova a classificação guardada.

**Opcional: com um assistente de IA (MCP).** Se a sua equipa utiliza o DocBits com Claude ou Codex, toda a verificação pode ser feita com as ferramentas descritas em [Configurar o DocBits com Claude ou Codex](../../../../../advanced-functions-and-tools/docbits-mcp/configuration-with-claude-or-codex.md). Estas mostram a origem e a versão ativa de uma regra, permitem pré-visualizar uma Transformation candidata e testam a configuração atualmente ativa (não um rascunho inativo).

## Corrigir e ativar em segurança

1. Registe a versão atualmente ativa e conserve o respetivo código-fonte para poder repor essa versão.
2. Edite a versão a partir do menu pendente de versões. Editar uma versão ativa ou já utilizada cria uma cópia de **rascunho**. Altere a condição de classificação ou o caminho de extração identificado no diagnóstico. Evite substituir toda a transformação para corrigir apenas um campo.
3. Guarde o rascunho (**Ctrl + S**). Guardar um rascunho **não** o ativa.
4. Teste o rascunho numa organização de desenvolvimento ou de teste com documentos representativos: códigos 380 e 381. Inclua 261, 383 e 384 quando o formato detetado e o seu fluxo de trabalho os aceitarem. Verifique a classificação, os montantes e os restantes campos personalizados. Compare os resultados com os da versão ativa.
5. Quando as verificações forem bem-sucedidas, ative o rascunho a partir do menu pendente de versões. Confirme que a versão pretendida apresenta agora o estado **Active**. A ativação é um passo distinto de guardar ou testar um rascunho.
6. Processe um novo documento de teste. Verifique o valor guardado de `invoice_type`, o painel, os montantes e a exportação para **Infor ERP / SAP** ou para o seu sistema de destino. Mantenha a versão anterior disponível para reposição.

{% hint style="warning" %}
Não reponha as regras de uma organização para as predefinições sem antes comparar e preservar as personalizações necessárias. Não reinicie documentos históricos em massa. Um reinício elimina os dados extraídos e os registos de exportação e pode repetir o processamento de aprovação ou de exportação. Verifique o estado de exportação, as aprovações e as alterações manuais de cada documento antes de decidir como o reprocessar.
{% endhint %}

## Verificar o sinal dos montantes separadamente

A classificação e o sinal dos montantes são verificações relacionadas. A opção [Set Negative Sign for Credit Notes](../../../document-processing/module/set-negative-sign-for-credit-notes.md) está ativada por predefinição, mas pode ser desativada. Quando está ativa, guarda os montantes das notas de crédito como valores negativos. Verifique a definição efetiva da organização e a convenção de sinais do sistema recetor; não deduza o tipo de documento apenas pelo sinal.

Se o resultado continuar incorreto com o código-fonte ativo verificado, conserve o XML original, o formato detetado, os IDs das versões, a saída transformada, o mapeamento de extração e quaisquer alterações efetuadas por scripts posteriores para análise pelo suporte. Estes elementos permitem determinar se a discrepância resulta da configuração ou se exige uma investigação adicional do produto.
