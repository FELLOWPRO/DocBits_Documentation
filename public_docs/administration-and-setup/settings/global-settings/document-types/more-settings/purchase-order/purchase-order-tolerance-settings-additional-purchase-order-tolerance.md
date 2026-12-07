# Ajuste de tolerancias de órdenes de compra / Tolerancia adicional de órdenes de compra

Las tolerancias deciden cuánto puede diferir una factura del pedido de compra antes de que DocBits marque una discrepancia. Así se pueden aceptar sin trabajo manual pequeñas diferencias, por ejemplo una diferencia de redondeo en el precio unitario o un cargo de flete algo mayor. Esta página trata las tolerancias que se definen en los ajustes del tipo de documento: **PO Tolerance Setting** (cantidad y precio unitario) y **Additional PO Tolerance Setting** (flete, cargos e impuesto).

## Cuándo se aplican estas tolerancias

Estos valores se usan cuando el interruptor **PO Tolerance Setting** está activado. En ese caso, las tolerancias de precio unitario y cantidad proceden de los ajustes del tipo de documento de esta página y no del conjunto de reglas. En caso contrario se aplica la tolerancia de las reglas de coincidencia. Consulte [Reglas de Coincidencia de Órdenes de Compra](purchase-order-matching-rules.md), que además muestra una nota en el diagrama de reglas cuando se usan los ajustes del tipo de documento.

## **Ajuste para configurar las tolerancias de órdenes de compra**&#x20;

Vaya a **Ajustes → Procesamiento de documentos → Tipos de documentos**, seleccione el icono de engranaje (**Más ajustes**) en la tarjeta del tipo de documento, abra la sección **Purchase Order** y localice **PO Tolerance Setting**.

### **Cómo funciona**

Cuando está habilitado, este ajuste permite definir tolerancias para la **Cantidad** y/o el **Precio unitario**. Estas tolerancias pueden establecerse como un porcentaje o como un valor fijo. Esto significa que una factura puede desviarse de la orden de compra (OC) dentro del rango de tolerancia especificado sin ser marcada como una discrepancia, lo que proporciona flexibilidad y garantiza un procesamiento fluido.

{% hint style="info" %}
Las tolerancias funcionan en ambas direcciones: el valor de la factura puede ser mayor o menor que el valor de la OC dentro del rango permitido.
{% endhint %}

### **Configuración**

1. **Habilite el ajuste:**
   * Active PO Tolerance Setting con el botón de alternancia.
2. **Configure las tolerancias:**
   * Aparecerán dos campos:
     * Un campo para el **importe de tolerancia de cantidad**.
     * Un campo para el **importe de tolerancia de precio unitario**.
   * Detrás de cada campo hay un menú desplegable donde puede seleccionar el tipo de tolerancia:
     * **Percent:** un porcentaje del valor del pedido de compra. La página acepta un porcentaje de 1 a 100 y muestra un error fuera de ese rango.
     * **Value:** un importe fijo en el que puede diferir el valor. En la cantidad es un número de unidades; en el precio unitario, un importe en la moneda del pedido de compra.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance-es.png" alt="El bloque PO Tolerance Setting con la tolerancia de cantidad y de precio unitario"><figcaption><p>Tolerancia de cantidad y de precio unitario, cada una con un importe y un tipo (Percent o Value).</p></figcaption></figure>

### **Escenario de ejemplo:**

* Supongamos que la **tolerancia de precio unitario** está establecida en **5 %**.
* La orden de compra incluye dos líneas:
  * **Línea 1:** Precio unitario = **5.00**
  * **Línea 2:** Precio unitario = **2.00**
* En la factura:
  * **Línea 1:** El precio unitario se ajusta a **4.80** (**dentro** de la tolerancia del 5 %).
  * **Línea 2:** El precio unitario se ajusta a **2.20** (**fuera** de la tolerancia del 5 %).
* **Resultado:**
  * La línea 1 **no se marca** como discrepancia porque 4.80 está dentro del 5 % de 5.00.
  * La línea 2 **se marca** como discrepancia porque 2.20 supera la desviación permitida del 5 % respecto a 2.00. Ahora el usuario debe actuar para resolver la discrepancia antes de que la factura pueda seguir procesándose.

<figure><img src="../../../../../../.gitbook/assets/image (395).png" alt="Tabla de líneas que compara cantidades y precios unitarios del pedido y de la factura, con la segunda línea (2.00 frente a 2.20) resaltada"><figcaption><p>La segunda línea está resaltada porque 2.20 supera la tolerancia.</p></figcaption></figure>

## Ajuste para configurar la tolerancia adicional de órdenes de compra

Vaya a **Ajustes → Procesamiento de documentos → Tipos de documentos**, seleccione el icono de engranaje (**Más ajustes**) en la tarjeta del tipo de documento, abra la sección **Purchase Order** y localice **Additional PO Tolerance Setting**.

### **Cómo funciona**

Cuando está habilitado, este ajuste permite definir tolerancias para el **Flete**, los **Cargos** y/o el **Impuesto**. Estas tolerancias pueden establecerse como un porcentaje o como un valor fijo, lo que permite que las facturas varíen ligeramente respecto a los valores de la OC sin ser marcadas como discrepancias. Con una tolerancia de flete del 5 %, por ejemplo, un cargo de flete de 10,40 en la factura se acepta frente a 10,00 en el pedido de compra, mientras que 10,60 se marca.

{% hint style="info" %}
Al igual que los ajustes de tolerancia estándar, estas tolerancias se aplican en ambas direcciones.
{% endhint %}

### **Configuración**

1. **Habilite el ajuste:**
   * Active Additional PO Tolerance Setting con el botón de alternancia.
2. **Configure las tolerancias:**
   * Se mostrarán tres campos:
     * Un campo para cada uno de los importes de tolerancia de **Flete**, **Cargos** e **Impuesto**.
   * Cada campo tiene un menú desplegable donde puede elegir el tipo de tolerancia:
     * **Percent:** La tolerancia se define como un porcentaje.
     * **Value:** La tolerancia se define como un importe fijo.

<figure><img src="../../../../../../.gitbook/assets/image (396).png" alt="Additional PO Tolerance Setting activado con las tolerancias de flete, cargos e impuesto, cada una en el 5 por ciento"><figcaption><p>Tolerancia de flete, cargos e impuesto, cada una en el 5 por ciento.</p></figcaption></figure>
