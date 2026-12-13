# Ativar ou desativar um tipo de documento

Os administradores podem escolher quais tipos de documento ficam disponíveis para a organização. Você pode alterar isso na página **Tipos de documentos** sem excluir o tipo nem a configuração dele.

1. Abra **Configurações → Processamento de documentos → Tipos de documentos** (grupo **Processamento de documentos** na barra lateral).
2. Encontre o tipo de documento, por exemplo **Fatura**, em **Tipos de documento padrão** ou **Tipos de documentos personalizados**.
3. Use a chave chamada **Ativar** no cartão desse tipo. Uma chave colorida significa que o tipo está ativo; uma chave cinza significa que ele está inativo. Aguarde a mensagem de confirmação antes de sair da página. Não há um botão Salvar separado para essa chave.

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207-pt.png" alt="Página Tipos de documentos com os cartões dos tipos de documento padrão e a chave Ativar ao lado de Extração em cada cartão"><figcaption><p>A chave Ativar em cada cartão de tipo de documento.</p></figcaption></figure>

A chave **Extração** ao lado de **Ativar** é uma configuração diferente. Ela seleciona o modo de extração (Flex ou Fix) e só pode ser alterada em tipos personalizados; não ativa nem desativa o tipo de documento. O ícone de engrenagem abre mais configurações para esse tipo. Os links abaixo do nome do tipo abrem seus layouts, campos, tabelas, scripts e outras áreas de configuração disponíveis.

{% hint style="warning" %}
Um tipo desativado deixa de estar disponível para processamento. Antes de desativar um tipo em uso diário, verifique se nenhum documento desse tipo ainda aguarda processamento e teste um documento depois de ativá-lo novamente. Desativar mantém o tipo e a sua configuração; não exclui nada.
{% endhint %}

Um **tipo de documento personalizado recém-criado fica inativo por padrão**. Ative **Ativar** depois de concluir o assistente de criação; caso contrário, o tipo não processa nenhum documento. O DocBits fornece os tipos de documento padrão, que não podem ser excluídos. Você também pode criar e gerenciar tipos personalizados e excluí-los com o ícone de lixeira no cartão (consulte [Tipos de documentos](README.md#excluir-um-tipo-de-documento-personalizado)). Consulte [Adicionar e editar tipos de documentos](adding-editing-document-types.md) para ver os próximos passos da configuração e [Colunas da tabela](table-columns/README.md) para configurar os itens de linha extraídos.

**O tipo de documento está ativo?** · [Campos e regras](../../../../practice/50-cases.md#set-3) · [Consultoria júnior · configurar notas de crédito](../../../../practice/50-cases.md#chat-2)
