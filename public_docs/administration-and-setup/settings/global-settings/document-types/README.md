# Tipos de documentos

Um tipo de documento informa ao DocBits que tipo de documento ele está processando (por exemplo, uma fatura ou uma confirmação de pedido) e como: quais campos e colunas de tabela são extraídos, como os valores são corrigidos e verificados, qual layout o revisor vê e quais scripts são executados. Cada tipo de documento é configurado separadamente.

**Onde:** Configurações → Processamento de documentos → Tipos de documentos (grupo **Processamento de documentos** na barra lateral). Você precisa de acesso de administrador.

{% embed url="https://youtu.be/pFz_6tvNlU4" %}
DocBits Document Types Explained: Create, Configure & Assign Processing Settings
{% endembed %}

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207-pt.png" alt="A página Tipos de documentos com a seção Tipos de documento padrão: os cartões Fatura, Nota de Crédito, Nota de entrega, Confirmação do pedido, Contrato e Imposto de retenção total, cada um com o selo Padrão, as chaves Ativar e Extração, uma engrenagem de configurações e links de configuração como Layouts, Campos, Tabelas e Subtipos de documentos"><figcaption><p>A página Tipos de documentos. Cada cartão traz as chaves Ativar e Extração, a engrenagem de configurações e os links de configuração descritos abaixo.</p></figcaption></figure>

## Visão geral

A página Tipos de documentos lista todos os tipos de documento reconhecidos e processados pelo DocBits. Ela é dividida em duas seções:

* **Tipos de documento padrão**: Tipos pré-configurados fornecidos pelo DocBits (por exemplo, Fatura, Nota de crédito, Nota de entrega, Confirmação de pedido, Pedido de compra e Contrato; a lista exata depende da sua organização). Cada cartão traz um selo **Padrão**. Esses tipos não podem ser excluídos. Os tipos que não estão disponíveis para o seu grupo de usuários não são exibidos.
* **Tipos de documentos personalizados**: Tipos que você cria para as suas necessidades de negócio específicas. Um cartão personalizado mostra, além disso, um ícone de lixeira para excluir o tipo. Um tipo personalizado não pode ser renomeado depois de criado.

<figure><img src="../../../../.gitbook/assets/doctypes-custom-overview-20261207-pt.png" alt="A seção Tipos de documentos personalizados da página Tipos de documentos com o botão Novo; cada cartão personalizado mostra as chaves Ativar e Extração, a engrenagem de configurações e um ícone de lixeira"><figcaption><p>A seção Tipos de documentos personalizados. Ao contrário dos tipos padrão, cada cartão personalizado tem um ícone de lixeira.</p></figcaption></figure>

## Controles de cada tipo de documento

Cada cartão de tipo de documento mostra:

