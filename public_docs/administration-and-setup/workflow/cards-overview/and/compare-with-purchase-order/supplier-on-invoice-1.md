---
hidden: true
---

# Fornecedor na fatura

<figure><img src="../../../../../.gitbook/assets/workflow-card-qa-20261021-card-f5b5666e94fe-pt.png" alt="Campos do cartão na versão apresentada. Os campos ainda não estão configurados." width="563"><figcaption><p>Campos do cartão na versão apresentada. Os campos ainda não estão configurados.</p></figcaption></figure>

## **Propósito**

Este cartão DocBits permite uma comparação detalhada, comparando o fornecedor da fatura com o da confirmação de encomenda. Deve garantir-se que o fornecedor que emitiu a fatura é o mesmo que consta na confirmação de encomenda.

## **Funcionalidade:**

* **Fornecedor na fatura Fornecedor no pedido de compra:** Este cartão verifica se o fornecedor na fatura é o mesmo que na confirmação de encomenda ou não.
* **Valor do operador:** Os utilizadores podem definir condições específicas, como: o fornecedor que emitiu a fatura é o mesmo que consta na PO ou não. Os operadores disponíveis incluem:
  * **Is (=):** Verifica se o fornecedor na fatura corresponde ao fornecedor na confirmação de encomenda.
  * **Não é (≠):** Garante que o fornecedor que emitiu a fatura é o mesmo que na confirmação de encomenda.

## **Utilização:**

Este cartão é útil para assegurar que todo o processo é tratado com o mesmo fornecedor e que tudo se encaixa. Isto garante que, caso existam discrepâncias, a atenção é dirigida para a verificação dessas discrepâncias e não para o pagamento da fatura a um fornecedor incorreto que nada tem a ver com a encomenda e a confirmação de encomenda.

## **Exemplo de cenário:**

* É feita uma encomenda, depois chega a confirmação de encomenda e por fim é emitida a fatura. Todo o processo de encomenda é realizado com um único fornecedor. Se tal não acontecer, o cartão pode determinar imediatamente que existem discrepâncias entre os fornecedores, assegurando assim que não são efetuados pagamentos incorretos e que a fatura só é processada com o fornecedor que também esteve envolvido em todo o processo.

Ao utilizar o cartão "Supplier on Invoice … Supplier on Purchase Order", as empresas podem automatizar a verificação dos fornecedores que emitem faturas e das respetivas confirmações de encomenda.

**Guias relacionados** · [Definir a referência de tolerâncias e comparação PO](../../../workflow-learning-path/tolerances-and-po.md) · [Cartões correspondentes PO - Guia completo](../../po-matching-complete-guide.md)
