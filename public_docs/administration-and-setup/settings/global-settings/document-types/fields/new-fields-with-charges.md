# Crear campos con gastos adicionales

Algunos importes de un documento no son líneas ordinarias: transporte, un recargo por combustible, una tasa adicional. DocBits puede capturarlos en un **campo propio** y asignar ese campo a un **elemento de costes**, de modo que el importe llegue a su ERP como el cargo correcto en lugar de como una línea genérica.

Esta página muestra cómo añadir un campo de este tipo a un tipo de documento. Los campos en general se describen en [Campos](README.md) y [Agregando y Editando Campos](adding-and-editing-fields.md).

## Paso 1: abrir la configuración de campo del tipo de documento

1. Vaya a **Configuración → Procesamiento de Documentos → Tipos de Documento**.
2. En la tarjeta del tipo de documento, haga clic en **Campos**.

Se abre la página **Configuración de campo** de ese tipo de documento. En la parte superior están los controles deslizantes **OCR** y **Puntuación de coincidencia** y **Restaurar los valores predeterminados**, y debajo los campos, agrupados por área del documento: *Detalles de la factura*, *Detalles del pago*, *Orden de compra*, etc. Cada grupo tiene su propio botón **Crear campo**.

<figure><img src="../../../../../.gitbook/assets/field-settings-overview.png" alt="La página Configuración de campo de un tipo de documento"><figcaption><p>Los grupos de campos de un tipo de documento, cada uno con su propio botón Crear campo</p></figcaption></figure>

Cada fila es un campo. Junto al nombre del campo encontrará los interruptores **REQUERIDO**, **SOLO LECTURA**, **OCULTO** y **FORZAR LA VALIDACIÓN**, la opción **Utilizar IA** y los umbrales de **OCR** y **Puntuación de coincidencia**.

## Paso 2: crear el campo y activar el cargo

1. Haga clic en **Crear campo** en el grupo al que pertenece el campo nuevo, por ejemplo *Detalles de la factura*.
2. En el cuadro de diálogo **Detalles del campo de documentos**, introduzca el **Nombre**, es decir, el nombre técnico del campo. Debe empezar por una letra, solo puede contener letras, dígitos y guiones bajos (máximo 64 caracteres), debe ser único y no se puede cambiar después.
3. Introduzca el **Título**, es decir, el nombre que ven los usuarios en la interfaz.
4. Elija el tipo de datos en **Seleccionar tipo de campo**. Tampoco se puede cambiar una vez creado el campo.
5. Marque **Habilitar elemento de cargas**. Aparece el desplegable **Seleccione el mapa de costes**.
6. Elija el tipo de cargo al que pertenece el importe. La asignación de costes es obligatoria cuando está marcado el elemento de cargas.

<figure><img src="../../../../../.gitbook/assets/field-charges-dialog.png" alt="El cuadro de diálogo Detalles del campo de documentos con Habilitar elemento de cargas marcado"><figcaption><p>Al marcar Habilitar elemento de cargas se abre el desplegable de asignación de costes</p></figcaption></figure>

{% hint style="info" %}
La lista de elementos de costes no forma parte de la configuración de campo: procede de sus datos maestros y solo se rellena cuando la extracción de tablas para elementos de costes está activada en su organización. Los cargos que quiera asignar deben estar configurados antes de crear el campo: consulte [Extracción de tablas para elementos de costes](../../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md).
{% endhint %}

## Paso 3: guardar

1. Haga clic en **Guardar** en el cuadro de diálogo. El campo se crea de inmediato y aparece en su grupo; **Atrás** cierra el cuadro de diálogo sin crearlo.
2. **Guardar ajustes** solo es necesario para cambios posteriores en las filas de campos.

A partir de ese momento, el campo se extrae junto con el documento y lleva su tipo de cargo.

## Efecto y límites

* El importe del campo se transmite con el tipo de cargo seleccionado en lugar de como una línea genérica. Los elementos de costes proceden de sus datos maestros; si el desplegable está vacío, configúrelos primero (véase la nota anterior).
* El nombre y el tipo de datos no se pueden cambiar después. Elija con cuidado la asignación de costes al crear el campo.

La edición de campos, grupos, la búsqueda, **OCR** y **Puntuación de coincidencia** por campo y **Ajustes de datos maestros** se describen en [Campos](README.md) y [Agregando y Editando Campos](adding-and-editing-fields.md).
