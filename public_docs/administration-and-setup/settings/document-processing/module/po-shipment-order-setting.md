# Configuração do Pedido de Envio de PO

## **Visão Geral**

A seção **Pedido de Envio de PO** fornece uma análise do status de entrega e faturamento dos itens do Pedido de Compra correspondentes. Ajuda quando um pedido de compra é entregue e faturado em várias partes: você vê, por item, quanto foi enviado, quanto foi faturado e quanto ainda está em aberto para faturamento. Esta seção aparece dentro da tela de **Correspondência de Pedido de Compra** quando o recurso está habilitado.

## **Como Habilitar**

Para ativar este recurso:

1. Vá para **Configurações** → **Módulo** → **Ordem e Finanças** (grupo **Processamento de documentos** da barra lateral). Somente administradores podem abrir esta página.
2. Abra o cartão **Ordem de compra** (*Conciliação e Validação de Pedidos de Compra*); ele está aberto quando você chega.
3.  Ative o interruptor **Ordem de Remessa de PO**. Ele é salvo imediatamente e vale para toda a organização.

    <div align="left"><figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-pt.png" alt="A página Ordem e Finanças com o cartão Ordem de compra aberto; Ordem de Remessa de PO é o terceiro interruptor, abaixo de Painel de PO." width="563"><figcaption><p>Configurações → Módulo → Ordem e Finanças → Ordem de compra</p></figcaption></figure></div>

O interruptor apenas adiciona o painel **Ordem de Remessa de PO** à tela de Correspondência de Pedido de Compra; ele não altera nenhum dado e não tem efeito sobre a exportação. O painel precisa de dados de entrega do seu ERP, portanto fica vazio sem eles. O mesmo cartão contém dois interruptores relacionados que funcionam independentemente dele: **Painel de PO** adiciona um painel de pedidos de compra ao menu à esquerda, e **Painel de Pedidos de Remessa** adiciona um painel de pedidos de remessa ao menu à esquerda.

## **Onde Aparece**

Uma vez habilitada, a seção Ordem de Remessa de PO se torna visível na interface de Correspondência de Pedido de Compra.

<figure><img src="../../../../.gitbook/assets/PO-Shipment-Order-1.jpg" alt="Tabela Ordem de Remessa de PO com quantidade enviada, faturada e em aberto, uma barra de progresso de 76 por cento e a data de entrega"><figcaption><p>A tabela Ordem de Remessa de PO na tela de Correspondência de Pedido de Compra.</p></figcaption></figure>

### **Ordem de Remessa de PO – Descrições dos Campos**

* **ID do Item** Identifica o item específico no pedido de compra.
* **Número de Entrega** Número de referência para o envio ou entrega.
* **Quantidade Enviada** Quantidade que foi entregue ou recebida.
* **Quantidade Faturada** Quantidade que já foi faturada.
* **Quantidade em Aberto para Faturamento** Quantidade ainda em aberto para faturamento (calculada como _Quantidade Enviada - Quantidade Faturada_).
* **Barra de Progresso e Porcentagem**
  * Mostra quanto da quantidade enviada foi correspondida com faturas.
  * Começa em 0% para novos POs.
  * Atualiza cumulativamente em várias faturas.
  * Reflete o progresso total de itens faturados versus enviados.
* **Data de Entrega Prometida** A data de entrega esperada para o item do PO.
*   **Indicador de Atraso**

    Mostra o número de dias de atraso na entrega com base na **Data de Entrega Prometida**.

**Guias relacionados** · [Módulos](README.md)
