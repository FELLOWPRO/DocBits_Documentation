# Utilizar a pré-visualização do modelo

O Layout Builder mostra o seu layout numa área de edição (canvas) e pode apresentar ao lado o **documento de exemplo** em que o layout foi construído. O documento de exemplo é a página de teste do modelo: permite verificar onde fica cada campo e grupo numa página real antes de guardar seja o que for.

Os exemplos usam o tipo de documento **Invoice** e um dos seus layouts de **Field Validation**. Para chegar ao construtor, consulte [Navegar no Layout Builder](navigating-the-layout-manager.md); em resumo:

1. Aceda a **Settings → Document Processing → Document Types**.
2. Encontre **Invoice** e selecione **Layouts** no cartão. Abre **Layouts & Selection Rules**.
3. Selecione **Edit** no layout que pretende verificar. Para ver um layout **System**, clone-o primeiro — os layouts de sistema abrem só para leitura.

O construtor tem três áreas: o painel à esquerda com os separadores **Structure**, **Fields** e **Elements**, a área de edição ao centro e o painel **Properties** à direita. O cabeçalho mostra o nome do layout juntamente com os seletores **Document Type** e **Layout type**.

<figure><img src="../../../../../.gitbook/assets/template-preview-builder-overview-en-20261102.png" alt="O Layout Builder de um layout Field Validation de Invoice: o painel esquerdo com os separadores Structure, Fields e Elements, a área de edição ao centro com os separadores Main layout e Table e o botão Document, e o painel Properties à direita."><figcaption><p>O Layout Builder: estrutura e campos à esquerda, a área de edição do layout ao centro, propriedades à direita (interface em inglês).</p></figcaption></figure>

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

<figure><img src="../../../../../.gitbook/assets/template-preview-document-upload-en-20261102.png" alt="O painel Document do Layout Builder com a área de carregamento aberta: o cabeçalho do painel com os botões zoom in, zoom out, upload e close, e uma zona de largar identificada como Drag and Drop file(s) here com um botão Upload."><figcaption><p>Substituir o documento de exemplo no painel Document (interface em inglês).</p></figcaption></figure>

## Adicionar elementos e ajustar campos

- O separador **Elements** lista os **Groups** do layout e a paleta **Form Elements** — Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes e outros. Arraste um elemento para a área de edição para o adicionar.

<figure><img src="../../../../../.gitbook/assets/template-preview-form-elements-en-20261102.png" alt="O separador Elements do painel esquerdo do Layout Builder com a secção Groups e a paleta Form Elements, a listar Text, Label, Check Box, Horizontal Separator, Multi Check Box e Table Of Checkboxes."><figcaption><p>O separador Elements: grupos do layout e a paleta Form Elements (interface em inglês).</p></figcaption></figure>

- O painel **Properties**, à direita, mostra as definições do campo selecionado em quatro secções: **Display**, **Behaviour**, **Values & lists** e **Automation**. O nome técnico do campo aparece acima destas secções. As opções disponíveis estão descritas em [Configurar propriedades dos campos](configuring-field-properties.md).

<figure><img src="../../../../../.gitbook/assets/template-preview-field-properties-en-20261102.png" alt="O Layout Builder com o campo Invoice number selecionado na área de edição e o respetivo painel Properties à direita, com o nome do campo invoice_id e as secções Display, Behaviour, Values and lists e Automation."><figcaption><p>O painel Properties de um campo selecionado (interface em inglês).</p></figcaption></figure>

## Guardar as alterações

A área de edição e o documento de exemplo mostram o estado atual do layout — não guardam nada por si só. Selecione **Save** na barra superior quando a disposição lhe parecer correta; até lá, as alterações existem apenas no construtor. O que a gravação faz e como um layout chega aos documentos que o usam está descrito em [Guardar e aplicar alterações](save-and-apply-changes.md).
