# Tipos de documentos

Un tipo de documento indica a DocBits qué clase de documento está procesando (por ejemplo una factura o una confirmación de pedido) y cómo: qué campos y columnas de tabla se extraen, cómo se corrigen y comprueban los valores, qué diseño ve la persona que revisa y qué scripts se ejecutan. Cada tipo de documento se configura por separado.

**Dónde:** Ajustes → Procesamiento de documentos → Tipos de documentos (grupo de la barra lateral **Procesamiento de documentos**). Necesita acceso de administrador.

{% embed url="https://youtu.be/pFz_6tvNlU4" %}
Tipos de documentos de DocBits explicados: crear, configurar y asignar ajustes de procesamiento
{% endembed %}

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207-es.png" alt="La página Tipos de documentos con la sección Tipos de documentos predeterminados: las tarjetas Factura, Nota de crédito, Nota de Entrega, Confirmación del pedido, Contrato e Impuesto total retenido, cada una con la insignia Estándar, los interruptores Activar y Extracción, un engranaje de configuración y los enlaces de configuración como Diseños, Campos, Tablas y Subtubos de documentos"><figcaption><p>La página Tipos de documentos. Cada tarjeta incluye los interruptores Activar y Extracción, el engranaje de configuración y los enlaces de configuración que se describen a continuación.</p></figcaption></figure>

## Descripción general

La página Tipos de documentos enumera todos los tipos de documentos que DocBits reconoce y procesa. Se divide en dos secciones:

* **Tipos de documentos predeterminados**: tipos preconfigurados que proporciona DocBits (por ejemplo Factura, Nota de crédito, Albarán, Confirmación de pedido, Orden de compra y Contrato; la lista exacta depende de su organización). Cada tarjeta lleva una insignia **Estándar**. Estos tipos no se pueden eliminar. Los tipos que no están disponibles para su grupo de usuarios no se muestran.
* **Tipos de documentos personalizados**: tipos que usted crea para sus necesidades empresariales específicas. Una tarjeta personalizada muestra además un icono de papelera para eliminar el tipo. Un tipo personalizado no se puede renombrar una vez creado.

<figure><img src="../../../../.gitbook/assets/doctypes-custom-overview-20261207-es.png" alt="La sección Tipos de documentos personalizados de la página Tipos de documentos con el botón Nuevo; cada tarjeta personalizada muestra los interruptores Activar y Extracción, el engranaje de configuración y un icono de papelera"><figcaption><p>La sección Tipos de documentos personalizados. A diferencia de los tipos predeterminados, cada tarjeta personalizada tiene un icono de papelera.</p></figcaption></figure>

## Controles por tipo de documento

Cada tarjeta de tipo de documento muestra:

