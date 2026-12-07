# Atualizar o Status do Pedido de Compra do Documento

**Atualizar o Status do Pedido de Compra do Documento** mantém o status da ordem de compra mostrado no painel em sintonia com a ordem. Quando o status da ordem de compra vinculada muda, o valor **Status da PO** do documento muda com ele, para que os usuários vejam no painel se a ordem ainda está aberta, recebida ou fechada sem abrir o documento.

O interruptor é configurado por tipo de documento. Para ver o status da PO no painel, o campo também precisa estar disponível e visível como coluna.

Você precisa de acesso de administrador para editar as configurações do tipo de documento. Uma ordem de compra precisa estar vinculada ao documento antes que o status dela possa ser atualizado.

## Ativar a configuração

1. Abra **Configurações → Processamento de Documentos → Tipos de Documentos**.
2. Encontre o tipo de documento usado para os documentos vinculados a POs, por exemplo **Fatura**, e selecione a engrenagem no cartão dele para abrir **Mais Configurações**.
3. Expanda **Ordem de compra**. Encontre **Atualizar status do pedido de compra do documento** e ative-o. O ícone de ajuda ao lado do interruptor explica a opção na aplicação.

<figure><img src="../../../../../../.gitbook/assets/dbdc701-document-types-pt-20261011.png" alt="Página Tipos de Documentos com o cartão Fatura e a engrenagem de Mais Configurações"><figcaption>Abra as configurações do tipo de documento que você usa.</figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/dbdc701-po-settings-pt-20261011.png" alt="Seção Ordem de compra de Mais Configurações com o interruptor Atualizar status do pedido de compra do documento"><figcaption>O interruptor de atualização de status nas configurações de Ordem de compra.</figcaption></figure>

## Mostrar um status de PO no painel

1. Volte ao painel e selecione a engrenagem acima da tabela de documentos.
2. Abra **Configurações de colunas** no menu de configurações avançadas.
3. Selecione **Adicionar campo do tipo de documento**, escolha o tipo de documento e pesquise **Status da PO**. Se esse campo estiver disponível, selecione-o, escolha **Adicionar às colunas visíveis** e depois **Concluído**.

O diálogo de colunas contém **Colunas ocultas** e **Colunas visíveis**. Use as setas para mover uma coluna selecionada entre elas. Veja [Modificar as Colunas do Documento](../../../../../../end-user-and-partner-section/end-user-section/dashboard/change-document-columns.md) para o guia completo de colunas. Se **Status da PO** não existir para o tipo selecionado, peça a um administrador para verificar o campo e a configuração de lookup; apenas o interruptor de exibição não cria um campo ausente.

<figure><img src="../../../../../../.gitbook/assets/dbdc701-dashboard-columns-pt-20261011.png" alt="Diálogo Configurações de colunas do painel com Colunas ocultas, Colunas visíveis e Adicionar campo do tipo de documento"><figcaption>Escolha quais colunas aparecem no painel.</figcaption></figure>

## Verificar o lookup do pedido de compra

Em **Configurações → Processamento de Documentos → Tipos de Documentos → Campos → Configurações De Dados Mestre**, expanda **Pesquisar Dados Mestres** e depois **Order Header Lookup**. Verifique se o mapeamento necessário do campo de PO existe e se o lookup relevante tem **Gatilho Automático** quando um lookup automático for necessário. A imagem abaixo mostra a lista de configuração. Uma cruz vermelha significa que o **Gatilho Automático** está desligado para essa linha.

<figure><img src="../../../../../../.gitbook/assets/dbdc701-lookup-po-header-pt-20261011.png" alt="Configuração do Order Header Lookup mostrando Pesquisável e Gatilho Automático para cada campo"><figcaption>Verifique as linhas reais de lookup do tipo de documento.</figcaption></figure>

Para obter ajuda na configuração de um lookup, veja [Configuração de Dados Fuzzy com Dados Mestres](../../../../../setup/document-types/fuzzy-data-configuration-with-master-data.md).

## Verificar com um documento conhecido

Use um documento que esteja vinculado a um pedido de compra de teste. Altere o status desse pedido de compra pelo seu processo normal, atualize o painel e verifique a coluna **Status da PO** do documento. Se o status não for atualizado, verifique o vínculo de PO do documento, a configuração de lookup e se o campo foi adicionado ao painel.
