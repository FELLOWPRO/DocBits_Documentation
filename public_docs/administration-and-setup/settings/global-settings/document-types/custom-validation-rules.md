# Reglas de validación personalizadas

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/custom-validation-rules/v1/es.mp4" %}

## Descripción general

Las reglas de validación personalizadas permiten a un administrador definir **sus propias comprobaciones** sobre los datos que DocBits extrae de un documento, sin escribir un script y sin esperar a un cambio del producto.

Una regla responde a tres preguntas:

1. **¿Dónde** se muestra el problema? En un campo de encabezado o en una celda de una fila de tabla.
2. **¿Cuándo** se aplica la regla? Siempre, o solo para los documentos (o filas) que cumplen una condición; consulta [Condiciones de la regla (Se aplica cuando)](rule-conditions-applies-when.md).
3. **¿Qué** debe cumplirse? Un campo tiene que estar relleno, coincidir con un formato, estar dentro de un rango, coincidir con una lista, compararse correctamente con otro campo o cuadrar.

Cuando la comprobación falla, DocBits marca el campo o la celda en la **pantalla de validación** y muestra tu mensaje, exactamente igual que una comprobación integrada. Con la gravedad **Error**, el documento no se puede validar hasta que se corrija el problema. Con **Warning**, el documento también queda retenido, pero el usuario puede liberarlo confirmando el mensaje en el campo, sin cambiar el valor; consulta [Confirmar una advertencia en la pantalla de validación](custom-validation-rules.md#acknowledge-a-warning-on-the-validation-screen).

Las reglas se definen por **tipo de documento** y se ejecutan en cada documento de ese tipo: durante el procesamiento y cada vez que se guarda el documento.

Cualquiera que pueda abrir los ajustes puede leer las reglas y probarlas. Crear, editar, activar, importar y eliminar reglas requiere un **administrador de la organización**; los demás usuarios reciben un error «organization administrator required».

### Problemas que resuelven

| Requisito de negocio | Sin reglas personalizadas | Con una regla personalizada |
| ------------------------------------------------------------ | -------------------------------------- | ------------------------------------------------------------------------------------------------- |
| Las facturas alemanas de más de 250 EUR deben mostrar el NIF del proveedor | un script, o los usuarios tienen que recordarlo | **Required** en Supplier Tax ID, _applies when_ el origen es DE y el importe total es mayor que 250 |
| Los números de factura de un proveedor siempre tienen el formato `INV-123456` | las erratas llegan al ERP | **Pattern** `^INV-\d{6}$` en Invoice Number para ese proveedor |
| Cada línea de artículo necesita una cantidad mayor que cero | se exportan líneas con cantidad 0 | **Range** (mínimo 0.01) en la columna Quantity |
| La fecha de vencimiento no debe ser anterior a la fecha de la factura | ejecuciones de pago erróneas | **Compare fields**: Due Date igual o posterior a Invoice Date |
| Las líneas deben sumar el importe neto | solo la comprobación integrada fija | **Formula** `sum(row.NET_AMOUNT) == header.total_net_amount` con tu propia tolerancia |
| Solo se permiten las monedas que conoce tu ERP | errores de exportación en el ERP | **List of Values** en Currency |
| Marcar valores inusuales sin obligar a corregirlos | un script, o los usuarios tienen que recordarlo | cualquier regla con la gravedad **Warning**: el usuario confirma el valor con **Acknowledge** |

## Activar las reglas de validación personalizadas

Las reglas de validación personalizadas se activan **por tipo de documento**. No hay un interruptor para toda la organización.

1. Ve a **Settings → Document Processing → Document Types**.
2. En la tarjeta del tipo de documento, haz clic en el icono de **ajustes** (engranaje).
3. Abre la sección **Custom Validation Rules** y activa el interruptor.
4. Haz clic en **Manage validation rules** para abrir la lista de reglas.

<figure><img src="../../../../.gitbook/assets/doc-type-rule-toggles-20261207.png" alt="The rule toggles in the additional settings of a document type: Manage Layouts, Custom Validation Rules and Transformation Rules"><figcaption><p>Los interruptores de Manage Layouts, Custom Validation Rules y Transformation Rules</p></figcaption></figure>

A partir de este momento, la tarjeta del tipo de documento también muestra un enlace **Validation Rules** y un enlace **Logs** para los registros de ejecución.

<figure><img src="../../../../.gitbook/assets/doc-types-rules-links.png" alt="The document type card with the Validation Rules link"><figcaption><p>Los enlaces de la tarjeta del tipo de documento</p></figcaption></figure>

{% hint style="warning" %}
**El interruptor cambia la forma en que se ejecutan las comprobaciones de importes.** Mientras las reglas de validación personalizadas están activadas para un tipo de documento, las comprobaciones de importes las realizan reglas: la comprobación de totales («importe total = importe neto + importe de impuestos») vuelve a aparecer como una **regla del sistema predeterminada activa** (`totals_sum_check_us` / `totals_sum_check_eu`), así que no hace falta volver a crearla. Las comprobaciones de importe de línea / descuento (`line_total_math*`) son reglas del sistema predeterminadas que están **inactivas** de forma predeterminada; activa la que encaje con tus documentos si dependes de ella. Consulta [Reglas System default](custom-validation-rules.md#system-default-rules-catalog). Todas las demás validaciones de campos (campos obligatorios, formatos, datos maestros) siguen ejecutándose.
{% endhint %}

## La lista de reglas

**Document Types → (document type) → Validation Rules** enumera todas las reglas del tipo de documento.

<figure><img src="../../../../.gitbook/assets/validation-rules-list-20261207.png" alt="The Custom Validation Rules list with the Field group level filter, the Import and Export buttons and the open row menu of a rule"><figcaption><p>La lista de reglas: filtro por nivel y estado, Import y Export en la barra de herramientas, y el menú de fila con Edit, Duplicate, Export y Delete.</p></figcaption></figure>

Cada tarjeta muestra el nombre y la descripción de la regla, y las insignias de su **nivel** (Header / Line / Table / Field group), su **gravedad** (Error / Warning), el **campo** al que se asocia el error y su **origen**. Usa el interruptor de la derecha para activar o desactivar una regla, y el menú **⋮** para editarla, duplicarla, exportarla o eliminarla. Filtra la lista por nivel (**All / Header / Line / Table / Field group**) y por estado (**All / Active / Inactive**), o búscala. Cada tarjeta muestra también quién modificó la regla por última vez y cuándo. El interruptor se guarda de inmediato.

La barra de herramientas tiene los botones **Import** y **Export**. Export escribe las reglas del tipo de documento en un archivo; Import lee un archivo así en el mismo tipo de documento u otro, o en otra organización. El menú **⋮** de una regla ofrece también **Export** para esa regla individual. Comprueba las reglas importadas con **Test rule** antes de confiar en ellas.

### Reglas System default, Customized y Custom

| Origen | Qué es | Qué puedes hacer |
| ------------------ | -------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **System default** | Una regla que DocBits incluye para todas las organizaciones. | No se puede editar directamente: el constructor muestra «This is a system default rule and cannot be edited.» Haz clic en **Customize** para crear tu propia copia editable, o desactívala para detenerla en tu organización. |
| **Customized** | Una regla System default que tu organización ha modificado o desactivado. | Edítala como una regla propia. **Reset to Default** elimina tu copia y devuelve la original. |
| **Custom** | Una regla creada por tu organización. | Editar, **Duplicate**, **Delete**. |

Los cambios en las reglas System default nunca afectan a otras organizaciones.

### Catálogo de reglas System default

DocBits incluye estas reglas System default para el tipo de documento Invoice (varias se ofrecen también para otros tipos de documento, como las notas de crédito). Activa las que necesites; Active significa que la regla se ejecuta sin ninguna acción por tu parte.

| Clave de la regla | Comprueba | Estado predeterminado |
| --- | --- | --- |
| `totals_sum_check_us`, `totals_sum_check_eu` | Importe total = importe neto + importe de impuestos (tolerancia 0.05 / 0.10; se omite en documentos electrónicos) | **Active** |
| `line_total_math`, `line_total_math_discount`, `line_total_math_discount_percent`, `line_total_math_discount_per_unit` | Total de línea = cantidad × precio unitario, con las variantes de descuento | Inactive |
| `lines_sum_matches_net` | Las líneas suman el importe neto (Warning) | Inactive |
| `de_vat_id_format`, `iban_format_sepa`, `tax_rate_allowed_de` | Formato del NIF-IVA alemán, formato IBAN SEPA, tipos impositivos alemanes permitidos | Inactive |
| `invoice_date_not_future`, `due_date_after_invoice_date` | Verosimilitud de fechas | Inactive |
| `line_quantity_positive` | Cantidad mayor que cero en las líneas | Inactive |

## Crear una regla

Haz clic en **New rule**. El constructor tiene tres pasos. **Test rule** y **Save** están arriba a la derecha. **Save** guarda la regla y la activa de inmediato; desactívala en la lista si todavía no debe ejecutarse.

### Paso 1 — Name & scope

<figure><img src="../../../../.gitbook/assets/validation-rule-step1-20261207.png" alt="Step 1 of the validation rule builder with the four rule levels Header field, Table line, Whole table and Field group"><figcaption><p>Paso 1 para una regla de campo de encabezado. Los cuatro botones de nivel deciden qué puede ver la regla y dónde acaba el error.</p></figcaption></figure>

| Ajuste | Qué hace |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Rule level** | Qué examina la regla y dónde se muestra el error; consulta [Niveles de regla](custom-validation-rules.md#rule-levels). |
| **Severity** | **Error** marca el campo como no válido y bloquea la validación hasta que se corrija el valor. **Warning** también retiene el documento, pero el usuario puede liberarlo con **Acknowledge** en la pantalla de validación sin cambiar el valor. |
| **Rule Name** | Se muestra en la lista, en los registros y a los administradores. Haz que describa la regla («Supplier tax ID required for German invoices»). |
| **Rule key** | Una clave técnica generada a partir del nombre. Se mantiene igual cuando más adelante renombras la regla. Haz clic en el lápiz para elegir tu propia clave antes del primer guardado; después queda fija. |
| **Description** | Explicación opcional para otros administradores. |
| **Table name** | _Solo Table line._ La tabla cuyas filas se comprueban, por ejemplo `INVOICE_TABLE`. |
| **Attach error to field / column** | El campo (o, en las líneas de tabla, la columna) que muestra el error en la pantalla de validación. |
| **Log execution** | Escribe una entrada de registro por cada evaluación, incluido por qué se aplicó la regla o no. Consulta [Registros de ejecución de reglas](rule-execution-logs.md). |

#### Niveles de regla

| Nivel | Se ejecuta | El error se muestra en | Puede leer | Regla típica |
| ---------------- | ----------------------------------------------- | --------------------------- | -------------------------------------------------------------------------------- | ---------------------------------------------------- |
| **Header field** | una vez por documento | un campo de encabezado | `header.*`, `doc.*` | «Supplier tax ID is required for German invoices» |
| **Table line** | una vez por cada fila de la tabla seleccionada | la celda de la fila que falla | `row.*` (la fila actual), `header.*`, `doc.*` | «Quantity must be greater than zero» |
| **Whole table** | una vez por documento, mirando todas las filas en conjunto | un campo de encabezado | totales de las filas (`sum()`, `count()`, `min()`, `max()`), `header.*`, `doc.*` | «The line net amounts must add up to the net amount» |
| **Field group** | una vez por cada instancia de un grupo de campos | la instancia del grupo de campos | los campos del grupo (`group.*`), `header.*`, `doc.*` | una comprobación que se aplica a cada instancia de un grupo de campos repetido |

Las reglas **Whole table** solo ofrecen la comprobación **Formula**; las demás comprobaciones no están disponibles en este nivel. En una regla **Field group**, el paso 1 muestra un selector **Field group** (la regla aparece en la lista con la insignia *Field group · nombre*).

<figure><img src="../../../../.gitbook/assets/validation-rule-field-group-20261207.png" alt="Step 1 of a Field group rule with the Field group picker next to the rule name and key"><figcaption><p>Paso 1 de una regla Field group: el selector Field group sustituye al campo de destino. El selector está vacío cuando ningún diseño tiene un grupo repetible.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-step1-20261207.png" alt="Step 1 for a table line rule with the table name and the column that shows the error"><figcaption><p>Una regla de línea de tabla: la tabla y la columna que muestran el error</p></figcaption></figure>

### Paso 2 — Applies when

Decide si la regla se ejecuta para todos los documentos o solo para algunos. Déjalo vacío para comprobar todos los documentos. En caso contrario, añade líneas de condición —por ejemplo «Document Origin is Deutsch» y «Total Amount greater than 250»— y combínalas con **All** / **ANY** y grupos anidados.

<figure><img src="../../../../.gitbook/assets/applies-when-nested-example.png" alt="An Applies when condition"><figcaption><p>La comprobación solo se ejecuta para documentos alemanes de más de 250 con EUR o sin moneda</p></figcaption></figure>

En las reglas de línea de tabla, la condición también puede usar las columnas de la fila actual y se evalúa **fila por fila**: las filas que no coinciden simplemente no se comprueban.

<figure><img src="../../../../.gitbook/assets/applies-when-row-condition.png" alt="A row condition"><figcaption><p>Solo se comprueban las líneas de artículo (filas con número de artículo)</p></figcaption></figure>

Las condiciones se explican en detalle —cada campo, operador y regla de comparación, con muchos ejemplos— en [Condiciones de la regla (Se aplica cuando)](rule-conditions-applies-when.md). Una condición sobre el encabezado o sobre toda la tabla también puede mirar el texto del propio documento (campos **Document text** como _Document Content_ y _First Page Content_, marcados **Slower**); consulta [Texto del documento](rule-conditions-applies-when.md#document-text-doc).

### Paso 3 — Comprobar: qué debe cumplirse

Elige una comprobación. Los ajustes situados debajo de las tarjetas cambian según la comprobación que elijas.

<figure><img src="../../../../.gitbook/assets/validation-rule-step3-checks-20261207.png" alt="Step 3 of the rule builder with the seven checks Required, Formula, Pattern, Range, Compare fields, Allowed values and List of Values"><figcaption><p>Las siete comprobaciones. Required no necesita más ajustes.</p></figcaption></figure>

#### Required — el campo debe tener un valor

Falla cuando el campo está vacío (ausente o solo con espacios). Sin más ajustes.

Úsala junto con **Applies when** para hacer que un campo sea obligatorio **de forma condicional**. Un campo que siempre debe estar relleno se configura mejor como campo obligatorio en los ajustes del campo.

> _Supplier Tax ID is required_ — se aplica cuando _Document Origin is Deutsch_ y _Total Amount greater than 250_.

#### Formula — los importes deben cuadrar

Una comparación aritmética. La expresión contiene exactamente **una** comparación (`==`, `!=`, `>`, `>=`, `<`, `<=`); ambos lados pueden usar `+ - * /`, números, paréntesis y referencias a campos.

<figure><img src="../../../../.gitbook/assets/validation-rule-formula-20261207.png" alt="A Whole table rule with the Formula check, a tolerance and placeholders in the error message"><figcaption><p>Una fórmula de tabla completa con una tolerancia y marcadores de posición en el mensaje. Las reglas Whole table solo ofrecen la comprobación Formula.</p></figcaption></figure>

* Haz clic en los chips que hay debajo de la expresión para insertar funciones y prefijos de campo: `sum()`, `count()`, `min()`, `max()`, `default()`, `coalesce()`, `header.`, `doc.`. Mientras escribes un nombre de campo, se abre una lista de campos coincidentes.
* `sum(row.NET_AMOUNT)`, `count(row.ITEM_NUMBER)`, `min(...)`, `max(...)` funcionan sobre todas las filas y solo están disponibles en el nivel **Whole table**. `count()` cuenta las filas en las que la columna está rellena.
* `default(header.discount, 0)` usa `0` cuando el campo está vacío; `coalesce(header.a, header.b, 0)` usa el primer valor relleno.
* **Tolerance**: para `==` y `!=`, las diferencias de hasta este importe cuentan como iguales. Usa `0.01` o `0.05` para absorber el redondeo. No tiene efecto en `<`, `>`, `<=` ni `>=`.
* Los importes vacíos o ilegibles cuentan como `0`. Una división por cero omite la regla en lugar de provocar un error.
* En el mensaje de error, `{actual}` se sustituye por el resultado del lado izquierdo y `{expected}` por el resultado del lado derecho.

Ejemplos:

| Finalidad | Nivel | Expresión | Tolerancia |
| ------------------------------------------ | ------------ | -------------------------------------------------------------------------- | --------- |
| Los totales de encabezado son coherentes | Header field | `header.total_amount == header.total_net_amount + header.total_tax_amount` | 0.01 |
| Las líneas suman el importe neto | Whole table | `sum(row.NET_AMOUNT) == header.total_net_amount` | 0.05 |
| Importe de línea = cantidad × precio unitario | Table line | `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE` | 0.01 |
| Impuestos no superiores al 19 % del importe neto | Header field | `header.total_tax_amount <= header.total_net_amount * 0.19` | – |
| Al menos una línea | Whole table | `count(row.ITEM_NUMBER) >= 1` | 0 |

#### Pattern — coincidir con un formato / regex

El valor debe coincidir con una **expresión regular**. La expresión busca dentro del valor, así que ancla la expresión con `^` (inicio) y `$` (fin) cuando todo el valor deba coincidir. Marca **Case-insensitive match** si las mayúsculas y minúsculas no importan.

| Formato | Expresión regular |
| -------------------------------------------------- | -------------------------------- |
| `INV-` seguido de seis dígitos | `^INV-\d{6}$` |
| NIF-IVA alemán | `^DE\d{9}$` |
| Pedido de compra que empieza por 45 y tiene 10 dígitos | `^45\d{8}$` |
| Solo dígitos | `^\d+$` |
| IBAN (comprobación aproximada) | `^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$` |

#### Range — entre el mínimo y el máximo

El valor debe ser un número entre **Minimum** y **Maximum** (ambos incluidos). Rellena uno o los dos. Un valor que no sea un número falla. Se entienden importes con formato como `1.234,56`.

Los límites se escriben como números simples: un signo opcional y dígitos, con la coma aceptada como separador decimal (`0,5`). Los separadores de miles, los exponentes y las palabras se rechazan al guardar, con un aviso de que el límite no es un número. Rellena al menos un límite, porque un rango sin mínimo ni máximo no se guarda, y mantén el mínimo igual o inferior al máximo.

<figure><img src="../../../../.gitbook/assets/validation-rule-line-range-20261207.png" alt="A table line rule with the Range check and a minimum of 0.01"><figcaption><p>Range solo con un mínimo: las cantidades deben ser al menos 0.01</p></figcaption></figure>

#### Compare fields — p. ej., fecha de vencimiento ≥ fecha de factura

Compara el valor de un campo con otro campo, con **hoy** o con un valor fijo, mediante _igual a_, _distinto de_, _mayor que_, _menor que_, _igual o posterior a (≥)_ o _igual o anterior a (≤)_. Los números se comparan como números y las fechas como fechas.

* Due Date **on or after (≥)** Invoice Date
* Invoice Date **on or before (≤)** hoy — sin facturas con fecha futura
* Discount **less than** 100

#### Allowed values — de una lista fija

El valor debe ser uno de los valores que escribes, **uno por línea**. Opcionalmente, sin distinguir mayúsculas. Adecuado para listas cortas y estables (`EUR`, `CHF`, `USD`).

#### List of Values — de un LOV con nombre

Como _Allowed values_, pero los valores proceden de una **List of Values** compartida que se gestiona en **Settings › List of Values**. Elige la lista en lugar de volver a escribirla; cuando la lista cambia, la regla usa los nuevos valores (tras un breve retardo de caché). Solo cuentan los valores de las entradas de la lista, no sus etiquetas.

{% hint style="info" %}
Salvo **Required**, todas las comprobaciones **se superan cuando el valor está vacío**. Una regla Pattern sobre el pedido de compra no se queja de las facturas sin pedido de compra. Si un valor vacío también es un problema, añade una regla Required, o limita la regla con _Applies when … is not empty_.
{% endhint %}

#### Mensaje de error y código de error

* **Mensaje de error mostrado al usuario que procesa** — el texto de la pantalla de validación. Di qué está mal **y** qué hacer: «Supplier tax ID is missing. German invoices over 250 EUR must show it.»
* **Código de error** — un código técnico corto, por ejemplo `REQUIRED_CONDITIONAL`, `FORMAT_MISMATCH`, `OUT_OF_RANGE`, `DATE_ORDER`, `LINES_HEADER_MISMATCH`, `VALUE_NOT_ALLOWED`. Aparece en las exportaciones y en los registros y te permite agrupar errores.

#### Cuándo se omite un campo al guardar

Una regla de validación necesita una posición en la página del documento. Si un campo lleva un valor pero no tiene posición en la página, no se puede asociar ninguna regla a él, y entonces el guardado no informa de un éxito sin más: DocBits nombra cada campo omitido y avisa de que la regla no se guardó para él.

Dale una posición al campo en la plantilla o en el mapeo y vuelve a guardar la regla.

## Probar regla

Haz clic en **Test rule** para ejecutar la versión actual de la regla —guardada o no— contra un documento. Introduce un **Document ID** o cambia a **By Document JSON** y pega datos extraídos. **Nothing is saved** y el documento no se modifica.

El resultado es uno de tres desenlaces:

| Resultado | Significado |
| ------------------------------------ | -------------------------------------------------------------------------------------------------------------------- |
| **Rule failed — error raised** | La condición coincidió y la comprobación falló. El mensaje se muestra exactamente como lo vería el usuario. |
| **Rule passed** | La condición coincidió y la comprobación se superó. Las reglas de línea de tabla muestran el resultado por fila («4 of 4 checked rows passed»). |
| **Rule skipped — scope not matched** | La condición _Applies when_ era falsa para este documento, así que no se comprobó nada y no se generó ningún error. |

<figure><img src="../../../../.gitbook/assets/validation-rule-test-failed-20261207.png" alt="Test rule dialog showing Rule failed with the configured error message"><figcaption><p>El documento de prueba no tiene número de pedido de compra: la regla falla y muestra el mensaje configurado.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-test-skipped-20261207.png" alt="Test rule dialog showing Rule skipped, scope not matched"><figcaption><p>La condición Applies when no coincide con el documento de prueba, así que la regla se omite y no se genera ningún error.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-test.png" alt="Test rule: per-row results"><figcaption><p>Una regla de línea de tabla informa de cada fila comprobada</p></figcaption></figure>

Prueba cada regla nueva con al menos un documento que deba fallar, uno que deba superarla y uno que deba omitirse.

## Cuándo se ejecutan las reglas

* **Durante el procesamiento**, junto con las demás validaciones, después de las reglas de extracción y transformación.
* **En cada guardado** del documento en la pantalla de validación.
* **Tras un cambio de regla**, los documentos existentes **no** se vuelven a comprobar todos a la vez. Cada documento se vuelve a comprobar con las nuevas reglas la próxima vez que se guarde o se reprocese. Los documentos ya exportados no se ven afectados.
* Las reglas con gravedad Error se ejecutan antes que las reglas con gravedad Warning; dentro de cada grupo, el orden lo fija la clave de la regla. No hay ajuste de prioridad. Un campo muestra **un** error: si dos reglas fallan en el mismo campo, gana la primera; las reglas posteriores no lo sobrescriben.
* Las advertencias se recogen por separado y nunca ocultan un error: un campo que también incumple una regla estricta muestra solo el error y no hay nada que confirmar en él.
* Si una regla no se puede evaluar —por ejemplo, una división por cero en una fórmula— se omite. Una regla defectuosa nunca marca un documento como no válido por error.

## Confirmar una advertencia en la pantalla de validación

Una regla que falla con la gravedad **Warning** retiene el documento igual que un error: hasta que se confirme el campo, el documento no se puede validar. La diferencia está en lo que tiene que hacer el usuario.

En la pantalla de validación, el mensaje de la regla aparece debajo del campo, junto con el botón **Acknowledge**. Un clic confirma todas las advertencias de ese campo sin cambiar su valor. El mensaje se sustituye entonces por la nota **Acknowledged. Changing the value asks again.**

La confirmación pertenece al valor para el que se dio. Si el usuario edita el valor, lo vuelve a extraer o el campo se vuelve a comprobar con un resultado distinto, la advertencia vuelve y hay que confirmarla de nuevo. Un campo que muestra en su lugar un error estricto no se puede confirmar: ahí hay que corregir el valor.

En un documento de solo lectura el botón no se muestra, así que una advertencia tiene que resolverla alguien que pueda editar el campo.

El botón **Acknowledge** se ofrece para los campos de encabezado.

## Logs

Activa **Log execution** en una regla para registrar sus evaluaciones. La opción está desactivada de forma predeterminada. Cada evaluación aparece entonces en **Document Types → (document type) → Logs**, con el resultado (**passed**, **failed** o **skipped**), el documento y la traza de la condición que explica el motivo. La misma página muestra también los registros de las reglas de transformación y de selección de diseño.

Busca por clave de la regla, ID de la regla o documento, y acota la lista por tipo de regla, resultado, si la regla se ejecutó y un intervalo de fechas. Consulta [Registros de ejecución de reglas](rule-execution-logs.md) para ver los filtros, las columnas, el detalle de las entradas y las notas sobre el crecimiento de la tabla. Desactiva de nuevo **Log execution** cuando hayas terminado de analizar la regla.

## Recetas

Copia estas reglas como punto de partida. Las claves de campos y columnas son las del tipo de documento estándar **Invoice**; adáptalas a tus tipos de documento.

**1. NIF del proveedor para facturas alemanas de más de 250 EUR** Header field · Error · asociar a _Supplier Tax ID_ · Applies when **All**: _Document Origin_ is _Deutsch_, _Total Amount_ greater than _250_ · Check **Required** · Mensaje «Supplier tax ID is missing. German invoices over 250 EUR must show it.» · Código `REQUIRED_CONDITIONAL`.

**2. Los totales de encabezado cuadran** (una variante más estricta de la regla del sistema predeterminada activa `totals_sum_check_*`) Header field · Error · asociar a _Total Amount_ · siempre · **Formula** `header.total_amount == header.total_net_amount + header.total_tax_amount`, tolerancia `0.01` · Mensaje «Total {actual} does not equal net plus tax ({expected}).»

**3. Las líneas suman el importe neto** (similar a la regla del sistema predeterminada inactiva `lines_sum_matches_net`) Whole table · Error · asociar a _Total Net Amount_ · siempre · **Formula** `sum(row.NET_AMOUNT) == header.total_net_amount`, tolerancia `0.05` · Mensaje «Line net amounts add up to {actual}, but the invoice net amount is {expected}.» · Código `LINES_HEADER_MISMATCH`.

**4. La cantidad debe ser positiva en las líneas de artículo** Table line · Error · tabla `INVOICE_TABLE`, columna `QUANTITY` · Applies when _row.ITEM\_NUMBER_ is not empty · **Range** mínimo `0.01` · Código `OUT_OF_RANGE`.

**5. Importe de línea = cantidad × precio unitario** Table line · Warning · columna `NET_AMOUNT` · siempre · **Formula** `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`, tolerancia `0.01`.

**6. Formato del número de factura de un proveedor** Header field · Error · _Invoice Number_ · Applies when _Supplier ID_ is _20723_ · **Pattern** `^INV-\d{6}$`.

**7. La fecha de vencimiento no es anterior a la fecha de la factura** Header field · Error · _Due Date_ · siempre · **Compare fields** Due Date _on or after (≥)_ Invoice Date · Código `DATE_ORDER`.

**8. Sin facturas con fecha futura** Header field · Error · _Invoice Date_ · siempre · **Compare fields** Invoice Date _on or before (≤)_ hoy.

**9. Solo monedas aprobadas (confirmar en lugar de corregir)** Header field · **Warning** · _Currency_ · siempre · **List of Values** _approved\_currencies_ · Código `VALUE_NOT_ALLOWED`. El usuario tiene que confirmar la advertencia antes de que el documento se pueda validar.

**10. Pedido de compra obligatorio a partir de 5,000** Header field · Error · _Purchase Order_ · Applies when _Total Amount_ greater than _5000_ · **Required**.

## Buenas prácticas

* **Empieza con una advertencia.** Como al guardar se activa una regla de inmediato, elige la gravedad **Warning** para una regla nueva, obsérvala unos días (Test rule, registros) y después cámbiala a **Error**. Los usuarios no están obligados a corregir el valor, pero se les detiene hasta que confirman cada coincidencia.
* **Una regla, un mensaje.** Varias reglas pequeñas con mensajes claros se entienden mejor que una fórmula grande.
* **Usa Applies when en lugar de copias.** Una regla con una condición es mejor que cinco copias para cinco proveedores.
* **Sé tolerante con el dinero.** Da siempre una tolerancia a las fórmulas de importes.
* **Llama a las reglas por la regla de negocio**, no por la técnica («Due date not before invoice date», no «Compare rule 3»).
* **Desactiva Log execution** cuando una regla funcione; escribe una entrada en cada guardado.

## Resolución de problemas

| Síntoma | Qué comprobar |
| ------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| La regla nunca genera un error | ¿Está activada la función para el tipo de documento y la regla está **Active**? Ejecuta **Test rule** en el documento: «skipped» significa que _Applies when_ era falso. |
| No se informa de un campo vacío | Solo **Required** informa de valores vacíos. Añade una regla Required. |
| Las comprobaciones de importe de línea no se ejecutan | Las reglas del sistema predeterminadas `line_total_math*` están inactivas de forma predeterminada. Activa la que corresponda o crea una regla Formula (receta 5). La comprobación de totales es una regla del sistema predeterminada activa. |
| Una regla modificada no tiene efecto en un documento | Los documentos se vuelven a comprobar en su siguiente guardado. Guarda o reprocesa el documento. |
| Un Pattern coincide con valores que no debería | Los patrones buscan dentro del valor. Ancla con `^` y `$`. |
| Solo se muestra uno de dos errores en un campo | Un campo solo muestra la primera regla que falla (los errores antes que las advertencias). Asocia una de las reglas a otro campo o fusiónalas en una sola regla. |
| Faltan columnas de tabla en _Applies when_ | Solo están disponibles en el nivel **Table line**. |
| La regla System default no se puede cambiar | Haz clic en **Customize** para crear tu propia copia. |

## Relacionado

* [Condiciones de la regla (Se aplica cuando)](rule-conditions-applies-when.md) — las condiciones en profundidad
* [Reglas de transformación](transformation-rules/) — corrige los valores antes de validarlos
* [Reglas de selección de diseño](layout-manager/layout-selection-rules.md) — elige el diseño que usa un documento
* [Configurar la validación y la puntuación de coincidencia](fields/setting-validation-and-match-score.md) — ajustes de validación por campo

**¿Cómo hago obligatorio el número de factura?** · [Campos y reglas](../../../../practice/50-cases.md#set-3)