| Controle | Descrição |
|---------|-------------|
| **Ativar** | Chave que ativa ou desativa este tipo de documento para processamento. Consulte [Ativar ou desativar um tipo de documento](activation.md). |
| **Extração** | Chave que seleciona o modo de extração, **Flex** ou **Fix**. Ela não liga nem desliga a extração. O modo só pode ser alterado em tipos de documentos personalizados; para os tipos padrão, a alteração é rejeitada com uma mensagem de erro. |
| **Configurações** (ícone de engrenagem) | Abre [Mais configurações](more-settings/README.md) para este tipo de documento, por exemplo Regras de Validação Personalizadas, Regras de Transformação e Detecção de duplicatas. |
| **Excluir** (ícone de lixeira, somente tipos personalizados) | Exclui o tipo de documento personalizado após uma confirmação. Consulte [Excluir um tipo de documento personalizado](#excluir-um-tipo-de-documento-personalizado). |

## Links de configuração

Sob as chaves Ativar e Extração, cada cartão traz links para as áreas de configuração desse tipo de documento. **Layouts**, **Campos**, **Tabelas**, **Treinamento de modelo** e **Subtipos de documentos** são sempre exibidos. **Regras de Validação**, **Regras de Transformação**, **Roteiros**, **E-Doc** e **Registros** aparecem apenas quando o recurso correspondente está ativado para o tipo ou para a organização, portanto um cartão pode mostrar menos links do que a lista abaixo.

| Link | O que você configura | Guia |
|------|--------------------|-------|
| **Layouts** | Onde os campos ficam na imagem do documento na visualização de validação. | [Construtor de Layout](layout-manager/README.md) |
| **Campos** | Os campos de dados que o DocBits extrai deste tipo de documento. | [Campos](fields/README.md) |
| **Tabelas** | As colunas da tabela de itens de linha. | [Colunas da tabela](table-columns/README.md) |
| **Regras de Validação** | Suas próprias regras para valores que precisam estar corretos antes de um documento poder ser exportado. | [Regras de Validação Personalizadas](custom-validation-rules.md) |
| **Regras de Transformação** | Etapas que corrigem os valores após a extração e antes da validação. | [Regras de Transformação](transformation-rules/README.md) |
| **Roteiros** | Scripts executados enquanto um documento é processado. | [Scripts](script/README.md) |
| **Treinamento de modelo** | Os dados de treinamento e o modelo deste tipo de documento. | [Treinamento de modelo](model-training/README.md) |
| **E-Doc** | Padrões de documentos eletrônicos, como XRechnung, ZUGFeRD, EDI e FatturaPA. | [E-Docs](edi/README.md) |
| **Subtipos de documentos** | Subcategorias deste tipo de documento, por exemplo uma por modelo de fornecedor. | [Subtipos de documentos](document-sub-types.md) |
| **Registros** | Uma entrada para cada avaliação de uma regra de validação, de transformação ou de seleção de layout, incluindo o rastreamento da condição. | [Registros](custom-validation-rules.md#logs) |

## Regras de Validação Personalizadas

As regras de validação personalizadas são regras que **você** escreve para um único tipo de documento. Elas verificam valores que as verificações padrão de campos não cobrem, por exemplo um número de identificação fiscal do fornecedor exigido apenas para faturas alemãs acima de 250 EUR, ou uma data de vencimento que não pode ser anterior à data da fatura. Cada regra tem uma condição que decide se ela se aplica, uma verificação que precisa ser verdadeira e uma gravidade que decide se uma violação bloqueia o documento (Erro) ou apenas exibe uma mensagem (Aviso).

Duas coisas a saber antes de usá-las:

* As regras são ativadas **por tipo de documento**, não para toda a organização. Abra a engrenagem de configurações do cartão, abra o painel **Regras de Validação Personalizadas** e ative a chave. O cartão passa então a mostrar o link **Regras de Validação**.
* Enquanto a chave estiver ativada, as verificações de valores integradas (valor total = líquido + imposto e as verificações dos valores das linhas) são substituídas pelas suas regras. Recrie como regras as verificações em que você confia antes de ativá-la.

O link no cartão abre a lista de regras do tipo de documento, na qual você cria, ativa, edita, testa e exclui regras.

{% hint style="info" %}
Para copiar uma regra em vez de recriá-la, siga [Duplicar uma regra de validação personalizada](duplicate-a-custom-validation-rule.md).
{% endhint %}

[Regras de Validação Personalizadas](custom-validation-rules.md) explica todo o fluxo de trabalho: ativação, a lista de regras, os três níveis (campo de cabeçalho, linha da tabela, tabela inteira), as verificações (Obrigatório, Fórmula, Padrão, Intervalo, Comparar campos, Valores permitidos, Lista de valores), a etapa de condição [Condições da regra (Aplica-se quando)](rule-conditions-applies-when.md), o teste de uma regra com um documento, os [Registros](custom-validation-rules.md#logs) de execução, receitas prontas para usar e a solução de problemas.

## Campos e informações obrigatórias

O link **Campos** de um cartão abre a configuração de campos do tipo de documento: grupo, nome técnico do campo, rótulo exibido, obrigatório, somente leitura, oculto e os limites de OCR e de Match Score. Um rótulo exibido legível é uma configuração separada do nome técnico do campo; alterá-lo não cria um novo campo. Marcar um campo como obrigatório significa que um valor deve ser informado. Isso não inventa um valor ausente e não garante uma extração correta. Consulte [Campos](fields/README.md) e [Adicionar e editar campos](fields/adding-and-editing-fields.md).

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/pt.mp4" %}
Configurando os campos de um tipo de documento
{% endembed %}

[Ver com legendas](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/pt.html)

Antes de usar em produção uma configuração alterada, teste-a com documentos representativos.

## Criar um tipo de documento personalizado

1. Role até a seção **Tipos de documentos personalizados**.
2. Clique em **+ Novo**.
3. Digite um nome claro para o novo tipo de documento. O nome pode conter letras, dígitos, espaços, hifens e sublinhados. O DocBits converte os espaços em sublinhados e o nome em maiúsculas, e ele não pode coincidir com um tipo padrão ou personalizado existente. O nome não pode ser alterado depois.
4. Conclua as etapas de configuração oferecidas para o modo de extração, os campos, os grupos e as eventuais tabelas pretendidos.
5. Depois de terminar, ative **Ativar** no novo cartão. **Um novo tipo de documento fica inativo por padrão** e não processa nenhum documento até que você o ative.

O treinamento de modelo e a configuração da extração são independentes do simples salvamento de um indicador de campo obrigatório.

## Excluir um tipo de documento personalizado

Somente os tipos de documentos personalizados podem ser excluídos. Os tipos padrão não têm ícone de lixeira.

1. No cartão do tipo personalizado, clique no ícone de lixeira.
2. Confirme a caixa de diálogo **Tem certeza?** com **Excluir**. Não há como desfazer na interface.

<figure><img src="../../../../.gitbook/assets/doctypes-delete-dialog-20261207-pt.png" alt="A caixa de diálogo de confirmação Tem certeza? Confirme sua seleção! com os botões Cancelar e Excluir sobre a página Tipos de documentos"><figcaption><p>A exclusão de um tipo personalizado pede uma confirmação. Cancelar deixa o tipo inalterado.</p></figcaption></figure>

A exclusão remove o tipo junto com seus grupos de campos, campos, regras de validação de campos, tabelas e colunas de tabela. Ela não verifica se existem documentos desse tipo, e os documentos existentes não são alterados nem removidos. Desative o tipo em vez de excluí-lo se você só quer interromper o processamento, pois desativar mantém toda a configuração (consulte [Ativar ou desativar um tipo de documento](activation.md)).

{% hint style="info" %}
Consulte [Configurar um tipo de documento](../../../setup/document-types/) para ver as instruções detalhadas de configuração.
{% endhint %}
