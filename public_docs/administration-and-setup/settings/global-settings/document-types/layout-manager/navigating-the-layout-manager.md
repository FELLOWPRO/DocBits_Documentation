# Navegando no Construtor de Layout

Use o **Construtor de Layout** para organizar os grupos e os campos que as pessoas veem num documento. Os exemplos usam o tipo de documento **Fatura**.

## Abrir o layout de Fatura

1. Acesse **Configurações → Processamento de documentos → Tipos de documentos**.
2. Encontre a Fatura e selecione **Layouts** na linha de links sob o nome dela.
3. Na lista de layouts, selecione **Edit** no layout em que quer trabalhar. Um layout **System default** mostra **View** em vez de **Edit** e abre somente para leitura.

O link **Layouts** sempre abre **Layouts & Selection Rules**. Se **Manage Layouts** estiver desligado para o tipo de documento, os layouts abrem no construtor baseado na origem; veja [Origin Layouts](../../../../setup/document-types/origin-layouts.md). Se você abrir um endereço do construtor sem um layout, o DocBits leva você de volta à lista: um layout só é criado quando você seleciona **New layout**.

<figure><img src="../../../../../.gitbook/assets/layout-builder-document-types-pt.png" alt="Lista de tipos de documento com o cartão da Fatura e o link Layouts"><figcaption><p>Abra <strong>Layouts</strong> no cartão da Fatura.</p></figcaption></figure>

O cabeçalho do construtor mostra o nome do layout com um ícone de lápis para renomeá-lo (um layout precisa de um nome para ser salvo), o **Tipo de documento** e o **Tipo de layout** do layout.

Escolha outro **Tipo de documento** ou **Tipo de layout** para passar a um layout desse tipo. Se a sua organização tiver exatamente um layout do tipo de destino, ele abre. Se tiver vários, o DocBits pede que você escolha um (**Escolha um layout**). Se ainda não tiver nenhum, ele pergunta se você quer criá-lo: **Copy default** copia o layout padrão do sistema e **Create empty** começa com um layout vazio. O novo layout recebe o nome do tipo de documento e do tipo de layout. As alterações não salvas são verificadas primeiro, veja [Salvar e aplicar alterações](save-and-apply-changes.md).

<figure><img src="../../../../../.gitbook/assets/layout-builder-choose-layout-20261207-pt.png" alt="Caixa de diálogo Escolha um layout para Fatura – Aprovação com a lista dos layouts existentes e as datas de edição"><figcaption><p>A caixa de diálogo <strong>Escolha um layout</strong> aparece quando existem vários layouts do tipo de destino.</p></figcaption></figure>

## Trabalhar com os três separadores do painel

O painel à esquerda tem três separadores: **Estrutura**, **Campos** e **Elementos**. O Construtor de Layout abre em **Campos**.

**Estrutura** mostra o layout em árvore, na mesma ordem em que os grupos e os campos aparecem no documento. Expanda um grupo pela seta para ver os campos que ele contém. A caixa de pesquisa filtra a árvore, e selecionar uma linha seleciona o mesmo elemento no canvas.

<figure><img src="../../../../../.gitbook/assets/layout-builder-structure-tab-pt.png" alt="Construtor de Layout com o separador Estrutura aberto: a árvore de grupos expandida em Delivery Details com o campo Supplier ID selecionado, o layout da Fatura no canvas e o painel Propriedades à direita"><figcaption><p>A árvore de Estrutura, o canvas e o painel Propriedades.</p></figcaption></figure>

**Campos** lista todos os campos que o tipo de documento oferece, organizados pelos seus grupos. O contador ao lado do nome de um grupo indica quantos dos seus campos já estão colocados, por exemplo **4/14**. Cada campo que já está no layout tem um visto verde. Os três botões por baixo da caixa de pesquisa filtram a lista: o ícone de lista mostra todos os campos, o ícone de círculo apenas os que ainda não estão no layout e o ícone de olho apenas os ocultos.

