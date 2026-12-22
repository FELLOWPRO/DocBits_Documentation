# Exportar linhas de PO não correspondidas

Por predefinição, apenas as linhas da ordem de compra que estão correspondidas a uma linha do documento são exportadas. Ative **Export Not Matched PO Lines** quando a exportação tiver de conter **todas** as linhas da ordem de compra, incluindo as linhas que o fornecedor não confirmou nem faturou. A opção não cria correspondências adicionais. Ativá-la significa que as linhas não correspondidas também são enviadas para a exportação para o Infor ERP / SAP, pelo que deve verificar o processo de receção antes de a ativar.

## Onde encontrar

Vá a **Configurações → Processamento de documentos → Tipos de documentos**, selecione o ícone de engrenagem (**Mais configurações**) no cartão do tipo de documento, abra a secção **Ordem de compra** e ative **Export Not Matched PO Lines**.

<figure><img src="../../../../../../.gitbook/assets/image (39).png" alt="Definição Export not matched PO lines apresentada como um interruptor desativado, com uma seta a apontar para ele"><figcaption><p>O interruptor <strong>Export Not Matched PO Lines</strong> (apresentado desativado).</p></figcaption></figure>

## Como funciona

* **Quando desativado**, apenas as linhas da ordem de compra correspondidas a uma linha do documento são exportadas.
* **Quando ativado**, todas as linhas da ordem de compra são exportadas, mesmo que não estejam correspondidas.

## Exemplo

Uma ordem de compra tem três linhas, mas o fornecedor envia uma confirmação de encomenda com apenas uma linha, e você corresponde essa linha a uma linha da ordem de compra. As duas linhas restantes da ordem de compra são:

* **excluídas da exportação** se a definição estiver desativada,
* **incluídas na exportação** se a definição estiver ativada.

<figure><picture><source srcset="../../../../../../.gitbook/assets/intro-process-03-po-export-pt-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../../.gitbook/assets/intro-process-03-po-export-pt-light-20261029.png" alt="Entenda o escopo da exportação com três linhas de ordem de compra"></picture><figcaption><p>O âmbito da exportação com três linhas de ordem de compra, uma delas correspondida.</p></figcaption></figure>

**Guias relacionados** · [Regras de Correspondência de Pedido de Compra](purchase-order-matching-rules.md) · [Definir a referência de tolerâncias e comparação PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
