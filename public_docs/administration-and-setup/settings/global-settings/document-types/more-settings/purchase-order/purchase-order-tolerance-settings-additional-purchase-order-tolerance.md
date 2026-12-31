# Configurações de tolerância de pedido de compra / Tolerância adicional de pedido de compra

As tolerâncias determinam o quanto uma fatura pode diferir do pedido de compra antes que o DocBits sinalize uma divergência. Pequenas diferenças, por exemplo um arredondamento no preço unitário ou um frete um pouco mais alto, podem então ser aceitas sem trabalho manual. Esta página aborda as tolerâncias definidas nas configurações do tipo de documento: **Configuração de tolerância PO** (quantidade e preço unitário) e **Additional PO Tolerance Setting** (frete, encargos e imposto).

## Quando estas tolerâncias se aplicam

Esses valores são usados quando a opção **Configuração de tolerância PO** está ativada. Nesse caso, as tolerâncias de preço unitário e de quantidade vêm das configurações do tipo de documento desta página, e não do conjunto de regras. Caso contrário, aplica-se a tolerância das regras de correspondência. Consulte [Regras de correspondência de pedido de compra](purchase-order-matching-rules.md), que também mostra uma observação no diagrama de regras quando as configurações do tipo de documento estão em uso.

## **Configuração das tolerâncias de pedido de compra**

Acesse **Configurações → Processamento de documentos → Tipos de documentos**, selecione o ícone de engrenagem (**More Settings**) no cartão do tipo de documento, abra a seção **Purchase Order** e localize **Configuração de tolerância PO**.

### **Como funciona**

Quando ativada, esta configuração permite definir tolerâncias para **Quantity** e/ou **Unit Price**. Essas tolerâncias podem ser definidas como percentual ou como valor fixo. Isso significa que uma fatura pode se desviar do pedido de compra (PO) dentro do intervalo de tolerância especificado sem ser sinalizada como divergência, oferecendo flexibilidade e garantindo um processamento fluido.

{% hint style="info" %}
As tolerâncias funcionam nos dois sentidos: o valor da fatura pode ser maior ou menor que o valor do PO dentro do intervalo permitido.
{% endhint %}

### **Como configurar**

1. **Ativar a configuração:**
   * Ative a opção **Configuração de tolerância PO**.
2. **Configurar as tolerâncias:**
   * Dois campos aparecerão:
     * Um campo para **Quantity Tolerance Amount**.
     * Um campo para **Unit Price Tolerance Amount**.
   * Atrás de cada campo há um menu suspenso onde você pode selecionar o tipo de tolerância:
     * **Percent:** um percentual do valor do pedido de compra. A página aceita um percentual de 1 a 100 e mostra um erro fora desse intervalo.
     * **Value:** um valor fixo pelo qual o valor pode diferir. Para a quantidade, é um número de unidades; para o preço unitário, um valor na moeda do pedido de compra.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance-pt.png" alt="Tolerância de 0,5 unidade na quantidade e de 1% no preço unitário"><figcaption><p>Neste exemplo, a quantidade pode variar até 0,5 unidade. Para o preço unitário, a margem é de 1%.</p></figcaption></figure>

### **Cenário de exemplo:**

* Suponha que a **Unit Price Tolerance** esteja definida como **5%**.
* O pedido de compra inclui duas linhas:
  * **Line 1:** preço unitário = **5.00**
  * **Line 2:** preço unitário = **2.00**
* Na fatura:
  * **Line 1:** o preço unitário é ajustado para **4.80** (**dentro** da tolerância de 5%).
  * **Line 2:** o preço unitário é ajustado para **2.20** (**fora** da tolerância de 5%).
* **Outcome:**
  * A Line 1 **não é sinalizada** como divergência, porque 4.80 está dentro de 5% de 5.00.
  * A Line 2 **é sinalizada** como divergência, porque 2.20 excede o desvio permitido de 5% em relação a 2.00. O usuário agora precisa agir para resolver a divergência antes que a fatura possa ser processada.

<figure><img src="../../../../../../.gitbook/assets/image (408).png" alt="Line items table comparing PO and invoice quantities and unit prices with the second line (2.00 vs 2.20) highlighted"><figcaption><p>A segunda linha está destacada porque 2.20 excede a tolerância.</p></figcaption></figure>

## Configuração da tolerância adicional de pedido de compra

Acesse **Configurações → Processamento de documentos → Tipos de documentos**, selecione o ícone de engrenagem (**More Settings**) no cartão do tipo de documento, abra a seção **Purchase Order** e localize **Additional PO Tolerance Setting**.

### **Como funciona**

Quando ativada, esta configuração permite definir tolerâncias para **Freight**, **Charges** e/ou **Tax**. Essas tolerâncias podem ser definidas como percentual ou como valor fixo, permitindo que as faturas variem ligeiramente em relação aos valores do PO sem serem sinalizadas como divergências. Com uma tolerância de frete de 5 %, por exemplo, um frete de 10.40 na fatura é aceito em face de 10.00 no pedido de compra, enquanto 10.60 é sinalizado.

{% hint style="info" %}
Assim como as configurações de tolerância padrão, essas tolerâncias se aplicam nos dois sentidos.
{% endhint %}

### **Como configurar**

1. **Ativar a configuração:**
   * Ative o Additional PO Tolerance Setting com o botão de alternância.
2. **Configurar as tolerâncias:**
   * Três campos ficarão visíveis:
     * Um campo para cada valor de tolerância de **Freight**, **Charges** e **Tax**.
   * Cada campo tem um menu suspenso associado onde você pode escolher o tipo de tolerância:
     * **Percent:** a tolerância é definida como percentual.
     * **Value:** a tolerância é definida como um valor fixo.

<figure><img src="../../../../../../.gitbook/assets/image (409).png" alt="Additional PO Tolerance Setting enabled with Freight, Charges and Tax Tolerance each set to 5 percent"><figcaption><p>Tolerância de frete, encargos e imposto, cada uma definida em 5 por cento.</p></figcaption></figure>
