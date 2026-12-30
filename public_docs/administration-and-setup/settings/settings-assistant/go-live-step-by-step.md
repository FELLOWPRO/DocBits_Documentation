---
description: >-
  Coloque um tipo de documento em produção: verifique a configuração, siga um
  documento de teste no DocBits e confirme que chegou ao ERP.
---

# Go-live passo a passo

Antes de um tipo de documento entrar em produção, conta uma pergunta: um documento chega mesmo ao ERP? O Assistente de Configurações verifica a sua configuração, segue um documento de teste no DocBits e permite confirmar a chegada.

## Antes de começar

* É administrador da sua organização.
* O tipo de documento está ativo.
* Tem um documento de teste que depois pode eliminar no ERP.

{% hint style="warning" %}
O documento de teste é realmente exportado para os destinos ativos do tipo de documento.
{% endhint %}

## Abrir o go-live

Abra o Assistente de Configurações e escreva `/golive`, ou pergunte, por exemplo, "O que falta antes de entrarmos em produção?" e clique em **Go-live passo a passo**.

O assistente mostra seis passos. Pode parar a qualquer momento. Todos os administradores da organização veem o mesmo estado.

## Exemplo: colocar as faturas em produção

### 1. Verificar a configuração

Escolha o tipo de documento **Fatura**. O próprio assistente verifica os quatro primeiros passos:

| Passo | O que é verificado |
|---|---|
| **Tipo de documento com campos** | O tipo de documento está ativo e tem campos. |
| **Canal de importação** | Uma caixa de correio ou uma ligação FTP funciona. Este passo é opcional, porque também pode carregar documentos. |
| **Ligação ERP** | O último teste da ligação ao Infor. O passo não é necessário se nenhuma exportação a utilizar. |
| **Exportação** | Pelo menos uma exportação está ativa e tem os ficheiros necessários. |

Se faltar alguma coisa, clique em **Abrir definições** nesse passo.

### 2. Seguir um documento de teste

Carregue um documento de teste ou escolha um dos últimos documentos. O assistente mostra onde está: a ser lido, à espera de uma pessoa, a caminho do destino ou exportado. Clique em **Verificar novamente** para ver o estado atual.

Se o documento estiver à espera de uma pessoa, clique em **Abrir documento**, verifique os valores e liberte-o.

<figure><img src="../../../.gitbook/assets/flow-golive-document-20261224-pt.png" alt="Go-live com os seis passos para o tipo de documento Fatura, o documento de teste está à espera de uma pessoa"><figcaption><p>A configuração está verificada, o documento de teste está à espera de uma pessoa.</p></figcaption></figure>

Se o documento parar, o assistente indica o motivo, por exemplo um campo obrigatório vazio ou uma exportação falhada. Para exportações falhadas, consulte [Recuperar exportações falhadas](rescue-failed-exports.md).

### 3. Confirmar a chegada ao ERP

O DocBits sabe o que enviou, mas não o que o ERP lançou. Procure o documento no ERP, introduza o número se quiser e clique em **Sim, está no ERP**.

<figure><img src="../../../.gitbook/assets/flow-golive-finished-20261224-pt.png" alt="Todos os passos estão concluídos, a primeira fatura chegou ao ERP com o número 4500012345"><figcaption><p>A primeira fatura chegou. As faturas podem entrar em produção.</p></figcaption></figure>

Se o documento não estiver no ERP, corrija a causa lá ou nas definições de exportação. Depois carregue ou escolha outro documento de teste no passo 5.

Se confirmou o documento errado, clique em **Retirar a confirmação**.

## Se o documento não avançar

| O que vê | O que fazer |
|---|---|
| Nada aconteceu durante mais de 15 minutos | Abra o documento ou reinicie-o a partir do painel. |
| O DocBits atribuiu outro tipo de documento | Escolha um documento do tipo correto. |
| Não foi encontrado nenhum destino de exportação ativo para este documento | Verifique se a exportação do tipo de documento está ativa. |

## Páginas relacionadas

* [Recuperar exportações falhadas](rescue-failed-exports.md)
* [Assistente de Configurações: o que o chat pode fazer](settings-assistant-chat.md)