| Control | Descripción |
|---------|-------------|
| **Activar** | Interruptor que activa o desactiva este tipo de documento para el procesamiento. Consulte [Activar o desactivar un tipo de documento](activation.md). |
| **Extracción** | Interruptor que selecciona el modo de extracción, **Flex** o **Fix**. No activa ni desactiva la extracción. El modo solo se puede cambiar para los tipos de documentos personalizados; para los tipos predeterminados el cambio se rechaza con un mensaje de error. |
| **Configuración** (icono de engranaje) | Abre [Más configuraciones](more-settings/README.md) para este tipo de documento, por ejemplo Reglas de validación personalizadas, Reglas de transformación y Detección de duplicados. |
| **Eliminar** (icono de papelera, solo tipos personalizados) | Elimina el tipo de documento personalizado tras una confirmación. Consulte [Eliminar un tipo de documento personalizado](#eliminar-un-tipo-de-documento-personalizado). |

## Enlaces de configuración

Debajo de los interruptores Activar y Extracción, cada tarjeta incluye enlaces a las áreas de configuración de ese tipo de documento. **Diseños**, **Campos**, **Tablas**, **Entrenamiento del modelo** y **Subtipos de documentos** se muestran siempre. **Reglas de validación**, **Reglas de transformación**, **Scripts**, **E-Doc** y **Registros** solo aparecen cuando la función correspondiente está activada para el tipo o la organización, por lo que una tarjeta puede mostrar menos enlaces que la lista siguiente.

| Enlace | Qué configura | Guía |
|------|--------------------|-------|
| **Diseños** | Dónde se sitúan los campos sobre la imagen del documento en la vista de validación. | [Gestor de diseños](layout-manager/README.md) |
| **Campos** | Los campos de datos que DocBits extrae de este tipo de documento. | [Campos](fields/README.md) |
| **Tablas** | Las columnas de la tabla de posiciones. | [Columnas de tabla](table-columns/README.md) |
| **Reglas de validación** | Sus propias reglas para valores que deben ser correctos antes de poder exportar un documento. | [Reglas de validación personalizadas](custom-validation-rules.md) |
| **Reglas de transformación** | Pasos que corrigen los valores tras la extracción y antes de la validación. | [Reglas de transformación](transformation-rules/README.md) |
| **Scripts** | Scripts que se ejecutan mientras se procesa un documento. | [Scripts](script/README.md) |
| **Entrenamiento del modelo** | Los datos de entrenamiento y el modelo de este tipo de documento. | [Entrenamiento del modelo](model-training/README.md) |
| **E-Doc** | Estándares de documentos electrónicos como XRechnung, ZUGFeRD, EDI y FatturaPA. | [E-Docs](edi/README.md) |
| **Subtipos de documentos** | Subcategorías de este tipo de documento, por ejemplo una por cada plantilla de proveedor. | [Subtipos de documentos](document-sub-types.md) |
| **Registros** | Una entrada por cada evaluación de una regla de validación, de transformación o de selección de diseño, incluido el rastro de la condición. | [Registros](custom-validation-rules.md#logs) |

## Reglas de validación personalizadas

Las reglas de validación personalizadas son reglas que **usted** escribe para un único tipo de documento. Comprueban valores que las comprobaciones estándar de campos no pueden cubrir, por ejemplo un identificador fiscal del proveedor que solo es obligatorio en facturas alemanas superiores a 250 EUR, o una fecha de vencimiento que no debe ser anterior a la fecha de la factura. Cada regla tiene una condición que decide si se aplica, una comprobación que debe cumplirse y una gravedad que decide si una infracción bloquea el documento (Error) o solo muestra un mensaje (Advertencia).

Dos cosas que debe saber antes de utilizarlas:

* Las reglas se activan **por tipo de documento**, no para toda la organización. Abra el engranaje de configuración de la tarjeta, abra el panel **Reglas de validación personalizadas** y active el interruptor. La tarjeta mostrará entonces el enlace **Reglas de validación**.
* Mientras el interruptor está activado, las comprobaciones de importes integradas (importe total = neto + impuesto, y las comprobaciones de importes de línea) se sustituyen por sus reglas. Vuelva a crear como reglas las comprobaciones en las que confía antes de activarlo.

El enlace de la tarjeta abre la lista de reglas del tipo de documento, donde se crean, activan, editan, prueban y eliminan reglas.

{% hint style="info" %}
Para copiar una regla en lugar de volver a crearla, siga [Duplicar una regla de validación personalizada](duplicate-a-custom-validation-rule.md).
{% endhint %}

[Reglas de validación personalizadas](custom-validation-rules.md) explica todo el flujo de trabajo: la activación, la lista de reglas, los tres niveles (campo de cabecera, línea de tabla, tabla completa), las comprobaciones (Obligatorio, Fórmula, Patrón, Rango, Comparar campos, Valores permitidos, Lista de valores), el paso de condición [Condiciones de la regla (Se aplica cuando)](rule-conditions-applies-when.md), la prueba de una regla con un documento, los [registros](custom-validation-rules.md#logs) de ejecución, recetas listas para usar y la resolución de problemas.

## Campos e información obligatoria

El enlace **Campos** de una tarjeta abre la configuración de campos del tipo de documento: grupo, nombre técnico del campo, etiqueta visible, obligatorio, solo lectura, oculto y los umbrales de OCR y de Match Score. Una etiqueta visible legible es un ajuste independiente del nombre técnico del campo; cambiarla no crea un campo nuevo. Marcar un campo como obligatorio significa que se debe proporcionar un valor. No inventa un valor que falta ni garantiza una extracción correcta. Consulte [Campos](fields/README.md) y [Agregar y editar campos](fields/adding-and-editing-fields.md).

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/es.mp4" %}
Configuración de los campos de un tipo de documento
{% endembed %}

[Ver con subtítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/es.html)

Antes de utilizar una configuración modificada en producción, pruébela con documentos representativos.

## Crear un tipo de documento personalizado

1. Desplácese hasta la sección **Tipos de documentos personalizados**.
2. Haga clic en **+ Nuevo**.
3. Introduzca un nombre claro para el nuevo tipo de documento. El nombre puede contener letras, dígitos, espacios, guiones y guiones bajos. DocBits convierte los espacios en guiones bajos y el nombre en mayúsculas, y no debe coincidir con un tipo predeterminado o personalizado existente. El nombre no se puede cambiar después.
4. Complete los pasos de configuración ofrecidos para el modo de extracción previsto, los campos, los grupos y las tablas que correspondan.
5. Cuando termine, active **Activar** en la nueva tarjeta. **Un tipo de documento nuevo está inactivo de forma predeterminada** y no procesa documentos hasta que lo active.

El entrenamiento del modelo y la configuración de la extracción son independientes de simplemente guardar un indicador de campo obligatorio.

## Eliminar un tipo de documento personalizado

Solo se pueden eliminar los tipos de documentos personalizados. Los tipos predeterminados no tienen icono de papelera.

1. En la tarjeta del tipo personalizado, haga clic en el icono de papelera.
2. Confirme el cuadro de diálogo **¿Está seguro?** con **Borrar**. La interfaz no ofrece deshacer.

<figure><img src="../../../../.gitbook/assets/doctypes-delete-dialog-20261207-es.png" alt="El cuadro de diálogo de confirmación ¿Está seguro? ¡Confirma tu selección! con los botones Cancelar y Borrar sobre la página Tipos de documentos"><figcaption><p>Eliminar un tipo personalizado pide una confirmación. Cancelar deja el tipo sin cambios.</p></figcaption></figure>

La eliminación borra el tipo junto con sus grupos de campos, campos, reglas de validación de campos, tablas y columnas de tabla. No comprueba si existen documentos de este tipo, y los documentos existentes no se modifican ni se eliminan. Si solo desea dejar de procesar, desactive el tipo en lugar de eliminarlo, porque al desactivar se conserva toda la configuración (consulte [Activar o desactivar un tipo de documento](activation.md)).

{% hint style="info" %}
Consulte [Configurar un tipo de documento](../../../setup/document-types/) para conocer el procedimiento de configuración detallado.
{% endhint %}
