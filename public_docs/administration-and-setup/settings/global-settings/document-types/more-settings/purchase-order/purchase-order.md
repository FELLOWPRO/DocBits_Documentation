# Ativar a correspondência de ordens de compra

## Visão geral

A definição **Purchase Order** ativa a secção [**Purchase Order Matching**](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md), que fica acessível depois da validação do documento.

{% hint style="warning" %}
Para o tipo de documento **Invoice**, todas as condições seguintes têm de estar cumpridas para que a secção de correspondência fique disponível:

* A definição **Purchase Order** está ativa (como descrito nesta página).
* A fatura é do tipo **Purchase Invoice**.
* Existe uma **Extracted Table**.
{% endhint %}

## Passos de ativação <a href="#activation-steps" id="activation-steps"></a>

1. Vá a **Settings → Document Processing → Document Types**.
2. Localize o cartão do tipo de documento e clique no ícone de engrenagem (**More Settings**).
3. Abra a secção **Purchase Order** e ative **Purchase Order**.

<figure><img src="../../../../../../.gitbook/assets/po-settings-purchase-order-pt-20261031.png" alt="More Settings do tipo de documento Invoice com a secção Purchase Order aberta"><figcaption><p>A secção <strong>Purchase Order</strong> em <strong>More Settings</strong>. O primeiro interruptor ativa a correspondência de ordens de compra para o tipo de documento; os interruptores abaixo afinam a correspondência.</p></figcaption></figure>

## **Funcionalidade**

Uma vez ativada, a secção [**Purchase Order Matching**](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) fica disponível depois da validação do documento.

### Que quantidade é comparada

A quantidade da ordem de compra com que a correspondência compara depende de **PO match server side**. Com esta opção desativada, o DocBits faz a correspondência com o seu mecanismo interno. Com ela ativada, a correspondência é feita com as regras de correspondência do tipo de documento.

* **PO match server side desativado** – junto ao interruptor **Purchase Order** aparece uma lista **Match quantity**. Escolha **Quantity**, **Received Quantity** ou **Received Delivery Open Quantity**. O DocBits faz a correspondência com o seu mecanismo interno e compara a quantidade selecionada.
* **PO match server side ativado** – a correspondência é feita com o conjunto de regras do tipo de documento, e **Match quantity** faz parte dessas regras. A linha de cabeçalho da secção mostra então a ligação **Configure PO matching rules**, que abre as regras. Consulte [Regras de Correspondência de Pedido de Compra](purchase-order-matching-rules.md).

### Apenas linhas de PO correspondíveis

O interruptor **Matchable PO lines only** carrega apenas as linhas da ordem de compra que ainda podem ser correspondidas. Os utilizadores podem mostrar todas as linhas no ecrã de correspondência de PO. Aparece quando **Purchase Order** e **PO match server side** estão ativados. Não tem efeito enquanto **Export non-matched PO lines** ou **Allow pre-payment before goods receipt** estiver ativado, porque estes precisam de todas as linhas da ordem de compra; nesse caso, a página de configurações mostra uma nota.

### Pagamento antecipado antes da receção de mercadorias

Algumas faturas chegam antes da mercadoria. Para corresponder uma fatura destas à quantidade encomendada em vez da recebida, ative **Allow pre-payment before goods receipt** na mesma secção.

O interruptor só aparece quando se verificam as três condições:

* o tipo de documento é **Invoice**,
* **Purchase Order** está ativado,
* e a quantidade correspondida é **Received Quantity**.

Se alterar a quantidade correspondida para outro valor, o interruptor desaparece das configurações. No [ecrã de correspondência de PO](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) aparece então **Match as pre-payment** abaixo de **Use Lines Net Amount for Matched Total**, com a indicação *Match on ordered quantity instead of received quantity*. O interruptor fica esbatido e com uma nota quando, no ERP, o fornecedor não pode ser faturado antes da receção de mercadorias.

Enquanto o interruptor estiver ativado, o ecrã lê a quantidade encomendada, e não a recebida, para as ligações manuais e para o total correspondido. A escolha é guardada no documento e o **Auto Match** é executado de novo; se essa correspondência falhar, a escolha volta ao valor anterior.
