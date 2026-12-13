# Exportar automaticamente com correspondência de PO a 100%

## Visão geral

O interruptor **Exportação automática se o pedido de compra corresponder 100%** decide se o **Auto Match** na tela de correspondência com o pedido de compra também pode exportar a fatura. É um interruptor para toda a organização e fica desligado até você ligá-lo. O pedido de compra é apenas a referência de comparação; esta configuração não exporta o próprio pedido de compra.

## O que faz?

Com o interruptor **ligado**, abrir a tela de correspondência com o pedido de compra de uma fatura (pelo botão **PO** na tela de validação ou pelo painel) inicia a correspondência automaticamente. Quando o resultado é uma correspondência total (ou o status "no matchable PO lines") e nenhum valor está pendente, o DocBits exporta a fatura imediatamente, sem outro clique. Com o interruptor **desligado**, esta ação não exporta nada; o usuário verifica a correspondência e exporta manualmente. A verificação também é aplicada no servidor: uma solicitação de exportação que depende do Auto Match é recusada enquanto o interruptor estiver desligado.

O interruptor **não** altera a exportação automática durante a importação ou em um workflow do DocFlow. Nesses casos, o resultado da correspondência com o PO e as configurações do tipo de documento decidem. Para um tipo de documento, a permissão **Auto Match and Export permission** (tipo de documento **More settings → Purchase Order**) é um segundo controle para esta ação; por isso, verifique ambos quando uma fatura não for exportada como esperado.

<figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-pt.png" alt="A página Ordem e Finanças com o cartão Ordem de compra aberto; Exportação automática se o pedido de compra corresponder 100% é o primeiro interruptor."><figcaption><p><strong>Exportação automática se o pedido de compra corresponder 100%</strong> é o primeiro interruptor do cartão Ordem de compra.</p></figcaption></figure>

{% hint style="warning" %}
Com esta opção ligada, as faturas que satisfazem as condições são exportadas sem uma nova verificação manual da correspondência com o PO. Certifique-se de que os seus critérios de correspondência com o PO são confiáveis antes de ativá-la. A configuração fica desligada, a menos que você a ligue.
{% endhint %}

## Benefícios

Menos passos manuais para as faturas que correspondem totalmente ao seu PO: a correspondência e a exportação acontecem em uma única ação.

## Como utilizar

1. **Ativar a funcionalidade:**
   * Vá para **Configurações** → **Módulo** → **Ordem e Finanças** → **Ordem de compra** (grupo **Processamento de documentos** da barra lateral). Somente administradores podem abrir esta página.
   * Ative **Exportação automática se o pedido de compra corresponder 100%** com o interruptor. Ele é salvo imediatamente; não há botão **Salvar**.
2. **Monitorizar o processamento:**
   * Abra a tela de correspondência com o pedido de compra de uma fatura e revise o status de correspondência e de exportação.
   * Se ela não for exportada apesar de uma correspondência de 100%, verifique a configuração de exportação do tipo de documento, a **Auto Match and Export permission** e as tarefas pendentes.
3. **Rever a configuração:**
   * Verifique se os critérios de correspondência com o PO e as definições de exportação refletem o fluxo de trabalho pretendido.
   * Reveja regularmente as faturas exportadas e as exceções.

## Quando utilizar esta funcionalidade

Use-a para grandes volumes de compras de rotina em que as quantidades e os preços são consistentes, por exemplo entregas recorrentes dos mesmos fornecedores, e em que as faturas totalmente correspondidas devem ser exportadas sem uma verificação adicional. O interruptor destina-se a um administrador financeiro que confia nas regras de correspondência com o PO.

**Guias relacionados** · [Módulos](README.md)
