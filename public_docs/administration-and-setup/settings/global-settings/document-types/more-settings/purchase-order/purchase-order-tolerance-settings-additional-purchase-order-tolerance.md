# Ajuste de tolerancias de órdenes de compra / Tolerancia adicional de órdenes de compra

Las tolerancias deciden cuánto puede diferir una factura de la orden de compra antes de que DocBits marque una discrepancia. Así se pueden aceptar pequeñas diferencias sin trabajo manual, por ejemplo una diferencia de redondeo en el precio unitario o un cargo de flete algo más alto. Esta página cubre las tolerancias que configuras en los ajustes del tipo de documento: **Configuración de tolerancia de PO** (cantidad y precio unitario) y **Additional PO Tolerance Setting** (flete, cargos e impuesto).

## Cuándo se aplican estas tolerancias

Estos valores se usan cuando el interruptor **Configuración de tolerancia de PO** está activado. En ese caso, las tolerancias de precio unitario y cantidad proceden de los ajustes del tipo de documento de esta página y no del conjunto de reglas. En caso contrario, se aplica la tolerancia de las reglas de coincidencia. Consulta [Reglas de Coincidencia de Órdenes de Compra](purchase-order-matching-rules.md), que además muestra una nota en el diagrama de reglas cuando están en uso los ajustes del tipo de documento.

## **Ajuste para configurar las tolerancias de órdenes de compra**

Ve a **Ajustes → Procesamiento de documentos → Tipos de documento**, selecciona el icono de engranaje (**More Settings**) en la tarjeta del tipo de documento, abre la sección **Purchase Order** y localiza **Configuración de tolerancia de PO**.

### **Cómo funciona**

Cuando está habilitado, este ajuste te permite definir tolerancias para **Quantity** y/o **Unit Price**. Estas tolerancias se pueden establecer como porcentaje o como valor fijo. Esto significa que una factura puede desviarse de la orden de compra (OC) dentro del rango de tolerancia especificado sin marcarse como discrepancia, lo que aporta flexibilidad y garantiza un procesamiento fluido.

{% hint style="info" %}
Las tolerancias funcionan en ambas direcciones: el valor de la factura puede ser mayor o menor que el valor de la OC dentro del rango permitido.
{% endhint %}

### **Configuración**

1. **Habilita el ajuste:**
   * Activa PO Tolerance Setting con el botón de alternancia.
2. **Configura las tolerancias:**
   * Aparecerán dos campos:
     * Un campo para **Quantity Tolerance Amount**.
     * Un campo para **Unit Price Tolerance Amount**.
   * Detrás de cada campo hay un menú desplegable donde puedes seleccionar el tipo de tolerancia:
     * **Percent:** un porcentaje del valor de la orden de compra. La página acepta un porcentaje de 1 a 100 y muestra un error fuera de ese rango.
     * **Value:** un importe fijo en el que puede diferir el valor. En la cantidad es un número de unidades; en el precio unitario, un importe en la moneda de la orden de compra.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance-es.png" alt="Tolerancia de cantidad de 0,5 unidades y tolerancia del precio unitario del 1 %"><figcaption><p>La cantidad admite una diferencia absoluta de 0,5 unidades. Para el precio unitario se acepta una diferencia relativa del 1 %.</p></figcaption></figure>

### **Escenario de ejemplo:**

* Supongamos que **Unit Price Tolerance** está establecido en **5%**.
* La orden de compra incluye dos líneas:
  * **Line 1:** Precio unitario = **5.00**
  * **Line 2:** Precio unitario = **2.00**
* En la factura:
  * **Line 1:** El precio unitario se ajusta a **4.80** (**dentro** de la tolerancia del 5%).
  * **Line 2:** El precio unitario se ajusta a **2.20** (**fuera** de la tolerancia del 5%).
* **Outcome:**
  * La línea 1 **no se marca** como discrepancia porque 4.80 está dentro del 5% de 5.00.
  * La línea 2 **se marca** como discrepancia porque 2.20 supera la desviación permitida del 5% respecto a 2.00. Ahora el usuario debe actuar para resolver la discrepancia antes de que la factura pueda seguir procesándose.

<figure><img src="../../../../../../.gitbook/assets/image (408).png" alt="Line items table comparing PO and invoice quantities and unit prices with the second line (2.00 vs 2.20) highlighted"><figcaption><p>La segunda línea está resaltada porque 2.20 supera la tolerancia.</p></figcaption></figure>

## Ajuste para configurar los ajustes de tolerancia adicional de órdenes de compra

Ve a **Ajustes → Procesamiento de documentos → Tipos de documento**, selecciona el icono de engranaje (**More Settings**) en la tarjeta del tipo de documento, abre la sección **Purchase Order** y localiza **Additional PO Tolerance Setting**.

### **Cómo funciona**

Cuando está habilitado, este ajuste te permite definir tolerancias para **Freight**, **Charges** y/o **Tax**. Estas tolerancias se pueden establecer como porcentaje o como valor fijo, lo que permite que las facturas varíen ligeramente respecto a los valores de la OC sin marcarse como discrepancias. Con una tolerancia de flete del 5 %, por ejemplo, un cargo de flete de 10.40 en la factura se acepta frente a 10.00 en la orden de compra, mientras que 10.60 se marca.

{% hint style="info" %}
Al igual que los ajustes de tolerancia estándar, estas tolerancias se aplican en ambas direcciones.
{% endhint %}

### **Configuración**

1. **Habilita el ajuste:**
   * Activa Additional PO Tolerance Setting con el botón de alternancia.
2. **Configura las tolerancias:**
   * Se mostrarán tres campos:
     * Un campo para cada uno de los importes de tolerancia de **Freight**, **Charges** y **Tax**.
   * Cada campo tiene un menú desplegable correspondiente donde puedes elegir el tipo de tolerancia:
     * **Percent:** La tolerancia se define como un porcentaje.
     * **Value:** La tolerancia se define como un importe fijo.

<figure><img src="../../../../../../.gitbook/assets/image (409).png" alt="Additional PO Tolerance Setting enabled with Freight, Charges and Tax Tolerance each set to 5 percent"><figcaption><p>Tolerancia de flete, cargos e impuesto, cada una en el 5 por ciento.</p></figcaption></figure>
