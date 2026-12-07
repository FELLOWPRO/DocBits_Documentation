# Script

<figure><img src="../../../../../.gitbook/assets/scripts-list-20261207-es.png" alt="La lista de scripts de un tipo de documento con las tarjetas de script (orden de ejecución, disparador, versión e interruptor Activo) y los controles de búsqueda, filtro y ordenación"><figcaption><p>La lista de scripts de un tipo de documento.</p></figcaption></figure>

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits Explicación de los scripts de documentos: automatice la lógica personalizada en su flujo de trabajo de documentos
{% endembed %}

## Para qué sirven los scripts

Los scripts automatizan reglas específicas de su organización, de modo que las personas no tengan que aplicarlas a mano en la pantalla de validación. Usos típicos en DocBits:

* **Limpiar y normalizar valores**, por ejemplo convertir símbolos de moneda a códigos ISO o rellenar números de referencia (consulte [Formatear y combinar campos](scripting-in-docbits/sample-scripts/more-examples.md)).
* **Aplicar reglas de negocio**, por ejemplo exigir un número de pedido solo en las facturas de compra o crear una tarea de aprobación para importes elevados (consulte [Tarea por Monto Elevado](scripting-in-docbits/sample-scripts/task-high-amount.md) y [Campos Obligatorios Dinámicos](scripting-in-docbits/sample-scripts/dynamic-required-fields.md)).
* **Comprobar datos frente a otros datos**, por ejemplo un proveedor frente a los datos maestros o los totales de línea frente al importe neto (consulte [Validación de Proveedor por Lookup](scripting-in-docbits/sample-scripts/lookup-supplier-validation.md) y [Validación de Suma de Tabla](scripting-in-docbits/sample-scripts/table-sum-validation.md)).
* **Automatizar pasos repetidos**, por ejemplo iniciar la conciliación de pedidos o calcular una fecha de vencimiento (consulte [Coincidencia Automática de OC](scripting-in-docbits/sample-scripts/auto-po-matching.md) y [Cálculo de Fecha de Vencimiento](scripting-in-docbits/sample-scripts/due-date-calculation.md)).

Los scripts se gestionan en **Ajustes → Tipos de documentos** (grupo **Procesamiento de documentos**): seleccione **Scripts** en un tipo de documento. Empiece con [Activación y administración de scripts](script-activation-and-management.md).

## Visión general

Los scripts añaden su propia lógica de negocio al procesamiento de documentos: rellenar o corregir campos, calcular fechas y totales, hacer campos obligatorios u ocultos, marcar valores como no válidos o crear tareas. Los scripts se escriben en Python y se ejecutan automáticamente en el punto de procesamiento que usted elija, para cada documento del tipo de documento seleccionado.

Use un script cuando una regla no pueda expresarse con los ajustes de campo estándar o las reglas de validación, por ejemplo «convertir el símbolo de moneda a un código ISO» o «fijar la fecha de vencimiento 30 días después de la fecha de la factura».

Abra los scripts en **Ajustes → Procesamiento de documentos → Tipos de documentos** y seleccione **Scripts** en la tarjeta del tipo de documento.

## Requisitos previos

* El módulo **Document Script** debe estar habilitado para su organización. Sin él, el enlace **Scripts** no aparece en la tarjeta del tipo de documento.
* Abrir el editor requiere ser administrador. Si no tiene acceso, el editor muestra una tarjeta **No access** en lugar del script.
* El editor acepta solo **Python**; no hay selección de lenguaje.

## Funciones clave y opciones

1. **Gestión de scripts**:
   * **Nombre**: nombre único del script.
   * **Tipo de documento** y **Subtipo de documento**: los documentos a los que se aplica el script.
   * **Trigger On** (disparador): cuándo se ejecuta el script. Opciones disponibles: **After Extraction**, **Before Transformation**, **After Transformation**, **Before Validation**, **After Validation**, **Before Formatting**, **After Formatting**, **On Field Change**, **On Table Change**, **Before PO Matching**, **On Save**, **Approval** y **All**.
   * **Orden de ejecución**: decide el orden de los scripts que se ejecutan con el **mismo disparador** (primero los números más bajos). Los scripts con disparadores distintos se ejecutan en el orden de los pasos de procesamiento (por ejemplo, **After Extraction** antes de **Before Validation**), con independencia de sus números; los scripts con el disparador **All** se ejecutan al final.
   * **Activo/Inactivo**: active o desactive un script sin eliminarlo. Un script inactivo no se ejecuta.
2. **Editor de scripts**: escriba y edite el código Python, con un asistente de IA y un historial de versiones. Consulte [Creación y edición de scripts](creating-and-editing-scripts.md) y [Asistente de IA en el editor de scripts](script-ai-assistant.md).
3. **Funciones y ejemplos**: [Programación en DocBits](scripting-in-docbits/README.md) enumera las funciones, las [variables de contexto](scripting-in-docbits/context-variables.md) y los [scripts de ejemplo](scripting-in-docbits/sample-scripts/README.md) ya preparados.

## Cómo se ejecutan los scripts

* Los scripts se ejecutan en un entorno Python restringido. Puede usar las funciones de DocBits y las operaciones estándar de Python, pero no `import`, `open`, `eval` ni funciones similares; el script se comprueba al guardarlo y de nuevo al ejecutarlo.
* Si un script falla, el documento **no** se detiene: DocBits registra el fallo de ese script (éxito o fallo, tiempo de ejecución y mensaje de error) y continúa el procesamiento con el siguiente script. El registro de scripts de la pantalla de validación del documento lo muestra.
* Solo se ejecutan los scripts **activos**. El orden de ejecución solo ordena los scripts que comparten un disparador (véase arriba).

## Antes de usar scripts

Un script que se ejecuta automáticamente puede cambiar valores en cada documento. El editor no tiene un botón **Test**. Pruébelo primero procesando documentos representativos, preferiblemente en una organización de prueba, y actívelo solo cuando el resultado sea correcto. Consulte [Prueba de scripts](testing-scripts.md) y [Activación y administración de scripts](script-activation-and-management.md).
