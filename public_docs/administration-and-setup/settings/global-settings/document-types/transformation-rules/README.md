# Reglas de transformación

## Del valor extraído a la verificación posterior

<figure><img src="../../../../../.gitbook/assets/process-transformation-en-20261103.png" alt="How transformation rules work: An extracted value becomes a specifically processed value."><figcaption><p><em>Imagen · inglés</em> — Un valor extraído se convierte en un valor procesado de forma específica. El diagrama es esquemático; la configuración activa de su organización determina el comportamiento real.</p></figcaption></figure>

Una transformación modifica datos existentes; no vuelve a ejecutar el OCR. Lee una entrada, comprueba su condición, ejecuta los pasos configurados y vuelve a escribir el resultado. Si la condición no se cumple, la regla se omite.

**Ejemplo:** Una celda de la tabla de datos contiene `STK`. Una asignación de valores que se aplica al proveedor escribe `PCE`. El PO matching posterior utiliza entonces el código de unidad normalizado. Pruebe también un valor que ya esté normalizado y un valor al que la regla no deba aplicarse.

1. **Disparador:** Las reglas se ejecutan después de la extracción y de nuevo cada vez que se guarda el documento con datos de extracción modificados. La opción **Also run after master data lookup** añade una pasada adicional después del lookup de datos maestros y antes de la comparación de pedidos.
2. **Orden:** Dentro de una ejecución, los ámbitos se procesan en este orden: las reglas de **Header field** y de **Field group** juntas (por prioridad) → **Routing** → **Table rows** → **Table column**. Dentro de un ámbito, la prioridad y la clave de la regla determinan el orden. Se ejecutan todas las reglas que coinciden, una tras otra; no existe «la primera coincidencia gana» (consulte [Cuando varias reglas escriben el mismo destino](#cuando-varias-reglas-escriben-el-mismo-destino)).
3. **Efecto:** Una regla de tabla de datos puede cambiar o eliminar líneas de artículo. Esto puede cambiar el número de filas y los requisitos previos para la comparación de pedidos. Reemplazar filas que ya se habían comparado puede eliminar una asignación existente.
4. **Control:** Compare la entrada, la vista previa y el resultado guardado. Cuando el registro de ejecución está habilitado, el rastro de la condición muestra por qué se aplicó u omitió una regla.

**Compruebe las repeticiones:** Una regla no debe cambiar su valor ya preparado cada vez que se guarda. Utilice pasos idempotentes adecuados, una fuente sin cambios o la ejecución única prevista. Los detalles y ejemplos aparecen a continuación; [las reglas de comparación de pedidos](../more-settings/purchase-order/purchase-order-matching-rules.md) explican la asignación posterior.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules/v1/es.mp4" %}

## Ejemplo práctico

[Corregir un error de OCR en un número de pedido](correct-po-number-ocr-error.md): cambie el prefijo `060` afectado por `06O`, conserve los caracteres restantes y verifique los valores no afectados.

## Descripción general

**Ámbito:** Una regla se aplica a uno de los siguientes elementos:

* un **header field** (número de factura, moneda, ID fiscal del proveedor …),
* un **field group**: un campo dentro de un grupo repetible del diseño, que se procesa una vez por cada copia del grupo,
* una **column** de cada fila de una tabla de datos (unidad, número de artículo, base de precio …),
* las **rows** de una tabla de datos (vaciarlas, añadir una fila),
* un **atributo del documento** — hoy la suborganización a la que pertenece (**Routing**).

Cada regla **lee** un valor, lo envía a través de un breve **pipeline** de pasos y **vuelve a escribir** el resultado. Las reglas se ejecutan antes de la comparación de pedidos; consulte [Cuándo se ejecutan las reglas](#cuando-se-ejecutan-las-reglas) para ver las pasadas exactas. Si una regla debe ejecutarse en un orden fijo respecto a la validación o a los scripts, compruebe primero el registro de ejecución.

Las reglas de transformación sustituyen la mayoría de los pequeños scripts que las organizaciones solían escribir para «recortar siempre este campo», «asignar los códigos de unidad de este proveedor», «añadir el prefijo que espera nuestro ERP» o «agrupar las líneas de este proveedor en una única línea de total» — con un formulario, una vista previa en vivo y sin código.

### Problemas que resuelven

| Requisito | Regla |
| --- | --- |
| Un proveedor imprime el número de factura sin el prefijo `INV-` que espera nuestro ERP | Header field _Invoice Number_, solo para ese proveedor: Trim → UPPERCASE → Affix: añadir prefijo `INV-` |
| Los proveedores envían códigos de unidad alemanes (`STK`, `Std`) y el ERP espera códigos UN/ECE (`PCE`, `HUR`) | Table column _UNIT_: Map values `STK → PCE`, `KG → KGM`, `Std → HUR` |
| Los números de artículo llegan con un prefijo como `Art.-Nr. 4711` | Table column _ITEM\_NUMBER_: Affix: quitar prefijo `Art.-Nr.` |
| Los ID fiscales contienen espacios y puntos | Header field _Supplier Tax ID_: Sanitise, conservar alfanumérico |
| Un proveedor se compara por el total, no por líneas | Table rows: Clear all rows → Add a row with el importe neto |
| Todos los documentos de determinados proveedores pertenecen a una suborganización | Routing: establecer la suborganización cuando _Supplier ID is one of …_ |
| Las fechas deben escribirse en un formato fijo en un campo de texto libre | Header field: Reformat date `%d.%m.%Y` |
| El número de pedido está en el campo equivocado (por ejemplo, en _Invoice Number_) | Header field _Purchase Order_: leer de _Invoice Number_, solo cuando _Purchase Order is empty_ |
| El número de pedido lleva ceros iniciales o un prefijo que el pedido no tiene | Header field _Purchase Order_: Trim `0` a la izquierda, o Affix: quitar prefijo |
| Los números de artículo difieren de las líneas del pedido en mayúsculas y minúsculas, espacios o prefijos | Table column _ITEM\_NUMBER_: Affix: quitar prefijo → Sanitise → UPPERCASE |

## Activar las reglas de transformación

Las reglas de transformación se activan **por tipo de documento** mediante un **administrador de la organización**. El interruptor está **desactivado por defecto**: mientras esté desactivado para un tipo de documento, no se ejecuta ninguna de sus reglas, aunque existan.

1. Vaya a **Settings → Document Processing → Document Types**.
2. Haga clic en el icono de **ajustes** (engranaje) de la tarjeta del tipo de documento.
3. Abra **Transformation Rules** y active el interruptor (está desactivado hasta que lo haga). Haga clic en **Manage transformation rules** para abrir la lista.

<figure><img src="../../../../../.gitbook/assets/doc-type-rule-toggles-20261207-es.png" alt="Los interruptores de reglas en los ajustes adicionales de un tipo de documento, incluido Reglas de transformación"><figcaption><p>El interruptor de Reglas de transformación en los ajustes adicionales de un tipo de documento</p></figcaption></figure>

La tarjeta del tipo de documento muestra ahora un enlace **Transformation Rules** y un enlace **Logs** para los registros de ejecución.

## La lista de reglas

La lista muestra todas las reglas del tipo de documento, ordenadas por **prioridad** y después por nombre. Este **no** es el orden en que se ejecutan las reglas: cuando se procesa un documento, primero va el ámbito (consulte [Cuándo se ejecutan las reglas](#cuando-se-ejecutan-las-reglas)); la prioridad solo decide el orden dentro de un ámbito.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-list-20261207-es.png" alt="La lista de reglas de transformación con números de posición, filtros de ámbito, los botones Exportar e Importar y el menú abierto de una regla"><figcaption><p>La lista de reglas: posición, etiquetas de ámbito y filtros arriba, Exportar e Importar en la barra de herramientas y el menú de una regla.</p></figcaption></figure>

### Qué muestra una tarjeta de regla

* **Número de posición y tirador de arrastre** a la izquierda (consulte [Cambiar el orden](#cambiar-el-orden)).
* El **nombre** de la regla y el resumen de una frase de lo que hace.
* **Chips**: el ámbito (**Header**, **Table rows**, **Table column**, **Field group**, **Routing**), el número de pasos, **once per doc** (Run only once per document), **after lookup** (Also run after master data lookup), el origen de la regla (véase más abajo), **created via assistant/MCP** (la regla la creó el asistente de ajustes o la interfaz MCP, no el constructor) y **Log execution** cuando el registro está activado.
* Quién modificó la regla y cuándo.
* Un interruptor **Active**. Desactivar una regla la conserva pero impide que se ejecute. Activar o desactivar una regla **System default** crea su propia copia de ella.
* Un menú **⋮** con **Customize** (reglas System default), **Duplicate**, **Reset to default** (reglas de sistema personalizadas) y **Delete**.

Sobre la lista puede buscar, filtrar por ámbito (**All**, **Header**, **Table**, **Column**, **Group**, **Routing**) y por **Active / Inactive**, y usar **Export**, **Import** y **New rule**.

Las reglas proceden de tres orígenes, igual que en las reglas de validación, mostrados en tres colores con una leyenda: reglas **System default** incluidas con DocBits (use **Customize** para obtener una copia editable), reglas de sistema **Customized** (**Reset to default** restaura el original) y reglas **Custom** que usted haya creado.

### Cambiar el orden

Arrastre una tarjeta de regla por su tirador a una nueva posición. DocBits guarda el nuevo orden como la **prioridad** de las reglas (0, 1, 2 …); las reglas con un número más bajo se ejecutan antes dentro de su ámbito. Solo se guardan las reglas cuya posición cambió. Arrastrar solo está disponible mientras no haya ninguna búsqueda o filtro activo. Si mueve una regla **System default**, DocBits crea primero su propia copia de ella.

Use el orden con criterio cuando dos reglas escriben el mismo destino (véase más abajo).

### Exportar e importar reglas

**Export** abre un selector en el que elige las reglas que desea exportar; DocBits las descarga como un único archivo JSON (`transformation_rules_<tipo de documento>_<fecha>.json`). **Import** acepta ese archivo mediante arrastrar y soltar o selección de archivo. Si ya existe una regla con la misma clave, usted elige cómo resolver el conflicto:

* **Skip**: conservar la regla existente e ignorar la importada.
* **Rename**: importar la regla con una clave nueva junto a la existente.

Cuando termina la importación, una lista de resultados muestra, para cada regla, si se **creó**, se **reactivó**, se **renombró**, se **omitió** o **falló**. Use la exportación y la importación para mover reglas entre tipos de documento o entornos. Compruebe las reglas importadas en la vista previa en vivo antes de fiarse de ellas.

<figure><img src="../../../../../.gitbook/assets/transformation-export-picker-20261207-es.png" alt="El selector de exportación de la lista de reglas de transformación para elegir las reglas que se exportan"><figcaption><p>El selector de exportación: elija las reglas que van al archivo JSON.</p></figcaption></figure>

## Crear una regla

Haga clic en **New rule**. El editor tiene tres pasos a la izquierda y una **Live preview** a la derecha. En la parte superior resume la regla en una frase mientras la construye.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-scope-20261207-es.png" alt="Las cinco tarjetas de ámbito del constructor de reglas: Campo de encabezado, Filas de la tabla, Columna de tabla, Grupo de campo y Enrutamiento"><figcaption><p>Las cinco tarjetas de ámbito del constructor de reglas: Campo de encabezado, Filas de la tabla, Columna de tabla, Grupo de campo y Enrutamiento.</p></figcaption></figure>

### Paso 1 — Qué y dónde

**What does this rule change?** — el ámbito:

| Ámbito | Cambios | Destino | Se ejecuta |
| --- | --- | --- | --- |
| **Header field** | un valor por documento | un campo de cabecera, p. ej. _Invoice Number_ | una vez por documento |
| **Table rows** | filas de artículo completas — vaciarlas o añadir filas | una tabla de datos, p. ej. `INVOICE_TABLE` | una vez por documento |
| **Table column** | un valor en cada fila de artículo | una tabla de datos y una columna, p. ej. `INVOICE_TABLE` / `UNIT` | una vez por fila |
| **Field group** | un campo dentro de un grupo repetible del diseño (subgrupo) | un grupo de campos y el campo que contiene; la fuente puede ser otro campo del mismo grupo | una vez por copia del grupo |
| **Routing** | un atributo del documento — hoy la suborganización | _suborganización_ | una vez por documento |

Con **Field group**, elija además el grupo en **Field group**; el selector está vacío cuando ningún diseño del tipo de documento tiene un grupo repetible. A continuación, introduzca el **Rule Name** (el **Rule key** se genera a partir de él), elija el **Target field** / **Table name** / **Target column** y, opcionalmente, una **Description**. **Log execution** escribe una entrada de registro por cada aplicación — útil mientras ajusta una regla.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-field-group-20261207-es.png" alt="Paso 1 de una regla de transformación con el ámbito Grupo de campo seleccionado y el selector de grupo"><figcaption><p>Paso 1 con el ámbito Grupo de campo: elija el grupo y después el campo de destino dentro de él.</p></figcaption></figure>

### Paso 2 — Cuándo se ejecuta

* **Always** — la regla se ejecuta en todos los documentos del tipo.
* **Only when…** — la regla se ejecuta solo si una condición es verdadera, por ejemplo _Supplier ID is HP0000278_. En las reglas de **Table column** la condición puede usar las columnas de la fila actual y se comprueba fila por fila. Consulte [Rule Conditions (Applies when)](../rule-conditions-applies-when.md) para ver todos los campos, operadores y ejemplos. Una condición también puede examinar el texto del propio documento (campos **Document text** como _Document Content_ y _First Page Content_, marcados como **Slower**) — consulte [Document text](../rule-conditions-applies-when.md#document-text-doc).

Dos opciones controlan con qué frecuencia se aplica la regla:

| Opción | Efecto |
| --- | --- |
| **Run only once per document** | Normalmente las reglas se ejecutan de nuevo en cada guardado. Con esta opción activada, la regla se aplica **como máximo una vez** a un documento y después queda terminada para él. Una pasada en la que las condiciones no coinciden no cuenta, así que la regla aún puede aplicarse en un guardado posterior. Necesario para pasos que volverían a cambiar el valor en cada guardado (consulte [Idempotencia](.#ejecucion-unica-e-idempotencia)) y para reglas de tabla de datos que no deben reconstruir las líneas otra vez. |
| **Also run after master data lookup** | Ejecuta la regla en una pasada adicional después de rellenar los datos del lookup (por ejemplo, los datos maestros del proveedor) y antes de la comparación de pedidos. Úsela cuando la regla necesite un valor que proporciona un lookup. La regla se sigue ejecutando también en las etapas habituales. Una regla de ejecución única con esta opción se retiene durante la pasada posterior a la extracción; si se omite el lookup, una pasada posterior aún puede aplicarla. |

### Paso 3 — El pipeline

<figure><img src="../../../../../.gitbook/assets/s150-transformation-rule-pipeline.png" alt="Processing steps of a transformation rule in the English editor."><figcaption><p>Pasos de procesamiento de una regla de transformación en el editor en inglés.</p></figcaption></figure>

* **Read from** — **el propio campo (o columna)** o **otro campo**. Leer de otro campo permite rellenar un campo a partir de otro distinto, por ejemplo copiar el número de pedido desde un campo de texto libre.
* **Steps** — el valor pasa por los pasos **de arriba abajo**; la salida de un paso es la entrada del siguiente. Añada pasos con **+ Add a step**, reordénelos con las flechas y elimínelos con **✕**. Cada paso muestra a su derecha el valor intermedio del ejemplo.
* **Write to** — el destino del paso 1. DocBits escribe el valor almacenado y actualiza automáticamente el valor mostrado a continuación.

### Los pasos

En los ejemplos siguientes, `·` marca un espacio para que los espacios iniciales, finales y repetidos sigan siendo visibles. Introduzca un espacio real en DocBits, no el símbolo `·`.

<figure><img src="../../../../../.gitbook/assets/transformation-step-menu-20261207-es.png" alt="El menú de pasos del constructor de reglas con todos los pasos agrupados por finalidad"><figcaption><p>Todos los pasos, agrupados por finalidad</p></figcaption></figure>

| Paso | Ajustes | Ejemplo entrada → salida |
| --- | --- | --- |
| **Change case** | UPPERCASE, lowercase, Title Case, Capitalise first | `inv-4711` → `INV-4711` |
| **Trim** | lado (both, left, right); caracteres (vacío = espacio en blanco) | `··4711·` → `4711`; con caracteres `0` y lado left: `004711` → `4711` |
| **Pad** | longitud, carácter de relleno, lado | longitud 10, `0`, left: `4711` → `0000004711` |
| **Truncate** | longitud máxima | 10: `ABCDEFGHIJKL` → `ABCDEFGHIJ` |
| **Affix** | añadir prefijo, añadir sufijo, quitar prefijo, quitar sufijo; texto | añadir prefijo `INV-`: `4711` → `INV-4711`; quitar prefijo `Art.-Nr.` : `Art.-Nr. 4711` → `4711` |
| **Sanitise** | conservar solo (alfanumérico, letras, dígitos, alfanumérico + espacio) o eliminar los caracteres indicados | conservar alfanumérico: `DE 123.456.789` → `DE123456789` |
| **Take a slice** | inicio, longitud o fin | inicio 0, longitud 4: `2026-09-29` → `2026` |
| **Extract** | patrón, grupo de captura | patrón `PO[- ]?(\d+)`, grupo 1: `Order PO-45001234` → `45001234` |
| **Find & replace** | patrón, Replace with, recuento (0 = todos) | patrón `\s+`, reemplazar por un espacio: `ACME····GmbH` → `ACME·GmbH` |
| **Map values** | asignaciones (from → to), valor cuando no hay coincidencia (vacío = mantener la entrada), ignorar mayúsculas y minúsculas | `STK → PCE`: `stk` → `PCE` |
| **Reformat date** | patrón de salida (`%d.%m.%Y`, `%m/%d/%Y`, `%Y-%m-%d`, `%d %b %Y`) | `%d.%m.%Y`: `2026-09-29` → `29.09.2026` |
| **Format number** | configuración regional (de\_DE, en\_US, en\_GB, fr\_FR), decimales mín. y máx. | de\_DE, 2 decimales: `1234.5` → `1234,50` |
| **Fix value** | el valor | escribe siempre el valor, sea cual sea el contenido del campo |
| **Clear** | – | vacía el campo |

**Capitalise first** convierte `hELLO wORLD` en `Hello world`; **Title Case** lo convierte en `Hello World`. Ambos modos pasan a minúsculas las letras restantes.

Las reglas de **Table rows** usan dos pasos distintos, que actúan sobre filas en lugar de sobre valores:

| Paso | Efecto |
| --- | --- |
| **Clear all rows** | elimina todas las filas extraídas. Las filas añadidas por un paso posterior se conservan. |
| **Add a row** | añade una fila **después de la última fila** o **antes de la primera fila**. Para cada columna elija **Value** (un valor fijo) o **Field** (el valor de un campo de cabecera). Las columnas que omita quedan vacías. |

{% hint style="info" %}
**Reformat date** espera la fecha tal como DocBits la almacena internamente (`YYYY-MM-DD`). Aplíquela al propio campo, no a un texto que ya contenga una fecha con formato.
{% endhint %}

### Live preview

La vista previa en vivo ejecuta la regla sobre un ejemplo mientras la construye:

* **Sample input** — escriba un valor tal como llegaría del documento. En las reglas de tabla de datos, introduzca el número de filas extraídas (**Sample table**) y los valores de los campos que leen las filas nuevas (**Row source values**).
* **Condition values** — en las reglas con condición, escriba los valores de los campos de la condición. La vista previa muestra **Conditions match — rule runs** o **Conditions do not match — rule is skipped**.
* Debajo se ve el valor tras **cada paso** y el resultado final que se escribiría («invoice\_id → INV-230620-03A», o «sin cambios»).

**Espacios en los valores de ejemplo:** el `·` siguiente representa un espacio normal. Los marcadores hacen legible la entrada; introduzca espacios reales en **Sample input**.

| Paso | Entrada de ejemplo (espacios mostrados como `·`) | Resultado |
| --- | --- | --- |
| Trim, ambos lados | `··4711·` | `4711` |
| Find & replace: `\s+` por un espacio | `ACME····GmbH` | `ACME·GmbH` |

Trim elimina los espacios en blanco de los extremos; no colapsa los espacios entre palabras. En Find & replace, introduzca un espacio real en **Replace with**.

No se guarda nada mientras usa la vista previa. Haga clic en **Save** para almacenar la regla.

## Ejemplos

### Limpiar el número de factura de un proveedor

Header field **Invoice Number** · solo cuando _Supplier ID is HP0000278_ · Trim → Change case UPPERCASE → Affix añadir prefijo `INV-`. Ejemplo `··230620-03a·` → `INV-230620-03A` (`·` = un espacio). Consulte la captura de pantalla del pipeline anterior.

### Asignar códigos de unidad

Table column **INVOICE\_TABLE / UNIT** · siempre · Trim → Map values `STK → PCE`, `KG → KGM`, `Std → HUR`, **Ignore case when matching** activado, valor sin coincidencia vacío (mantener la entrada).

<figure><img src="../../../../../.gitbook/assets/s150-transformation-column-value-map.png" alt="Value mapping for a table column in the transformation editor."><figcaption><p>Asignación de valores para una columna de tabla de datos en el editor de transformaciones.</p></figcaption></figure>

### Una única línea de total para un proveedor comparado por el total

Table rows **INVOICE\_TABLE** · solo cuando _Supplier ID is HP0000278_ · Clear all rows → Add a row with `POSITION` = valor `001`, `QUANTITY` = valor `1`, `NET_AMOUNT` = campo _Total Net Amount_.

<figure><img src="../../../../../.gitbook/assets/s150-transformation-add-row-columns.png" alt="Unsaved transformation step to add a table row."><figcaption><p>Paso de transformación sin guardar para añadir una fila a una tabla de datos.</p></figcaption></figure>

El orden importa: **Clear all rows** debe ir **antes** de **Add a row**. El editor le avisa si no es así («Clear all rows runs after Add a row …»), y también avisa si un paso **Add a row** no va precedido de **Clear all rows**, porque entonces la regla añadiría otra copia de la fila en cada guardado. Combine esta regla con una regla de comparación de pedidos por total que esté activa para documentos de una línea.

### Rellenar el pedido desde el campo del número de factura

Header field **Purchase Order** · solo cuando _Purchase Order is empty_ · **Read from** _Invoice Number_ → Trim → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-po-from-invoice-number.png" alt="The rule builder for the rule that fills Purchase Order from Invoice Number, with the live preview"><figcaption><p>La regla y su vista previa en vivo: <code>po-4711</code> pasa a <code>PO-4711</code> en <code>purchase_order</code>. Regla de ejemplo en un tipo de documento de prueba.</p></figcaption></figure>

Algunos proveedores imprimen el número de pedido donde la extracción espera el número de factura. Entonces **Invoice Number** contiene el número de pedido y **Purchase Order** está vacío, y el comparador de pedidos no encuentra nada con lo que coincidir. Esta regla copia el valor antes de que empiece la comparación. Un documento con exactamente este problema puede pasar de _not matched_ a _fully matched_ al guardarlo con la regla. La regla solo se ejecuta mientras **Purchase Order** está vacío, así que nunca sobrescribe un número que se extrajo correctamente.

### Hacer comparables los números de artículo para la comparación de pedidos

Table column **INVOICE\_TABLE / ITEM\_NUMBER** · siempre · Affix: quitar prefijo `Art.-Nr.` → Sanitise: conservar alfanumérico → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-item-number-compare.png" alt="The rule builder for the item number rule with the live preview"><figcaption><p>La vista previa en vivo muestra cada paso: <code>Art.-Nr. ab-12/3</code> pasa a <code>AB123</code></p></figcaption></figure>

Si la factura indica `Art.-Nr. ab-12/3` y el pedido tiene `AB123`, las líneas no coinciden. La regla lleva el valor de la factura a la forma del pedido. Compruebe la forma que usan sus pedidos y adapte los pasos.

### Más ejemplos

| Objetivo | Ámbito | Condición | Pasos |
| --- | --- | --- | --- |
| Eliminar espacios y puntos del ID fiscal | Header _Supplier Tax ID_ | siempre | Sanitise: conservar alfanumérico |
| Quitar el prefijo de artículo | Column _ITEM\_NUMBER_ | siempre | Affix: quitar prefijo `Art.-Nr.` |
| Números de proveedor de 10 dígitos | Header _Supplier ID_ | siempre | Trim → Pad longitud 10 con `0`, left |
| Extraer el número de pedido de un texto de referencia | Header _Purchase Order_, leer de otro campo | solo cuando _Purchase Order is empty_ | Extract `PO[- ]?(\d+)`, grupo 1 |
| Usar siempre una moneda para un proveedor | Header _Currency_ | solo cuando _Supplier ID is 10040_ | Fix value `CHF` |
| Eliminar un valor extraído incorrectamente | Header _Discount Term_ | solo cuando _Supplier ID is 20723_ | Clear |
| Base de precio por unidad | Column _UNIT\_PRICE\_PER_ | solo cuando _row.UNIT\_PRICE\_PER is empty_ | Fix value `1` |
| Dirigir proveedores a una suborganización | Routing | _Supplier ID is one of_ `10040, 10041` | assign a fixed sub-organisation |
| Quitar los ceros iniciales del número de pedido | Header _Purchase Order_ | siempre | Trim caracteres `0`, left |
| Conservar solo los dígitos del número de pedido | Header _Purchase Order_ | siempre | Sanitise: conservar solo dígitos (`PO-45001234` → `45001234`) |
| Recortar una referencia de pedido demasiado larga | Header _Purchase Order_ | solo cuando _Supplier ID is 20723_ | Truncate a 10 caracteres |
| Añadir al número de pedido el prefijo que espera su ERP | Header _Purchase Order_ | solo cuando _Supplier ID is 10040_ | Affix: añadir prefijo `4500` |
| Escribir los importes tal como los lee su ERP | Header _Total Amount_ | siempre | Format number, locale `de_DE`, 2 decimales |
| Eliminar los espacios dentro de los números de artículo | Column _ITEM\_NUMBER_ | siempre | Sanitise: quitar los caracteres (espacio) |
| Usar mayúsculas en los números de artículo | Column _ITEM\_NUMBER_ | siempre | Change case UPPERCASE |
| Enviar los pedidos de una planta a una suborganización | Routing | _Purchase Order starts with_ `4500` | assign a fixed sub-organisation |

## Reglas de routing (suborganización)

Una regla de **Routing** no cambia un campo. Marca un atributo en el documento cuando coinciden sus condiciones — hoy la **suborganización**. Elija **Assign a fixed sub-organisation** y selecciónela en la lista, o **Map from a field** para asignar valores de un campo extraído a suborganizaciones. El documento pasa entonces a pertenecer a esa suborganización, con sus usuarios, permisos y ajustes. Un valor que no sea una suborganización válida nunca se escribe.

## Cuándo se ejecutan las reglas

* **Durante el procesamiento**, después de la extracción, con una pasada adicional después del lookup de datos maestros para las reglas que tienen activada **Also run after master data lookup**. Una regla de ejecución única con esa opción se retiene durante la pasada posterior a la extracción; si se omite el lookup, una pasada posterior aún puede aplicarla. El orden relativo de los scripts depende de su disparador.
* En **cada guardado** del documento en el que hayan cambiado los datos extraídos. Las reglas sin **Run only once per document** se aplican de nuevo cada vez.
* Dentro de una pasada, las reglas se ejecutan en este orden: las reglas de **Header** y de **Field group** juntas (por prioridad) → **Routing** → **Table rows** → **Table column**. Por tanto, una regla de columna se aplica también a las filas que acaba de añadir una regla de tabla de datos. Dentro de un ámbito, las reglas se ejecutan por prioridad y luego por clave de regla. El orden de la lista de la página de ajustes (prioridad entre todos los ámbitos) no es, por tanto, el orden de ejecución entre ámbitos.

### Cuando varias reglas escriben el mismo destino

DocBits no se detiene en la primera regla que coincide. **Se ejecuta cada regla cuya condición coincide**, una tras otra, y cada una escribe su destino. Si dos reglas escriben el mismo campo, la que se ejecuta después sobrescribe el resultado de la anterior. Prefiera una regla por destino, o fije la prioridad (arrastrar y soltar) de modo que la regla que debe prevalecer se ejecute la última.

### Errores

* Si la condición de una regla no se puede evaluar, la regla cuenta como **no coincidente** y se omite; el error se escribe en los registros.
* Si una expresión regular de un paso **Extract** o **Find & replace** tarda demasiado, DocBits la detiene y deja el valor **sin cambios**.

### Ejecución única e idempotencia

La mayoría de los pasos dan el mismo resultado cuando se ejecutan sobre su propia salida — recortar un valor ya recortado, volver a asignar `PCE`, añadir un prefijo que ya está presente. Estas reglas pueden ejecutarse sin riesgo en cada guardado.

El editor actual trata **Take a slice**, **Extract** y **Find & replace** como pasos dependientes de la posición y exige **Read from another field**, de modo que su entrada queda separada del destino. **Run only once per document** no elimina esta restricción. Cuando el requisito sea reemplazar un prefijo de forma condicional, use los [dos pasos Affix del ejemplo del prefijo de pedido](correct-po-number-ocr-error.md).

## Reglas de transformación y comparación de pedidos

Las reglas se ejecutan **antes** de la comparación de pedidos, así que pueden preparar exactamente lo que lee el comparador:

| El comparador lee | Una regla puede | Ejemplo |
| --- | --- | --- |
| El número de pedido de la cabecera | copiarlo desde otro campo, extraerlo de un texto, quitar prefijos y ceros iniciales | [Rellenar el pedido desde el campo del número de factura](.#rellenar-el-pedido-desde-el-campo-del-numero-de-factura) |
| Los números de artículo de las líneas | quitar prefijos, eliminar caracteres especiales, unificar mayúsculas y minúsculas | [Hacer comparables los números de artículo](.#hacer-comparables-los-numeros-de-articulo-para-la-comparacion-de-pedidos) |
| Los códigos de unidad | asignar los códigos del proveedor a los suyos | [Asignar códigos de unidad](.#asignar-codigos-de-unidad) |
| El número de líneas | agrupar las líneas en una única línea de total | [Una única línea de total](.#una-unica-linea-de-total-para-un-proveedor-comparado-por-el-total) |

Las reglas de tabla de datos y las reglas de columna cambian lo que ve el comparador de pedidos:

* Una regla de tabla de datos que **reconstruye** líneas (por ejemplo, vaciar todas las filas y añadir una línea de total) mantiene una coincidencia de pedido existente siempre que produzca **las mismas líneas otra vez** — los valores se comparan por significado, así que `1.0` y `1.00` son la misma línea. Las líneas conservan su identidad y la coincidencia sobrevive a cada guardado.
* Si una regla **reemplaza o elimina líneas que estaban comparadas**, la coincidencia no se puede mantener. El documento registra entonces qué regla la descartó, la pantalla Purchase Order Matching lo muestra como motivo («_The PO match could not be saved: the transformation rule "…" rebuilt the table_») y los administradores reciben un enlace a la regla. El **historial de coincidencias** del documento muestra un paso _Transformation rules_ antes de la primera etapa de comparación con las reglas que se ejecutaron.
* El número de líneas después de las reglas es lo que cuentan las [condiciones de activación](../more-settings/purchase-order/purchase-order-matching-rules.md#condiciones-de-activacion) de las reglas de comparación. Una regla que agrupa una factura en **una** línea solo tiene sentido junto con una regla de comparación por total que esté activa para documentos de una línea (`[[count(table_lines)]] >= 1`).

## Registros

Con **Log execution** activado, cada aplicación de la regla se escribe en **Document Types → (document type) → Logs**, con el resultado (aplicada, sin cambios, omitida), el documento y — en las reglas omitidas — el rastro de la condición que explica por qué. Consulte [Registros de ejecución de reglas](../rule-execution-logs.md) y [Leer el rastro de la condición](../rule-conditions-applies-when.md#leer-el-rastro-de-condiciones-en-los-registros).

## Buenas prácticas

* **Un propósito por regla.** «Limpiar el número de factura» y «Asignar códigos de unidad» son dos reglas, no una.
* **Construya con la vista previa en vivo**, usando valores reales copiados de documentos, incluidos los atípicos (espacios, minúsculas, prefijos).
* **Limite las reglas específicas de proveedor con una condición** en lugar de dejarlas ejecutarse sobre todo.
* **Prefiera pasos idempotentes.** Use la ejecución única solo donde la necesite.
* **Vigile la coincidencia de pedidos** después de añadir reglas de tabla de datos; compruebe el historial de coincidencias de algunos documentos.
* **Desactive Log execution** cuando la regla funcione.

## Solución de problemas

| Síntoma | Qué comprobar |
| --- | --- |
| La regla no cambió nada | ¿Está activa y está la función habilitada para el tipo de documento? ¿Es verdadera la condición para este documento (valor exacto, incluidos espacios y mayúsculas)? ¿Se ha aplicado ya al documento una regla de **run once**? Compruebe el rastro del registro. |
| El valor vuelve a cambiar en cada guardado | Compruebe los pasos y sus condiciones. Los pasos dependientes de la posición requieren un campo de origen separado en el editor actual; Run only once no elimina esa restricción. |
| Una tabla de datos gana una fila más en cada guardado | Un paso **Add a row** sin **Clear all rows** antes. Añada primero el paso de vaciado o active la ejecución única. |
| La coincidencia de pedido se pierde tras guardar | Una regla de tabla de datos reemplazó las líneas comparadas. El motivo del documento indica la regla; haga que la regla reproduzca las mismas líneas o configúrela para ejecutarse una sola vez. |
| Una regla de comparación nunca se ejecuta después de la transformación | La regla cambió el número de líneas; ajuste la condición de activación de la regla de comparación. |
| La regla necesita un valor de los datos maestros del proveedor, pero sigue vacío | Active **Also run after master data lookup**. |
| Un campo tiene un valor distinto del que debería escribir la regla | Otra regla puede escribir el mismo destino más tarde. Compruebe el orden de la lista (número de posición) y el orden de ejecución por ámbito; gana la regla posterior. |
| Una fecha no se reformatea | Reformat date espera `YYYY-MM-DD` como entrada. |

## Relacionado

* [Condiciones de regla (Applies when)](../rule-conditions-applies-when.md) — las condiciones en detalle
* [Reglas de validación personalizadas](../custom-validation-rules.md) — comprobar los valores transformados
* [Reglas de selección de diseño](../layout-manager/layout-selection-rules.md) — elegir el diseño que usa un documento
* [Reglas de comparación de pedidos](../more-settings/purchase-order/purchase-order-matching-rules.md)

## Formación práctica detallada

[Reglas de transformación: ejemplos prácticos](complete-practical-guide.md) reúne entradas y resultados probados por paso, contraejemplos, los límites de la vista previa y nueve breves tutoriales en vídeo.
