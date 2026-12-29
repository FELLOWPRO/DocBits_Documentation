# Cálculo de fecha de vencimiento

<figure><img src="../../../.gitbook/assets/core6846-due-date-calculation-es.png" alt="Ajustes del cálculo de fecha de vencimiento"><figcaption><p>Ajustes del cálculo de fecha de vencimiento</p></figcaption></figure>

La página **Cálculo de la fecha de vencimiento** (**Ajustes → Procesamiento de documentos → Cálculo de la fecha de vencimiento**) controla cómo DocBits calcula la fecha de vencimiento de una factura, la fecha de vencimiento de su descuento por pronto pago (*Skonto*, una reducción del precio por pagar antes) y el código de asignación de AP.

**Cómo funciona el cálculo**

* DocBits calcula la **fecha de vencimiento de la factura** a partir de la fecha de la factura y de la condición de pago guardada para el proveedor identificado en sus datos maestros de proveedores. La condición de pago no se lee de la propia factura. Por ejemplo, si el proveedor tiene la condición `N30` (neto a 30 días), la fecha de vencimiento es 30 días después de la fecha de la factura.
* La **fecha de vencimiento del descuento** se calcula a partir de la fecha de la factura y de la condición de descuento que figura en la factura. Si la factura no muestra ninguna, DocBits recurre a la condición del proveedor.
* El **código de asignación de AP** se toma de un campo personalizado del registro maestro del proveedor (véase más abajo).
* El cálculo solo se ejecuta cuando DocBits ha identificado un proveedor y la factura tiene fecha de factura. Sin proveedor identificado o sin fecha de factura no se calcula nada.
* Si uno de estos campos ya contiene un valor, un (re)cálculo lo sobrescribe.
* El ajuste de fin de semana descrito más abajo se aplica en último lugar, tanto a la fecha de vencimiento de la factura como a la del descuento.

La página consta de la tarjeta **Cálculo de la fecha de vencimiento de la factura**, de las dos tarjetas de asignación **El plazo de descuento anula las suscripciones** y **Modificaciones de plazos de pago**, y de una referencia de los formatos admitidos. Haga clic en el encabezado de una columna de una tabla para ordenarla. Cada tarjeta se puede contraer con su flecha.

{% hint style="info" %}
No todo en esta página se guarda con el botón **Guardar**. **Guardar** almacena la convención de fin de semana y el campo del código de asignación de AP. **Mostrar campos calculados** y las tablas de asignación se guardan de inmediato al usarlos.
{% endhint %}

## Cálculo de la fecha de vencimiento de la factura

### Mostrar campos calculados

Active **Mostrar campos calculados** para que los campos de factura calculados (fecha de vencimiento, fecha de vencimiento del descuento, condiciones de pago y código de asignación de AP) aparezcan en los Ajustes de campos y como variables en la Búsqueda rápida y en las plantillas de correo. Los tipos de documento personalizados nunca se ven afectados.

* **Valor predeterminado:** desactivado.
* **Efecto:** el interruptor se guarda de inmediato, sin **Guardar**. Solo controla la visibilidad. DocBits calcula los campos en cualquier caso, por lo que desactivarlo no detiene el cálculo.
* **Cuándo activarlo:** cuando desee mostrar estos campos en el documento, buscarlos o usarlos en plantillas de correo.

### Tratamiento de fines de semana

Elija el **Gestión de fines de semana** para controlar cómo se ajusta una fecha de vencimiento que cae en sábado o domingo. Esto se aplica **tanto** a la fecha de vencimiento de la factura como a la del descuento. El valor predeterminado es **Ninguna**. Use **Guardar** para almacenar la elección.

| Convención | Efecto |
|------------|--------|
| **Ninguna** (predeterminado) | Mantener la fecha de calendario (sin ajuste). |
| **Siguiente** | Mover sábado/domingo al lunes siguiente. |
| **Anterior** | Mover sábado/domingo al viernes anterior. |
| **Más cercana** | Sábado → viernes, domingo → lunes. |
| **Siguiente modificada** | Lunes siguiente, salvo que cruce al mes siguiente; entonces el viernes anterior. |

Elija la convención que se corresponda con su ciclo de pagos o con sus contratos. Adelantar una fecha (**Anterior**) significa pagar antes de la fecha contractual, mientras que retrasarla (**Siguiente**) puede significar pagar después de ella y perder un plazo de descuento.

### Código de asignación de AP

Seleccione el **Campo de código de asignación de AP** (Custom Field 1 a 10, valor predeterminado **Custom Field 2**). DocBits copia sin cambios el valor de este campo personalizado del registro maestro del proveedor identificado en el código de asignación de AP de la factura. Ese código puede utilizarse después para enrutar las facturas automáticamente, por ejemplo a distintos aprobadores o grupos de cuentas por pagar. Use **Guardar** para almacenar la elección.

Si cambia el campo, asegúrese de que los datos maestros del proveedor contengan el valor de enrutamiento en ese campo; de lo contrario, el código queda vacío o recoge un valor equivocado.

