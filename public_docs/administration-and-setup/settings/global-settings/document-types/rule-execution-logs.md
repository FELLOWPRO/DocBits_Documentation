# Registros de ejecución de reglas

Los **Rule Execution Logs** (registros de ejecución de reglas) muestran lo que hicieron sus reglas con un documento. Por cada evaluación de una regla que registra su ejecución, el registro conserva el resultado, el documento, la regla y el motivo. Úselos para averiguar por qué una regla de validación se activó o permaneció en silencio, por qué una regla de transformación cambió un valor o se omitió, y por qué una regla de selección de diseño eligió un diseño o no.

La misma página sirve para tres tipos de reglas:

* [Reglas de validación personalizadas](custom-validation-rules.md)
* [Reglas de transformación](transformation-rules/README.md)
* [Reglas de selección de diseño](layout-manager/layout-selection-rules.md)

## Cuándo se registra una regla

Una regla escribe entradas de registro solo si su opción **Log execution** está activada. La opción se define por regla y está **desactivada por defecto**, de modo que una regla nueva no deja rastro hasta que la active. Una vez activada, se registra cada evaluación de esa regla, incluidas las evaluaciones en las que la regla no se aplicó. En las reglas que se ejecutan por fila de tabla, se puede escribir una entrada por fila.

{% hint style="warning" %}
Active **Log execution** mientras analiza una regla y vuelva a desactivarlo después. La tabla de registros crece con cada evaluación. No encontramos ninguna retención ni limpieza automática de estas entradas, y la página no ofrece ninguna forma de eliminarlas. Una regla que se registra de forma permanente en un tipo de documento con mucho volumen genera un gran número de entradas.
{% endhint %}

## Abrir los registros

1. Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**.
2. En la tarjeta del tipo de documento, seleccione **Logs**.

El enlace **Logs** aparece en la tarjeta solo cuando al menos una de las funciones de reglas está activa para el tipo de documento: Manage Layouts, Custom Validation Rules o Transformation Rules. Actívelas en **Más ajustes** del tipo de documento (icono de engranaje). Los registros siempre pertenecen a un tipo de documento: cada búsqueda se limita al tipo de documento de la página.

Los administradores tienen una segunda vía de acceso desde el **Panel**. La acción de fila **Rule Execution Logs** de un documento abre la misma lista en un cuadro de diálogo a pantalla completa. El documento y su tipo de documento ya están rellenados, la búsqueda está establecida en **Document** y el tipo de regla en **Validation**; cambie el tipo de regla para ver las otras reglas del mismo documento. La acción se muestra solo cuando una de las funciones de reglas está activa para el tipo de documento.

La página es de solo lectura. No permite exportar, modificar ni eliminar entradas.

## Buscar y filtrar

<figure><img src="../../../../.gitbook/assets/rule-execution-logs-page-20261207-es.png" alt="La página Rule Execution Logs con los filtros de búsqueda sobre la tabla de entradas de registro"><figcaption><p>La página Rule Execution Logs: filtros arriba y una fila por evaluación debajo. Hasta que realice una búsqueda, la tabla indica qué debe introducir.</p></figcaption></figure>

La cabecera muestra el título, el tipo de documento y, tras una búsqueda válida, el número de entradas de registro. El botón de actualizar vuelve a cargar la lista.

DocBits no muestra de una vez todas las entradas de un tipo de documento. Primero indica qué desea buscar.

| Filtro | Qué hace |
| --- | --- |
| **Find by** | Elige cómo busca: **Rule key**, **Rule ID** o **Document**. |
| Campo de búsqueda | Introduzca el valor. Su etiqueta sigue a **Find by** (clave de regla, ID de regla o ID de documento). La búsqueda comienza poco después de dejar de escribir. Se requiere un valor. |
| **Rule Type** | **All**, **Validation**, **Transformation** o **Layout selection**. Cuando busca por **Document**, **Rule Type** es obligatorio. |
| **Outcome** | Limita la lista a un resultado, por ejemplo **failed**. Consulte la tabla de resultados más abajo. |
| **Executed** | **All**, **Executed** o **Not executed**. |
| **From Date** / **To Date** | Limita la lista por el momento de la evaluación. Ambos días se incluyen completos, de 00:00:00 a 23:59:59 UTC. Si **From Date** es posterior a **To Date**, la página muestra un error. |

