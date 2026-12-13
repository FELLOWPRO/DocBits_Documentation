# Adicionar e editar campos

Adicione um campo quando um tipo de documento precisar de um valor que o DocBits não extrai por padrão, por exemplo uma referência específica do cliente ou um encargo. Um novo campo aparece na lista de campos do tipo de documento, onde você define as suas propriedades. O campo é criado assim que você salva a caixa de diálogo.

## Adicionar um campo

1. Abra **Configurações → Processamento de documentos → Tipos de documentos** e selecione **Campos** no cartão do tipo de documento.
2. No grupo ao qual o campo pertence (por exemplo, *Detalhes da fatura*), clique em **Criar campo**. A caixa de diálogo **Detalhes do campo do documento** é aberta.
3. Preencha a caixa de diálogo:

<figure><img src="../../../../../.gitbook/assets/s150-docbits_add_field_with_charges_1-pt.png" alt="Caixa de diálogo Detalhes do campo do documento com Nome, Título e Selecione o tipo de campo" width="375"><figcaption><p>A caixa de diálogo Detalhes do campo do documento.</p></figcaption></figure>

| Entrada | Significado |
| --- | --- |
| **Nome** | Nome técnico do campo. Deve começar com uma letra e pode conter apenas letras, dígitos e sublinhados (sem espaços nem outros caracteres especiais), no máximo 64 caracteres, e deve ser único. **Não pode ser alterado depois que o campo é criado.** |
| **Título** | O nome que os usuários veem na interface. |
| **Selecione o tipo de campo** | O tipo de dados: Quantia, String, Data, Número, Boolean, Moeda, Dropdown, LOV, Barcode, Lista suspensa do usuário ou Grupo suspenso. **Não pode ser alterado depois que o campo é criado.** |
| **Select List of Values** | Obrigatório para o tipo **Dropdown**: a lista que fornece as opções. |
| **Código de barras** e **Padrão de código de barras** | Para o tipo **Barcode**: o tipo de código de barras e o padrão a ler. O padrão é obrigatório. |
| **Habilitar elemento de cobrança** | Opcional. Mapeia o campo para um elemento de custeio, para que o valor seja repassado como encargo. Quando marcado, **Selecione o mapeamento de custos** é obrigatório. Veja [Novos campos com encargos](new-fields-with-charges.md). |

<figure><img src="../../../../../.gitbook/assets/field-create-type-list-20261207-pt.png" alt="Caixa de diálogo Detalhes do campo do documento com a lista Selecione o tipo de campo aberta: Quantia, String, Data, Número, Boolean, Moeda, Dropdown, LOV, Barcode, Lista suspensa do usuário e Grupo suspenso"><figcaption><p>A lista de tipos de campo.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-dropdown-20261207-pt.png" alt="Caixa de diálogo Detalhes do campo do documento com o tipo Dropdown e o campo adicional Select List of Values"><figcaption><p>O tipo <strong>Dropdown</strong> adiciona <strong>Select List of Values</strong>.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-barcode-20261207-pt.png" alt="Caixa de diálogo Detalhes do campo do documento com o tipo Barcode e os campos adicionais Código de barras e Padrão de código de barras"><figcaption><p>O tipo <strong>Barcode</strong> adiciona <strong>Código de barras</strong> e <strong>Padrão de código de barras</strong>.</p></figcaption></figure>

Os tipos **Lista suspensa do usuário** e **Grupo suspenso** são armazenados como campos de texto que oferecem usuários ou grupos de usuários para seleção.

4. Clique em **Salvar**. O campo é criado imediatamente e aparece no seu grupo; você não precisa de **Salvar configurações** para a criação em si. **Voltar** fecha a caixa de diálogo sem criar o campo. Se o campo não puder ser criado, a caixa de diálogo informa que o nome do campo já existe; verifique as regras de nome acima.

## Definir as propriedades de um campo

As propriedades de um campo, como **Obrigatório**, **Somente leitura**, **Escondido**, **Forçar validação**, **Usar IA** e os limites de **OCR** e **PONTUAÇÃO DE CORRESPONDÊNCIA**, não fazem parte da caixa de diálogo. Você as define na linha do campo na lista de campos. Veja [Configurar as propriedades dos campos](configuring-field-properties-1.md) e [Definir validação e pontuação de correspondência](setting-validation-and-match-score.md).

## Editar um campo

Não existe uma caixa de diálogo de edição para um campo existente. O nome que os usuários veem é um campo de entrada na célula **Campos** da linha; altere-o ali e clique em **Salvar configurações**. O nome técnico e o tipo de dados não podem ser alterados. Se um campo tiver o nome ou o tipo errado, crie um novo campo e deixe de usar o antigo; os campos que você criou podem ser excluídos com o ícone de lixeira na linha, depois de confirmar a pergunta de segurança (os campos padrão são bloqueados). Verifique os layouts e as regras que usam um campo antes de excluí-lo.

## Grupos

**Criar novo grupo** no cabeçalho da página pede um **Nome** (sem espaços) e um **Título** e cria o grupo imediatamente. Um grupo criado por você pode ser excluído com o ícone de lixeira no seu cabeçalho; os grupos padrão não. Para mover campos entre grupos, marque-os na primeira coluna e escolha **Reatribuir Grupo de Campo**.

Mais sobre a lista de campos e a pesquisa está em [Campos](README.md).

**Onde adiciono um campo?** · [Campos e regras](../../../../../practice/50-cases.md#set-3) · [Consultoria júnior · configurar notas de crédito](../../../../../practice/50-cases.md#chat-2)
