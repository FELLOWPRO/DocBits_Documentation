# Exportar automaticamente com correspondência de PO a 100%

## Visão geral

A configuração **Auto Export if PO matched 100%** automatiza a exportação do documento atual quando a correspondência com o pedido de compra atinge 100%. A exportação continua sujeita às restantes condições configuradas de validação, aprovação e exportação. Esta opção reduz a intervenção manual no processamento de documentos totalmente correspondidos.

## O que faz?

Quando esta opção está ativa, verifica o resultado da correspondência com o pedido de compra do documento atual. Uma correspondência de 100% satisfaz esta condição de correspondência, mas não garante a exportação imediata. A validação do documento, o fluxo de exportação configurado, as aprovações necessárias e as tarefas pendentes podem ainda impedir ou atrasar a exportação. Se a correspondência estiver incompleta, esta condição normalmente bloqueia a exportação automática. Um atributo separado do tipo de documento, `ALLOW_AUTO_EXPORT_FOR_NON_MATCHABLE_PO_LINES`, pode permitir o estado `NO_MATCHABLE_PO_LINES`; não faz parte da página Módulo e não autoriza de forma geral outros estados de correspondência incompleta.

{% hint style="warning" %}
Com esta opção ativa, as faturas que satisfazem as condições são exportadas sem uma nova verificação manual da correspondência com o PO. Certifique-se de que os seus critérios de correspondência com o PO são fiáveis antes de a ativar. A definição está desligada, a menos que a ligue.
{% endhint %}

## Benefícios

Menos passos manuais para as faturas que correspondem totalmente ao seu PO e cumprem os restantes requisitos de processamento. O tempo depende das outras condições do fluxo de trabalho.

## Como utilizar

1. **Ativar a funcionalidade:**
   * Abra **Configurações** → **Processamento de documentos** → **Módulo** → **Pedido de compra** (grupo **Processamento de documentos** da barra lateral).
   * Ative **Auto Export if PO matched 100%** com o interruptor correspondente.
2. **Monitorizar o processamento:**
   * Reveja o estado de correspondência, validação e exportação da fatura atual.
   * Se não for exportada apesar de uma correspondência de 100%, verifique a configuração de exportação, as aprovações necessárias e as tarefas pendentes.
3. **Rever a configuração:**
   * Verifique se os critérios de correspondência com o PO e as definições de exportação refletem o fluxo de trabalho pretendido.
   * Reveja regularmente as faturas exportadas e as exceções.

## Quando utilizar esta funcionalidade

Use-a para grandes volumes de compras de rotina em que as quantidades e os preços são consistentes, por exemplo entregas recorrentes dos mesmos fornecedores, e em que as faturas elegíveis devem avançar automaticamente assim que todas as condições necessárias estiverem satisfeitas.
