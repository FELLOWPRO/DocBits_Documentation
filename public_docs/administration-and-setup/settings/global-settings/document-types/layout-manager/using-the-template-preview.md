# Utilizar a pré-visualização do modelo

O Layout Builder mostra o seu layout numa área de edição (canvas) e pode apresentar ao lado o **documento de exemplo** em que o layout foi construído. O documento de exemplo é a página de teste do modelo: permite verificar onde fica cada campo e grupo numa página real antes de guardar seja o que for.

Os exemplos usam o tipo de documento **Invoice** e um dos seus layouts de **Field Validation**. Para chegar ao construtor, consulte [Navegar no Layout Builder](navigating-the-layout-manager.md); em resumo:

1. Aceda a **Settings → Document Processing → Document Types**.
2. Encontre **Invoice** e selecione **Layouts** no cartão. Abre **Layouts & Selection Rules**.
3. Selecione **Edit** no layout que pretende verificar. Para ver um layout **System**, clone-o primeiro — os layouts de sistema abrem só para leitura.

O construtor tem três áreas: o painel à esquerda com os separadores **Structure**, **Fields** e **Elements**, a área de edição ao centro e o painel **Properties** à direita. O cabeçalho mostra o nome do layout juntamente com os seletores **Document Type** e **Layout type**.

<figure><img src="../../../../../.gitbook/assets/layout-builder-builder-20270101-pt.png" alt="A estrutura aparece à esquerda da área de trabalho e as propriedades à direita." width="750"><figcaption><p>A estrutura aparece à esquerda da área de trabalho e as propriedades à direita.</p></figcaption></figure>

## A área de edição: Main layout e Table

Dois separadores ficam acima da área de edição:

- **Main layout** — os campos e grupos do layout. Aqui arrasta campos entre grupos ou reordena-os.
- **Table** — a área de tabela do layout, com **AI Extracted table**, **Extracted table** e **PO Tables**. O interruptor ao lado do nome do separador ativa ou desativa esta área.

Ao selecionar um campo na área de edição, as suas definições abrem no painel **Properties**, à direita.

## Mostrar o documento de exemplo

Selecione **Document** na barra de separadores da área de edição. O documento de exemplo abre num painel **Document** que desliza sobre a coluna Properties:

- O painel mostra as páginas do documento de exemplo, com as áreas do layout desenhadas por cima.
- As **miniaturas de página** junto à página: uma pequena imagem por página do documento de exemplo. Selecione uma miniatura para mudar a pré-visualização e as áreas desenhadas para essa página.
- **Zoom in** e **zoom out** no cabeçalho do painel aumentam ou diminuem a página.
- **Close** (o × no cabeçalho do painel) oculta o painel e volta a mostrar a coluna Properties.

O documento de exemplo continua disponível enquanto edita: organize o layout na área de edição e confira o resultado com a página real no painel.

### Substituir o documento de exemplo

Selecione **Upload** (o botão com a seta para cima) no cabeçalho do painel. O painel muda para uma área de carregamento: largue um PDF em **Drag and Drop file(s) here** ou selecione **Upload** para escolher um ficheiro. O DocBits lê as imagens das páginas do ficheiro carregado, pelo que a pré-visualização mostra sempre um documento real.

Mantenha como exemplo um documento típico do tipo que está a configurar, para que o que vê corresponda ao aspeto dos documentos em produção. O botão de carregamento não é oferecido nos layouts **System** de leitura apenas.

<figure><img src="../../../../../.gitbook/assets/layout-builder-upload-20270101-pt.png" alt="Arraste um ficheiro de exemplo para o painel do documento ou utilize o botão de carregamento." width="712"><figcaption><p>Arraste um ficheiro de exemplo para o painel do documento ou utilize o botão de carregamento.</p></figcaption></figure>

## Adicionar elementos e ajustar campos

- O separador **Elements** lista os **Groups** do layout e a paleta **Form Elements** — Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes e outros. Arraste um elemento para a área de edição para o adicionar.

<figure><img src="../../../../../.gitbook/assets/layout-builder-elements-20270101-pt.png" alt="O separador de elementos mostra os grupos e, por baixo, os elementos de formulário disponíveis." width="300"><figcaption><p>O separador de elementos mostra os grupos e, por baixo, os elementos de formulário disponíveis.</p></figcaption></figure>

- O painel **Properties**, à direita, mostra as definições do campo selecionado em quatro secções: **Display**, **Behaviour**, **Values & lists** e **Automation**. O nome técnico do campo aparece acima destas secções. As opções disponíveis estão descritas em [Configurar propriedades dos campos](configuring-field-properties.md).

<figure><img src="../../../../../.gitbook/assets/layout-builder-field-20270101-pt.png" alt="O número da fatura está selecionado. À direita aparece o nome técnico do campo, invoice_id." width="750"><figcaption><p>O número da fatura está selecionado. À direita aparece o nome técnico do campo, invoice_id.</p></figcaption></figure>

## Guardar as alterações

A área de edição e o documento de exemplo mostram o estado atual do layout — não guardam nada por si só. Selecione **Save** na barra superior quando a disposição lhe parecer correta; até lá, as alterações existem apenas no construtor. O que a gravação faz e como um layout chega aos documentos que o usam está descrito em [Guardar e aplicar alterações](save-and-apply-changes.md).
