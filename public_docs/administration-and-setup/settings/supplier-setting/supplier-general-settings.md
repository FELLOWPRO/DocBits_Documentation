# Configurações Gerais do Fornecedor

<figure><img src="../../../.gitbook/assets/supplier_general_settings_dbdc838.png" alt="Página Configurações Gerais do Fornecedor com as seis seções"><figcaption><p>Página Configurações Gerais do Fornecedor. De cima para baixo: General (campos de convite adicionais, Status, Agrupamento de IDs de fornecedores), Carregar logotipo, Declaração de Política e Privacidade e Documentos de referência para cadastro de fornecedores.</p></figcaption></figure>

### Visão Geral

A página **Configurações Gerais do Fornecedor** configura o aspeto e o comportamento do portal de fornecedores para os seus fornecedores. Abra-a em **Configurações → Configurações do fornecedor → Configurações gerais do fornecedor**. Está disponível para administradores. Contém seis seções:

* **General** — três módulos que moldam o fluxo de integração de fornecedores:
  * **Campos de convite adicionais do portal do fornecedor**: adicione campos extra ao formulário de registo de fornecedor.
  * **Status**: defina os estados do fluxo pelos quais um fornecedor pode passar e quem pode aprovar cada um.
  * **Agrupamento de IDs de fornecedores**: agrupe vários IDs de fornecedor para serem tratados como um único fornecedor.
* **Carregar logotipo** — o logotipo da empresa mostrado no portal de fornecedores e nos e-mails de convite.
* **Declaração de Política e Privacidade** — a sua declaração de política e privacidade para o portal de fornecedores, mostrada como PDF.
* **Documentos de referência para cadastro de fornecedores** — documentos de referência que os fornecedores podem ver durante o registo.

As seções só fazem sentido depois de o módulo **Supplier Portal** estar ativado; consulte [Portal de fornecedores](../../setup/supplier-portal/README.md) para saber como o ativar.

### Campos de convite adicionais do portal do fornecedor

Por padrão, os fornecedores registam-se com os campos padrão do layout de fornecedor. Esta seção permite pedir adicionalmente campos dos seus dados mestres de fornecedor (por exemplo **Número de IVA**, **Website**, **IBAN** ou **Contact Person**) durante o registo.

1. Ative o interruptor **Campos de convite adicionais do portal do fornecedor**.
2. Na lista suspensa **Campos** que aparece, selecione um ou mais campos. A lista contém os campos definidos para o tipo de dados mestres de fornecedor; se estiver vazia, os campos dos dados mestres de fornecedor ainda não foram configurados na sua organização.
3. A seleção é salva automaticamente. Os fornecedores convidados passam a ver os campos selecionados no formulário de registo.

### Status

A seção **Status** define o fluxo por que passa o registo de um fornecedor. O painel da esquerda lista todos os estados por ordem; o painel da direita configura o estado que você seleciona. Para saber como diferem os estados de ativação, convite, registo e aprovação, consulte [Portal do Fornecedor — Compreender acesso e estados](../../setup/supplier-portal/README.md#compreender-acesso-e-estados).

* **Reordenar estados**: arraste um estado pela pega à sua esquerda. A nova ordem é salva automaticamente.
* **Selecionar um estado**: clique num estado da lista para o carregar no painel **CONFIGURAR STATUS**. Os estados integrados estão bloqueados: o seu nome e as definições de aprovação não podem ser alterados e não podem ser excluídos.
* **Nome do status**: escreva um nome para criar um novo estado personalizado (quando nenhum está selecionado) ou renomear o estado personalizado selecionado.
* **Status de aprovação**: ative **Marque isso como um status que requer aprovação.** se um fornecedor só puder sair deste estado após uma aprovação explícita. O estado passa então a ter um selo *Approval* na lista.
* **Who Can Approve**: quando um estado exige aprovação, escolha que funções o podem aprovar — **Admin User**, o **Referenciador** (o usuário que convidou o fornecedor), o **Responsável** e qualquer número de **Grupos de usuários**.
* **Salvar alterações** guarda o estado selecionado; **Reiniciar** limpa o formulário.
* **Excluir um estado personalizado**: clique no ícone do caixote do lixo junto a ele e confirme. Os estados integrados não podem ser excluídos.

### Agrupamento de IDs de fornecedores

Use o **Agrupamento de IDs de fornecedores** quando o mesmo fornecedor aparece no seu sistema com vários IDs de fornecedor (por exemplo, após uma fusão ou entre fábricas). Todos os IDs de um grupo são tratados como um único fornecedor no portal de fornecedores.

1. No campo de entrada, introduza os IDs de fornecedor separados por vírgulas (por exemplo `1001, 1002`).
2. Clique em **Criar novo grupo**. Cada grupo precisa de pelo menos dois IDs; caso contrário, é mostrado um aviso e nenhum grupo é criado.
3. Cada grupo aparece como uma linha de chips de ID com a etiqueta **GROUP 1**, **GROUP 2** e assim por diante. As alterações são salvas automaticamente.
4. **Editar um grupo**: clique na sua linha, ajuste a lista separada por vírgulas e clique em **Salvar** (ou **Cancelar** para descartar).
5. **Excluir um grupo**: clique no ícone do caixote do lixo no fim da linha.

### Carregar logotipo

O logotipo identifica a sua empresa no portal de fornecedores e nos e-mails de convite, para que os fornecedores reconheçam que o portal é seu.

1. Na seção **Carregar logotipo**, selecione o campo de arquivo e escolha um arquivo de imagem no seu computador.
2. É mostrada uma pré-visualização da imagem junto ao campo.
3. Selecione **Salvar** para aplicar o logotipo. Se selecionar **Salvar** sem escolher uma imagem, o DocBits pede-lhe que carregue primeiro uma imagem.

Use uma imagem com fundo transparente ou branco e legível em tamanho pequeno, e verifique o resultado no portal de fornecedores depois de salvar. A página não indica um tamanho de imagem nem um tamanho de arquivo obrigatórios; se um logotipo for rejeitado ou tiver mau aspeto, tente um arquivo mais pequeno num formato de imagem comum, como PNG ou JPEG.

### Declaração de Política e Privacidade

Esta seção mostra a declaração de política e privacidade que pertence ao seu portal de fornecedores, para que os fornecedores possam ver como os seus dados são tratados. O documento é apresentado como pré-visualização em PDF. Se ainda não foi carregada nenhuma declaração, a seção indica-o.

1. Na seção **Declaração de Política e Privacidade**, carregue o documento.
2. Verifique a pré-visualização apresentada.

Peça ao seu departamento jurídico que reveja o documento antes de o carregar e mantenha-o atualizado quando as suas políticas mudarem.

### Documentos de referência para cadastro de fornecedores

Esta seção contém documentos que apoiam os fornecedores durante o registo — por exemplo, um formulário de registo de IVA ou um modelo de licença comercial. Os documentos carregados são listados numa tabela com as colunas **Nome** e **Tipo de arquivo**.

* **Carregar**: clique em **Carregar** e escolha o arquivo. Aparece na tabela quando o carregamento termina.
* **Pré-visualização**: clique no ícone de olho junto ao nome de um documento para o abrir numa janela de pré-visualização.
* **Copiar link**: use a ação de cópia na coluna **Ações** para copiar uma ligação para o documento para a área de transferência, por exemplo para a adicionar às suas próprias instruções.
* **Excluir**: use a ação de excluir na coluna **Ações** e confirme o pedido.