Hasta que introduzca un valor, la tabla indica qué falta, por ejemplo *Search for a rule key, rule ID or document* o *Choose a rule type*. Si no hay coincidencias, muestra *No rule execution logs found*.

## Resultados

El **Outcome** depende del tipo de regla. El filtro ofrece todos los valores, sea cual sea el tipo de regla.

| Tipo de regla | Resultados |
| --- | --- |
| Validation | **passed**, **failed**, **skipped** |
| Transformation | **applied**, **no_change**, **skipped** |
| Layout selection | **matched**, **not_matched** |

**Executed** indica si se ejecutó la lógica de la regla. Una regla cuya condición **Applies when** excluye el documento se registra como no ejecutada.

## La tabla

Las entradas más recientes aparecen primero. La tabla no se puede ordenar y no tiene filtros por columna. Puede mostrar 10, 25 (predeterminado) o 50 entradas por página.

| Columna | Significado |
| --- | --- |
| **Executed At** | Cuándo se evaluó la regla. |
| **Outcome** | El resultado, mostrado como una etiqueta de color. |
| **Rule** | La clave de la regla y el tipo de regla. |
| **Scope** | Dónde actúa la regla, por ejemplo un campo de cabecera o una columna de tabla. |
| **Document ID** | El documento y su tipo de documento. Oculta cuando busca por documento, porque todas las filas pertenecen al mismo documento. |
| **Row** | La fila de la tabla, en las reglas que se ejecutan por fila. |
| **Severity** | La gravedad de la regla, en las reglas de validación. |

## Detalles de una entrada

Seleccione una fila para abrir los detalles a la derecha de la página.

<figure><img src="../../../../.gitbook/assets/rule-execution-log-detail.png" alt="Los detalles de una entrada de registro de una regla de transformación omitida, con el rastro de condiciones en Log Details"><figcaption><p>Los detalles de una entrada. El rastro muestra que la regla esperaba <code>abcd</code> y encontró <code>911892112</code> en el documento.</p></figcaption></figure>

Los detalles enumeran estos campos: **outcome**, **executed**, **rule_type**, **rule_key**, **rule_id**, **doc_id**, **doc_type**, **scope**, **target_field**, **row_index**, **severity**, **created_on** y **created_by**. En las entradas que escribió el propio motor de reglas, el creador aparece como **Rule engine**.

**Log Details** muestra el registro completo como JSON. Si la regla tiene una condición **Applies when**, el registro contiene el **rastro de condiciones**: un elemento por línea de condición con el operador, el campo, el valor esperado, el valor real del documento y si la línea se cumplió. Cómo leerlo se describe en [Leer el rastro de condiciones en los registros](rule-conditions-applies-when.md#leer-el-rastro-de-condiciones-en-los-registros).

## Preguntas habituales

| Pregunta | Cómo encontrar la respuesta |
| --- | --- |
| ¿Por qué se mostró un error de validación en un documento? | Busque por **Document**, elija **Rule Type** **Validation**, filtre **Outcome** por **failed** y abra la entrada. |
| ¿Por qué no se aplicó una regla? | Filtre **Executed** por **Not executed** o **Outcome** por **skipped** y lea el rastro de condiciones. |
| ¿Cambió algo mi transformación? | Busque por **Rule key** y compare **applied** y **no_change**. |
| ¿Qué diseño se eligió? | Elija **Rule Type** **Layout selection** y compruebe qué regla muestra **matched**. |

## Páginas relacionadas

* [Reglas de validación personalizadas](custom-validation-rules.md)
* [Reglas de transformación](transformation-rules/README.md)
* [Condiciones de la regla (se aplica cuando)](rule-conditions-applies-when.md)
* [Reglas de selección de diseño](layout-manager/layout-selection-rules.md)

**¿Qué regla ha marcado el campo?** · [Diagnóstico](../../../../practice/50-cases.md#set-6) · [Consultoría sénior · comprobar una regla](../../../../practice/50-cases.md#chat-3)
