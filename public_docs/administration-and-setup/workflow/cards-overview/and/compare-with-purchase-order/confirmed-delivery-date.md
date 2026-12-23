# Data de entrega confirmada

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v2.png" alt="Workflow card Compare with Purchase Order: Confirmed delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 2" width="634"><figcaption><p>Versão 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v3.png" alt="Workflow card Compare with Purchase Order: Delivery Date Type delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 3" width="634"><figcaption><p>Versão 3</p></figcaption></figure>

## **Objetivo**

Este cartão compara as datas de entrega confirmadas em faturas ou documentos de envio com as datas de entrega aceitas em uma tabela de consulta de dados mestres.

## **Componentes do cartão**

1. **Operator**
   * **Description:** Define a condição para comparar a data de entrega confirmada com a data de entrega aceita.
   * **Options:**
     * **Is:** Confirma que a data de entrega corresponde à data de entrega aceita nos dados mestres.
     * **Is Not:** Garante que a data de entrega não corresponde à data de entrega aceita nos dados mestres.
2. **Master Data Table Lookup**
   * **Description:** Especifica a tabela de referência que contém as datas de entrega aceitas para a comparação.
   * **Detail:** A tabela é definida pelo parâmetro **Master Data Table** e pode incluir metadados adicionais, como números de pedido ou regiões de entrega.

## **Funcionamento**

* **Date Comparison:** O sistema compara a data de entrega confirmada da fatura ou do documento de envio com a data de entrega aceita na tabela de consulta de dados mestres indicada.
* **Action Execution:** Com base no resultado da comparação, o cartão pode acionar ações posteriores, como notificações.

## **Configuração**

* Para configurar este cartão, os usuários selecionam o campo que representa a data de entrega confirmada no documento e indicam a tabela de consulta de dados mestres que contém as datas de entrega aceitas. Em seguida, escolhe-se um operador que define como as duas datas devem ser comparadas (por exemplo, **Is** ou **Is Not**).

## **Cenário de exemplo**

* Uma fatura informa uma data de entrega confirmada em 10 de junho, enquanto a tabela de consulta de dados mestres especifica uma data de entrega aceita em 15 de junho. Com o operador **Is Not**, o cartão sinaliza a divergência para revisão, permitindo que a equipe de logística investigue a causa e ajuste os cronogramas.

**Guias relacionados** · [Deixar explícitos a tolerância e a direção de referência do PO](../../../workflow-learning-path/tolerances-and-po.md) · [Cartões de PO Matching: guia completo](../../po-matching-complete-guide.md)
