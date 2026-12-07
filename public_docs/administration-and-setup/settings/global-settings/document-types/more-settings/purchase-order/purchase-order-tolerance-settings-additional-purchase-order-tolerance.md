# Configurações de tolerância de pedido de compra / Tolerância adicional de pedido de compra

As tolerâncias decidem quanto uma fatura pode diferir da ordem de compra antes de o DocBits sinalizar uma divergência. Pequenas diferenças, por exemplo um arredondamento no preço unitário ou um custo de frete ligeiramente superior, podem assim ser aceites sem trabalho manual. Esta página trata das tolerâncias que define nas configurações do tipo de documento: **PO Tolerance Setting** (quantidade e preço unitário) e **Additional PO Tolerance Setting** (frete, encargos e imposto).

## Quando estas tolerâncias se aplicam

Estes valores são usados quando o interruptor **PO Tolerance Setting** está ativado. Nesse caso, as tolerâncias de preço unitário e de quantidade vêm das configurações do tipo de documento desta página e não do conjunto de regras. Caso contrário, aplica-se a tolerância das regras de correspondência. Consulte [Regras de Correspondência de Pedido de Compra](purchase-order-matching-rules.md), que mostra também uma nota no diagrama de regras quando as configurações do tipo de documento estão em uso.

## **Configuração das tolerâncias de pedido de compra**

Vá a **Settings → Document Processing → Document Types**, selecione o ícone de engrenagem (**More Settings**) no cartão do tipo de documento, abra a secção **Purchase Order** e localize **PO Tolerance Setting**.

### **Como funciona**

Quando ativada, esta definição permite-lhe definir tolerâncias para **Quantidade** e/ou **Preço unitário**. Estas tolerâncias podem ser definidas como percentagem ou como valor fixo. Isto significa que uma fatura pode desviar-se da ordem de compra (PO) dentro do intervalo de tolerância especificado sem ser sinalizada como divergência, o que dá flexibilidade e assegura um processamento fluido.

{% hint style="info" %}
As tolerâncias funcionam nos dois sentidos: o valor da fatura pode ser superior ou inferior ao valor da PO dentro do intervalo permitido.
{% endhint %}

### **Configurar**

1. **Ativar a definição:**
   * Ative **PO Tolerance Setting** com o interruptor.
2. **Configurar as tolerâncias:**
   * Aparecem dois campos:
     * Um campo para o **Quantity Tolerance Amount**.
     * Um campo para o **Unit Price Tolerance Amount**.
   * Atrás de cada campo há um menu suspenso onde pode selecionar o tipo de tolerância:
     * **Percent:** uma percentagem do valor da ordem de compra. A página aceita uma percentagem de 1 a 100 e mostra um erro fora desse intervalo.
     * **Value:** um valor fixo pelo qual o valor pode diferir. Para a quantidade, é um número de unidades; para o preço unitário, um montante na moeda da ordem de compra.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance.png" alt="O bloco PO Tolerance Setting com tolerância de quantidade e de preço unitário"><figcaption><p>Tolerância de quantidade e de preço unitário, cada uma com um montante e um tipo (Percent ou Value).</p></figcaption></figure>

### **Cenário de exemplo:**

* Suponha que a **tolerância do preço unitário** está definida como **5%**.
* A ordem de compra inclui duas linhas:
  * **Linha 1:** preço unitário = **5.00**
  * **Linha 2:** preço unitário = **2.00**
* Na fatura:
  * **Linha 1:** o preço unitário é ajustado para **4.80** (**dentro** da tolerância de 5%).
  * **Linha 2:** o preço unitário é ajustado para **2.20** (**fora** da tolerância de 5%).
* **Resultado:**
  * A linha 1 **não é sinalizada** como divergência, porque 4.80 está dentro de 5% de 5.00.
  * A linha 2 **é sinalizada** como divergência, porque 2.20 excede o desvio permitido de 5% em relação a 2.00. O utilizador tem agora de agir para resolver a divergência antes de a fatura poder ser processada.

<figure><img src="../../../../../../.gitbook/assets/image (408).png" alt="Tabela de linhas que compara quantidades e preços unitários da PO e da fatura, com a segunda linha (2.00 contra 2.20) realçada"><figcaption><p>A segunda linha está realçada porque 2.20 excede a tolerância.</p></figcaption></figure>

## Configuração da tolerância adicional de pedido de compra

Vá a **Settings → Document Processing → Document Types**, selecione o ícone de engrenagem (**More Settings**) no cartão do tipo de documento, abra a secção **Purchase Order** e localize **Additional PO Tolerance Setting**.

### **Como funciona**

Quando ativada, esta definição permite-lhe definir tolerâncias para **Frete**, **Encargos** e/ou **Imposto**. Estas tolerâncias podem ser definidas como percentagem ou como valor fixo, o que permite que as faturas variem ligeiramente em relação aos valores da PO sem serem sinalizadas como divergências. Com uma tolerância de frete de 5 %, por exemplo, um frete de 10.40 na fatura é aceite face a 10.00 na ordem de compra, ao passo que 10.60 é sinalizado.

{% hint style="info" %}
Tal como as definições de tolerância normais, estas tolerâncias aplicam-se nos dois sentidos.
{% endhint %}

### **Configurar**

1. **Ativar a definição:**
   * Ative **Additional PO Tolerance Setting** com o interruptor.
2. **Configurar as tolerâncias:**
   * Ficam visíveis três campos:
     * Um campo para cada montante de tolerância de **Frete**, **Encargos** e **Imposto**.
   * Cada campo tem um menu suspenso onde pode escolher o tipo de tolerância:
     * **Percent:** a tolerância é definida como percentagem.
     * **Value:** a tolerância é definida como valor fixo.

<figure><img src="../../../../../../.gitbook/assets/image (409).png" alt="Additional PO Tolerance Setting ativada, com a tolerância de frete, encargos e imposto definida em 5 por cento"><figcaption><p>Tolerância de frete, encargos e imposto, cada uma definida em 5 por cento.</p></figcaption></figure>
