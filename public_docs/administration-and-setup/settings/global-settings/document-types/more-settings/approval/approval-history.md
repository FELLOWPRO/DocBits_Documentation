# Histórico de aprovação

O Histórico de aprovação mostra como um documento percorreu o [fluxo de aprovação](README.md): quem o aprovou ou rejeitou, quando e com que nota. Responde diretamente no documento à pergunta de auditoria "quem liberou este documento?", sem procurar nos registros.

## O que os usuários veem

Com a opção ativada, a tela de aprovação e a validação de campos oferecem o histórico de aprovação do documento. É uma linha do tempo com uma entrada por decisão:

* o nome do revisor, com o grupo ao qual o documento foi atribuído,
* a data e a hora da decisão,
* uma etiqueta **Aprovado** ou **Rejeitado** (as rejeições são mostradas a vermelho),
* a nota que o revisor inseriu, se houver.

Num fluxo com mais de um aprovador, as entradas mostram a sequência das decisões. Um documento sem nenhuma decisão mostra **No approval history available**.

## Ativar o histórico

1. Abra **Configurações → Processamento de documentos → Tipos de documentos**.
2. No cartão do tipo de documento, por exemplo **Fatura**, selecione o **ícone de engrenagem** para abrir **Mais configurações**.

   <figure><img src="../../../../../../.gitbook/assets/dbdc222-document-types-pt-20261010.png" alt="Página Tipos de documentos com um cartão Fatura e o ícone de engrenagem para Mais configurações"><figcaption><p>Abra <strong>Mais configurações</strong> no tipo de documento cujo fluxo de aprovação você deseja inspecionar.</p></figcaption></figure>

3. Expanda **Aprovação e Rejeição** e ative **Histórico de aprovação**. O interruptor é independente de **Aprovar antes de exportar**, **Segunda Aprovação** e **Selo de aprovação**, de modo que você pode mostrar o histórico sem selo e vice-versa.

   <figure><img src="../../../../../../.gitbook/assets/dbdc222-approval-history-pt-20261010.png" alt="Cartão Aprovação e Rejeição com o interruptor Histórico de aprovação ao lado das outras opções de aprovação"><figcaption><p>O interruptor <strong>Histórico de aprovação</strong> no cartão Aprovação &#x26; Rejeição.</p></figcaption></figure>

A configuração aplica-se a um tipo de documento. Decida quem pode ver as decisões antes de a ativar, porque o histórico fica visível para os usuários que podem abrir a vista de aprovação do documento.

## Verificar o resultado

Aprove ou rejeite um documento de teste deste tipo, abra a vista de aprovação dele e compare o histórico com o que você fez: revisor, hora e nota. Se nenhum histórico estiver visível, verifique o tipo de documento, o estado do fluxo, o interruptor e as permissões de visualização.

**Quem já decidiu?** · [Aprovação e fluxo de trabalho](../../../../../../practice/50-cases.md#set-5)
