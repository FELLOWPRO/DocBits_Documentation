# Configuração do ZUGFeRD

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
Tutorial de e-fatura do DocBits: processar XRechnung / ZUGFeRD (Factur-X), validar dados e automatizar fluxos de trabalho
{% endembed %}

As faturas ZUGFeRD funcionam de imediato: a configuração padrão está sempre ativa. Altere-a somente se os arquivos dos seus fornecedores trouxerem valores em locais que o padrão não lê ou se você precisar de um campo adicional na tela de validação. Esta página explica onde alterar as três etapas de configuração de um formato ZUGFeRD e como colocar uma alteração em produção com segurança. Para a lista de campos que o DocBits lê por padrão, veja a [visão geral do ZUGFeRD](README.md).

## Versões suportadas

O DocBits suporta as versões 1.0, 2.0, 2.1, 2.2, 2.3, 2.3.2, 2.4 e 2.5 do ZUGFeRD (CII e UBL), cada uma com as suas próprias entradas de E-Doc. Veja a [tabela de versões](README.md#versões-suportadas-do-zugferd) e o [guia da Alemanha](../supported-electronic-documents/germany.md) para detalhes.

## Abrir a configuração

1. Acesse **Configurações → Processamento de documentos → Tipos de documentos → Fatura**.
2. Clique em **E-Doc**. A lista mostra todos os formatos de documentos eletrônicos disponíveis, agrupados por país.
3. Abra a versão do ZUGFeRD que você quer alterar. Cada versão tem as três etapas **Transformation**, **Preview** e **Extraction Paths**.

## Qual etapa devo alterar?

| Etapa | O que faz | Altere quando |
| --- | --- | --- |
| **Transformation** | Lê o XML dentro do PDF e salva os valores em uma estrutura XML nova e mais simples. | Um valor está em um local que o padrão não lê, ou você quer derivar um valor. |
| **Preview** | Produz uma visualização legível do documento. | Somente para o **Factur-X**. Os documentos ZUGFeRD usam o PDF original como visualização. |
| **Extraction Paths** | Preenche os campos do DocBits na tela de validação, por exemplo a tabela da fatura. | Você quer outro valor XML em um campo do DocBits existente ou que um novo campo seja preenchido. |

## Alterar uma etapa com segurança

As três etapas seguem o mesmo padrão. Um rascunho nunca afeta documentos em produção até que você o ative.

1. Abra a etapa (**Transformation**, **Preview** ou **Extraction Paths**).
2. Crie um novo rascunho com o **ícone de lápis** e selecione o rascunho.
3. Crie um novo campo ou modifique um existente (veja as observações específicas de cada etapa abaixo).
4. Clique em **Salvar**. Salvar armazena apenas um rascunho.
5. Teste o rascunho com o painel de teste do **Preview** e um documento representativo enviado.
6. Ative o rascunho com a **marca de verificação**.

{% hint style="warning" %}
Após a ativação, a nova versão é usada para todos os futuros documentos ZUGFeRD deste formato na sua organização. Teste antes com uma fatura e uma nota de crédito representativas.
{% endhint %}

### Transformation

Na transformação, você define o caminho que localiza um valor no arquivo XML e o salva em uma nova estrutura, o que facilita o acesso posterior aos dados.

Se você adicionar ou renomear valores aqui, deverá usar os **caminhos XML recém-criados**, e não os originais, no **Preview** e nos **Extraction Paths**.

### Preview

O preview é usado somente para o **Factur-X** e não para o ZUGFeRD; o ZUGFeRD usa o PDF original. Para o Factur-X, ele gera uma versão legível do documento que você pode personalizar com HTML. Se você alterou a Transformation, referencie os novos caminhos XML no layout do preview.

### Extraction Paths

Os Extraction Paths preenchem a tela de validação, como a tabela da fatura ou os campos configurados no layout da fatura.

* O lado esquerdo é o **ID do campo do DocBits**. Você encontra os IDs em **Configurações → Processamento de documentos → Tipos de documentos → Fatura → Campos**.
* O lado direito é o **caminho para o valor** criado na Transformation.

## Regras efetivas e ativação

As regras específicas da organização têm prioridade sobre os padrões do formato eDoc detectado. Verifique a Transformation ativa e qual nó fornece `invoice_type` no XML transformado; o caminho depende do formato. Um Preview renderizado não comprova o tipo de documento armazenado. Veja o [guia de resolução de problemas de classificação](../credit-note-recognized-as-invoice.md) para os códigos 381/261, scripts posteriores e salvaguardas de reprocessamento.
