# Novos campos com encargos

Alguns valores de um documento não são itens de linha comuns: frete, uma sobretaxa de combustível, uma taxa adicional. O DocBits pode capturá-los em um **campo próprio** e mapear esse campo para um **elemento de custeio**, para que o valor chegue ao seu ERP como o encargo correto e não como uma linha genérica.

Esta página mostra como adicionar esse campo a um tipo de documento. Os campos em geral são descritos em [Campos](README.md) e [Adicionar e editar campos](adding-and-editing-fields.md).

## Passo 1: abrir as configurações de campos do tipo de documento

1. Acesse **Configurações → Processamento de documentos → Tipos de documentos**.
2. No cartão do tipo de documento, clique em **Campos**.

A página **Configurações de campos** desse tipo de documento é aberta. No topo estão os controles deslizantes **OCR** e **PONTUAÇÃO DE CORRESPONDÊNCIA** e **Restaurar padrões**, e abaixo deles os campos, agrupados por área do documento: *Detalhes da fatura*, *Detalhes do pagamento*, *Pedido de compra* e assim por diante. Cada grupo tem o seu próprio botão **Criar campo**.

<figure><img src="../../../../../.gitbook/assets/s150-docbits_fields_overview-pt.png" alt="A página de configurações de campos de um tipo de documento"><figcaption><p>Os grupos de campos de um tipo de documento, cada um com o seu próprio botão Criar campo</p></figcaption></figure>

Cada linha é um campo. Ao lado do nome do campo você encontra os interruptores **OBRIGATÓRIO**, **Somente leitura**, **Escondido** e **FORÇAR VALIDAÇÃO**, a escolha **Usar IA** e os limites de **OCR** e **PONTUAÇÃO DE CORRESPONDÊNCIA**.

## Passo 2: criar o campo e habilitar o encargo

1. Clique em **Criar campo** no grupo ao qual o novo campo pertence, por exemplo *Detalhes da fatura*.
2. Na caixa de diálogo **Detalhes do campo do documento**, informe o **Nome**, o nome técnico do campo. Ele deve começar com uma letra, pode conter apenas letras, dígitos e sublinhados (no máximo 64 caracteres), deve ser único e não pode ser alterado depois.
3. Informe o **Título**, o nome que os usuários veem na interface.
4. Escolha o tipo de dados em **Selecione o tipo de campo**. Ele também não pode ser alterado depois que o campo é criado.
5. Marque **Habilitar elemento de cobrança**. A lista **Selecione o mapeamento de custos** é exibida.
6. Escolha o tipo de encargo ao qual o valor pertence. O mapeamento de custos é obrigatório quando o elemento de cobrança está marcado.

<figure><img src="../../../../../.gitbook/assets/s150-docbits_add_field_with_charges_2-pt.png" alt="A caixa de diálogo Detalhes do campo do documento com Habilitar elemento de cobrança marcado"><figcaption><p>Marcar Habilitar elemento de cobrança abre a lista de mapeamento de custos</p></figcaption></figure>

{% hint style="info" %}
A lista de elementos de custeio não faz parte das configurações de campos: ela vem dos seus dados mestre e só é preenchida quando a extração de tabelas para elementos de custeio está ativada para a sua organização. Os encargos que você quer mapear devem estar configurados antes de criar o campo: veja [Extração de tabela para elemento de custeio](../../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md).
{% endhint %}

## Passo 3: salvar

1. Clique em **Salvar** na caixa de diálogo. O campo é criado imediatamente e aparece no seu grupo; **Voltar** fecha a caixa de diálogo sem criá-lo.
2. **Salvar configurações** só é necessário para alterações posteriores nas linhas de campos.

A partir daí, o campo é extraído com o documento e carrega o seu tipo de encargo.

## Efeito e limites

* O valor do campo é repassado com o tipo de encargo que você selecionou, em vez de como uma linha genérica. Os elementos de custeio vêm dos seus dados mestre; se a lista estiver vazia, configure-os primeiro (veja a dica acima).
* O nome e o tipo de dados não podem ser alterados depois. Escolha o mapeamento de custos com cuidado ao criar o campo.

A edição de campos, grupos, pesquisa, **OCR** e **PONTUAÇÃO DE CORRESPONDÊNCIA** por campo e **Configurações de dados mestre** estão descritos em [Campos](README.md) e [Adicionar e editar campos](adding-and-editing-fields.md).