<figure><img src="../../../../../.gitbook/assets/layout-builder-fields-tab-pt.png" alt="Separador Campos do Construtor de Layout com os três botões de filtro em ícone, o grupo INVOICE DETAIL aberto com o contador 4/14 e os campos já colocados, a cinzento e com visto"><figcaption><p>Filtre os campos e arraste para o canvas os de que precisa.</p></figcaption></figure>

Ao lado de cada rótulo, a lista mostra o nome técnico do campo em cinza (abreviado se for longo; passe o rato sobre o campo para vê-lo por inteiro). O painel **Propriedades** também o mostra, e você pode configurar o próprio campo nas [Configurações de Campos](../fields/configuring-field-properties-1.md).

**Elementos** contém os blocos que você arrasta para o canvas: **Grupos**, com os grupos deste layout, e **Elementos de formulário**. Os elementos de formulário dependem do ecrã:

- Layouts de **Field Validation**: Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes, Button, Extracted Tables, Invoice Buttons, Vertex Panel, QR Code Fields e Sub Group.
- Layouts de **Approval**, **Reject** e **Review**: uma paleta diferente, com PO Tables, Quote Compare Lines, Auto Accounting, Document Approver, Second Approver, Notes e Button.

Os nomes destes elementos aparecem em inglês na interface em português.

<figure><img src="../../../../../.gitbook/assets/layout-builder-elements-tab-pt.png" alt="Separador Elementos do Construtor de Layout com a secção Grupos a listar os grupos da Fatura e a secção Elementos de formulário a listar os doze elementos de formulário"><figcaption><p>As paletas Grupos e Elementos de formulário.</p></figcaption></figure>

## Colocar e organizar elementos

- Arraste um campo de **Campos**, ou um elemento de **Elementos**, para o grupo onde deve aparecer. Os campos já colocados ficam assinalados com um visto no separador **Campos**.
- Arraste um campo dentro de um grupo ou entre grupos para alterar a ordem.
- O **+** acima do canvas adiciona um grupo vazio; o ícone de JSON ao lado cria um grupo a partir de uma definição em JSON.
- No cabeçalho de um grupo pode mudar o nome do grupo em **Título do grupo**, copiar o JSON dele, mover o grupo para baixo ou para cima, ou eliminá-lo. Use a alça de arrastar à direita do cabeçalho para deslocar o grupo.
- Selecione um campo no canvas para abrir as propriedades dele à direita. A pequena barra de ferramentas que aparece por baixo do campo selecionado remove-o do layout.

## O painel Propriedades

O painel à direita está sempre aberto e acompanha o elemento que selecionou. As configurações dele estão organizadas em **Mostrar**, **Comportamento**, **Valores e listas** e **Automação**, mais **Bordas e espaçamento** para grupos e separadores horizontais e **Tabela** para elementos de tabela; só são exibidas as seções que se aplicam ao elemento selecionado. **Mostrar** contém o rótulo, o nome do campo e a **Largura do elemento em porcentagem**, que você define com os valores predefinidos 25, 33, 50, 66, 75 e 100. Veja [Configurando Propriedades de Campos](configuring-field-properties.md) para cada uma das opções.

As configurações de validação, OCR e correspondência pertencem ao próprio campo e não ao layout: configure-as nas [Configurações de Campos](../fields/configuring-field-properties-1.md) separadas.

## Pré-visualizar e salvar

O canvas mostra o layout tal como ficará no documento. Use os separadores **Layout principal** e **Tabela** para alternar entre a página e a tabela de itens, e **Documento** para abrir o documento de exemplo ao lado do canvas. Veja [Usando a Pré-visualização do Modelo](using-the-template-preview.md).

Selecione **Salvar** no cabeçalho quando terminar (ou pressione **Ctrl+S**). Veja [Salvar e Aplicar Alterações](save-and-apply-changes.md) para a verificação antes de salvar, desfazer e refazer, os botões de JSON, as configurações de layout e, no construtor baseado na origem, os modelos padrão e a aplicação de um layout às origens.
