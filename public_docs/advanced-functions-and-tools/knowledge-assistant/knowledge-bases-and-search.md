# Bases de conhecimento: o que é lido e como perguntar

Quando cria uma base de conhecimento, **não** define o que o assistente deve extrair. Não há lista de campos nem modelo de extração por base de conhecimento. O assistente lê o **texto completo** de cada documento que carrega e responde a partir dele. Esta página explica o que isso significa ao criar uma base de conhecimento e ao fazer perguntas.

## O que é lido automaticamente

| Conteúdo | Como é lido |
| --- | --- |
| Texto em PDF, Word, Markdown e ficheiros de texto | Lido por completo e dividido em passagens. |
| Tabelas em PDF e Excel | Lidas **linha a linha**. |
| PDF digitalizados e fotografias | Lidos por reconhecimento de texto e depois pesquisáveis como qualquer outro texto. |
| Um resumo curto por documento | Escrito automaticamente depois de o texto ser lido. |

Pode perguntar-se por tudo o que está no documento, por exemplo um número de guia de remessa, uma ordem de produção ou uma morada de entrega. Não tem de indicar estes valores de antemão.

{% hint style="info" %}
Extrair **campos** como número da fatura, montante ou fornecedor é outra função: o processamento de documentos do DocBits. Totais, listas e filtros sobre muitos documentos provêm do dashboard do DocBits, não do assistente de conhecimento.
{% endhint %}

## Nome e descrição ao criar uma base de conhecimento

| Campo | O que faz |
| --- | --- |
| **Name** | Aparece na lista e no campo de pergunta quando seleciona a base de conhecimento. |
| **Description** | Opcional. O assistente vê os primeiros 240 carateres quando tem de escolher entre várias bases de conhecimento. **Não** altera o que é lido nem o que é encontrado. |

Uma descrição vazia não é problema, desde que selecione a base de conhecimento por si (ver abaixo). Se a sua organização tiver várias bases de conhecimento, escreva uma linha que diga o que são os documentos, por exemplo «Guias de remessa e confirmações de encomenda da Pfaudler, 2025».

## Perguntar por um número ou nome concreto

1. **Selecione a base de conhecimento** no campo de pergunta (o botão **@**) para que o assistente pesquise só aí.
2. **Escreva o valor exatamente como aparece no documento**, juntamente com o tipo de documento e, se o souber, a etiqueta. Por exemplo: «Na guia de remessa da Pfaudler, que ordem de produção e que número de entrega constam? O 9353939 é o número de entrega?»
3. **Abra a fonte** por baixo da resposta e confirme o valor no documento.

As etiquetas na pergunta e no documento não têm de coincidir. Uma guia de remessa pode imprimir «Lieferungsnr.» onde escreve «número de entrega» ou «número do documento»; ajuda mais nomear o próprio número.

## Se o assistente não encontra um valor que está no documento

* Verifique se o documento mostra **Completed** na base de conhecimento. Um documento que ainda está a ser processado ainda não é pesquisado.
* Selecione com **@** a base de conhecimento do documento em vez de pesquisar em todas.
* Escolha **Rebuild Document** para o documento, espere até mostrar **Completed** e pergunte de novo. Isto lê e indexa o documento de novo.
* Se a resposta continuar a dizer que não consegue verificar o valor, comunique ao suporte o **nome do documento e o valor**.

Consulte também [Resolução de problemas](troubleshooting.md) e [O que pode e não pode fazer](what-it-can-and-cannot-do.md).