## Anulaciones de condiciones de descuento

Use las **El plazo de descuento anula las suscripciones** para definir su propio significado de un código de descuento. Introduzca el código de descuento tal como aparece en la factura, o un prefijo del mismo (por ejemplo, `143`). La asignación fija el porcentaje y el número de días para la entrada coincidente más larga, de modo que una entrada del código completo prevalece sobre una entrada de un prefijo más corto. Deje **Porcentaje** o **Días** vacío para mantener la lectura estándar de esa parte (véase Formatos admitidos).

Haga clic en **Agregar mapeo** para agregar una fila con estos campos:

| Campo | Regla |
|-------|-------|
| **Prefijo** | Obligatorio, hasta 10 caracteres. |
| **Porcentaje** | De 0 a 100. |
| **Días** | De 0 a 365. |

La tabla muestra las columnas **Prefijo**, **Porcentaje**, **Días** y **Acciones**. Un porcentaje o un número de días igual o inferior a 0 significa que no hay descuento.

* **Añadir:** añadir una asignación surte efecto de inmediato.
* **Cambiar:** no existe una acción de edición. Haga clic en **Agregar mapeo** e introduzca de nuevo el mismo prefijo: la fila existente se sobrescribe.
* **Eliminar:** abra el menú de la fila (⋮), elija **Eliminar** y confirme.

Las asignaciones se aplican únicamente a su organización.

## Anulaciones de condiciones de pago

<figure><img src="../../../.gitbook/assets/core6846-payment-term-overwrites-es.png" alt="Anulaciones de condiciones de pago"><figcaption><p>Anulaciones de condiciones de pago</p></figcaption></figure>

Use las **Modificaciones de plazos de pago** para definir su propio significado de un código de condiciones de pago, por ejemplo un código específico de un proveedor o de su ERP. DocBits comprueba primero estas asignaciones, antes de la lectura estándar de un código. Haga clic en **Agregar mapeo** para agregar una fila con estos campos:

| Campo | Regla |
|-------|-------|
| **ERP Code** (columna **Código**) | Obligatorio, hasta 20 caracteres, se guarda en mayúsculas. |
| **Tipo de plazo** | Véase la tabla siguiente. Valor predeterminado: Net (Standard). |
| **Días** | De 0 a 365 (para Day of Month: de 1 a 31). |
| **Descripción** | Hasta 100 caracteres. |

| Tipo de plazo | Significado |
|---------------|-------------|
| **Net (Standard)** | Vence tras el número de días indicado a partir de la fecha de la factura. |
| **Receipt (Immediate)** | Vence en la fecha de la factura. |
| **DOM (Day of Month)** | Vence en un día fijo del mes (de 1 a 31). |
| **EOM (End of Month)** | Vence a fin de mes más el número de días indicado. |

* **Añadir:** añadir una asignación surte efecto de inmediato.
* **Cambiar:** no existe una acción de edición. Haga clic en **Agregar mapeo** e introduzca de nuevo el mismo código: la fila existente se sobrescribe.
* **Eliminar:** abra el menú de la fila (⋮), elija **Eliminar** y confirme.

## Formatos admitidos

DocBits reconoce los siguientes códigos de condiciones de pago y de descuento.

**Formatos de condiciones de pago admitidos**

| Formato | Ejemplo | Significado |
|---------|---------|-------------|
| Infor M3 | `N90`, `N30`, `B28` | Neto 90 / 30 / 28 días |
| Infor M3 | `NET` | Pago contra recepción |
| Infor M3 | `M20` | Día 20 del mes (este mes si la fecha de la factura es anterior al día 20; si no, el mes siguiente) |
| Infor M3 | `E15`, `EOM` | Fin de mes + 15 días; fin de mes |
| Infor ERP / SAP | `030`, `30` | Neto 30 días |
| Invertido (Reversed) | `14N`, `30N`, `15E` | Neto 14 / 30 días; fin de mes + 15 días |
| Códigos de texto | `REC`, `DUE`, `COD`, `CIA`, `ZRO`, `PRO`, `CIP`, `IC1`, `IRC` | Pago contra recepción |

Los valores marcadores como `-`, `XXX`, `ZZZ`, `TBD` y `PND` se ignoran.

**Formato de condiciones de descuento**

Las cifras anteriores a las dos últimas son el porcentaje de descuento; las dos últimas cifras son los días dentro de los cuales se debe pagar. Los prefijos especiales integrados son `5` = 0,5 %, `8` = 10 % y `9` = sin descuento.

| Código | Significado |
|--------|-------------|
| `210` | 2 % de descuento si se paga en 10 días |
| `314` | 3 % de descuento si se paga en 14 días |
| `510` | 0,5 % de descuento si se paga en 10 días |
| `545` | 0,5 % de descuento si se paga en 45 días |
| `0` | Sin descuento |

**Guías relacionadas** · [Procesamiento de documentos](README.md)
