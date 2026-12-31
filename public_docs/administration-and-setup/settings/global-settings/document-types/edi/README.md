# Documentos electrónicos y configuración EDI

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
Tutorial de DocBits sobre facturas electrónicas: procesar XRechnung / ZUGFeRD (Factur-X), validar datos y automatizar flujos de trabajo
{% endembed %}

Los documentos electrónicos como XRechnung, ZUGFeRD/Factur-X, CFDI o FatturaPA llegan como XML o como PDF híbrido. DocBits lee el archivo, extrae los datos de la factura y genera un PDF legible. La configuración de **E-Doc** contiene las reglas de cada formato que usa su organización.

**¿Cuándo necesita esta página?** En la mayoría de los casos las reglas predeterminadas son suficientes y no tiene que cambiar nada. Abra la administración de E-Doc cuando un campo se lea del lugar equivocado, no se reconozca un tipo de documento como la nota de crédito, o su cliente necesite un cambio de diseño en el PDF legible. Cambiar reglas es una tarea para administradores que conocen el formato XML correspondiente. Las páginas de E-Doc muestran Nuevo, Restablecer todo a los valores predeterminados y Eliminar solo a los administradores; las demás acciones son visibles para todas las personas que pueden abrir la página, por lo que debe restringir el acceso a la página a quienes deban cambiar reglas.

{% hint style="warning" %}
**Efecto en los documentos en producción:** la versión activa de una regla se aplica a todos los documentos electrónicos nuevos de ese formato en su organización. Pruebe primero los cambios en un borrador con un documento de ejemplo y active el borrador solo cuando el resultado sea correcto. Los documentos ya procesados no se modifican al activar una versión nueva.
{% endhint %}

## Abrir la administración de E-Doc

1. Abra **Ajustes → Procesamiento de documentos → Tipos de documentos**.
2. Seleccione el tipo de documento, por ejemplo **Factura**, y abra **E-Doc** en el pie de su tarjeta. El enlace solo aparece para los tipos de documento que admiten documentos electrónicos.

Los formatos están agrupados por país. Cada país muestra su bandera, su nombre y cuántos formatos contiene.

<figure><img src="../../../../../.gitbook/assets/edoc-format-list-es.png" alt="La administración de E-Doc con los formatos agrupados por país, cada país con su bandera, nombre y número de formatos"><figcaption><p>Los formatos están agrupados por país y contraídos al inicio.</p></figcaption></figure>

Seleccione un país para abrir sus formatos. Dentro de un país, la versión más reciente aparece primero. Los formatos combinados como Factur-X / ZUGFeRD se encuentran bajo Alemania. El campo de búsqueda busca a la vez en nombres de formato y de país; DocBits recuerda su búsqueda por usuario y tipo de documento.

<figure><img src="../../../../../.gitbook/assets/edoc-country-germany-es.png" alt="Alemania abierta en la administración de E-Doc, con los formatos alemanes y su número de pasos"><figcaption><p>Abra un país para ver sus formatos.</p></figcaption></figure>

## Los formatos y sus pasos

Cada formato muestra sus pasos como tres tarjetas unidas por flechas, en el orden en que DocBits los ejecuta:

| Paso | Qué hace |
| --- | --- |
| **Transformación** | Mapea el XML entrante al XML de DocBits. |
| **Rutas de extracción** | Define qué valores toma DocBits del XML transformado. |
| **Vista previa** | Define el diseño del PDF legible que genera DocBits. |

Los demás atributos del formato, por ejemplo el Structure Descriptor de los formatos EDI, se enumeran bajo las tarjetas. Cada tarjeta indica si el paso es **Default** o **Custom**, su tipo (XSLT o JSON), su número de versión y su fecha. Un país y un formato muestran una insignia **custom** con el número de pasos personalizados que contienen.

<figure><img src="../../../../../.gitbook/assets/edoc-format-pipeline-es.png" alt="Un formato expandido en la administración de E-Doc con las tarjetas Transformación, Rutas de extracción y Vista previa unidas por flechas"><figcaption><p>Los tres pasos de un formato: Transformación, Rutas de extracción y Vista previa.</p></figcaption></figure>

Seleccione una tarjeta para abrir ese paso. El menú de tres puntos de una tarjeta ofrece estas acciones:

<figure><img src="../../../../../.gitbook/assets/edoc-card-menu-20261207-es.png" alt="El menú de tres puntos de la tarjeta Transformación del formato EDI con la acción Personalizar"><figcaption><p>El menú de tres puntos de un paso predeterminado ofrece <strong>Personalizar</strong> (la acción <strong>Customize</strong> de la tabla).</p></figcaption></figure>

| Acción | Cuándo | Qué hace |
| --- | --- | --- |
| **Customize** | Paso predeterminado | Crea la copia propia de su organización (versión 1 de su paso personalizado) y la abre. El valor predeterminado no cambia. |
| **Edit** | Paso personalizado | Abre el paso. |
| **Reset to default** | Paso personalizado | Elimina su paso personalizado con **todas sus versiones**, de modo que vuelve a aplicarse el predeterminado. No se puede deshacer. |
| **Delete** | Vista de administrador | Elimina el paso personalizado con todas sus versiones. Un paso predeterminado no se puede eliminar. No se puede deshacer. |

Encima de las tarjetas, **New** añade un atributo adicional para el formato, y **Reset all to default** (solo se muestra cuando existen pasos personalizados) elimina todos los pasos personalizados del formato con todas sus versiones. La interfaz muestra **New**, **Reset all to default** y **Delete** solo a los administradores.

## Editar un paso

La página de detalle tiene la misma estructura para los tres pasos:

* La cabecera muestra el formato y un desplegable con sus versiones, incluido el estado de cada una. Desde el desplegable puede activar, editar o eliminar una versión.
* **Editor**, **Código** y **Flujo** alternan entre el editor visual, la hoja de estilos o el JSON subyacente, y el resultado del pipeline.
* **Documento de ejemplo** ofrece los documentos más recientes de este formato; también puede pegar un ID o una URL de documento.
* **Ejecutar todos los pasos** ejecuta transformación, extracción y vista previa para el documento de ejemplo de una sola vez. Una ejecución está limitada a 5 MB por valor y 20 ejecuciones por minuto para su organización; espere un momento si DocBits informa de demasiadas solicitudes.
* **Guardar** (o **Ctrl + S**) guarda un borrador. Guardar está desactivado mientras el XML (XSLT) o el JSON no sean válidos, de modo que los errores se detectan antes de almacenarse.
* Si abandona un paso con cambios sin guardar, DocBits le pregunta si desea cancelar, descartarlos o guardarlos.

<figure><img src="../../../../../.gitbook/assets/edoc-version-dropdown-20261207-es.png" alt="El desplegable de versiones de la transformación EDI abierto en la cabecera, con v4 Activo, v3 Aprobado y v2 Aprobado con sus fechas, marcas de verificación para activar y lápices para editar"><figcaption><p>El desplegable de versiones muestra cada versión con su estado y ofrece las acciones activar y editar.</p></figcaption></figure>

Editar una versión activa o ya usada no la cambia: DocBits crea una copia borrador y abre esa. Un paso predeterminado nunca se modifica: la primera edición crea la copia propia de su organización. Un borrador sin usar se edita directamente. Un paso escrito a mano todavía no es una plantilla del editor: la pestaña **Editor** lo indica y ofrece **Crear nueva versión y convertir**, y la pestaña **Código** muestra la misma oferta como un aviso (**Convertir en plantilla del editor**). La conversión crea una versión nueva y el original sigue disponible.

<figure><img src="../../../../../.gitbook/assets/edoc-convert-to-builder-20261207-es.png" alt="La pestaña Editor del paso Vista previa del formato EDI con el mensaje Este paso aún no es una plantilla del editor y los botones Mostrar código y Crear nueva versión y convertir"><figcaption><p>Un paso escrito a mano ofrece convertirse en plantilla del editor.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-detail-es.png" alt="La página de detalle de una transformación con el desplegable de versiones, las pestañas Editor, Código y Flujo, el selector de documento de ejemplo y la hoja de estilos en el editor de código"><figcaption><p>La página de detalle: desplegable de versiones en la cabecera, pestañas Editor, Código y Flujo, documento de ejemplo y el paso en sí.</p></figcaption></figure>

### Transformación

El **Editor** muestra el XML de origen a la izquierda, el mapeo en el centro y el XML resultante a la derecha. Seleccione un elemento del árbol de origen y arrástrelo a un campo, o añada un valor de texto fijo.

Un campo puede construirse a partir de varias partes, y cada parte puede tener una condición: **existe**, **falta**, **es igual a**, **no es igual a** o una expresión XPath libre, unidas con **todos** o **cualquiera**. Los tres paneles pueden redimensionarse, y el área de resultado tiene una lista **Campos** y la vista **XML**.

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-builder-20261207-es.png" alt="La pestaña Editor de la transformación EDI con el XML de origen a la izquierda, el mapeo con condiciones en el centro y el resultado con las vistas Campos y XML a la derecha; todavía no hay documento de ejemplo seleccionado"><figcaption><p>El editor de transformación: XML de origen, mapeo con condiciones y resultado.</p></figcaption></figure>

### Rutas de extracción

El editor de rutas de extracción muestra el XML de DocBits a la izquierda, los campos en el centro y la ruta que usa cada campo a la derecha. Seleccione un campo y establezca su ruta; las entradas existentes, incluidas las antiguas entradas planas, siguen funcionando.

<figure><img src="../../../../../.gitbook/assets/edoc-extraction-paths-builder-es.png" alt="El editor de rutas de extracción con el árbol XML de DocBits a la izquierda, la lista de campos en el centro y el XPath de cada campo a la derecha"><figcaption><p>El editor de rutas de extracción: XML de DocBits, campos y sus rutas.</p></figcaption></figure>

### Vista previa

El editor de vista previa organiza el PDF con bloques de arrastrar y soltar y muestra el resultado junto a ellos. Tamaño de página, márgenes, tamaño de letra, colores y espaciado de bloques se configuran para todo el documento y se aplican a cada bloque.

### Flujo

**Flujo** muestra todo el pipeline para el documento de ejemplo elegido: lo que produjo la transformación, los valores que encontraron las rutas de extracción y cómo los presenta la vista previa. Úselo para comprobar un cambio de principio a fin sin salir de la página.

<figure><img src="../../../../../.gitbook/assets/edoc-flow-tab-20261207-es.png" alt="La pestaña Flujo de la transformación EDI con el pipeline XML de origen, Transformación, XML de DocBits, Rutas de extracción con Campos y tablas, y Vista previa con Documento de vista previa; el área de detalle pide elegir primero un documento de ejemplo"><figcaption><p>La pestaña Flujo muestra todo el pipeline. Elija un documento de ejemplo para ver los datos de cada etapa.</p></figcaption></figure>

Su organización puede tener su propia versión de una regla, que tiene prioridad sobre la predeterminada para ese formato. Una versión nueva o modificada es un **borrador** hasta que la active desde el desplegable de versiones de la cabecera; solo se ejecuta la versión activa. Para volver a una versión personalizada anterior, actívela de nuevo. Para volver a la regla estándar, utilice **Reset to default**, que también elimina sus versiones personalizadas.

Si una nota de crédito electrónica aparece como Invoice, siga la [guía de resolución de problemas de clasificación](credit-note-recognized-as-invoice.md). Cubre el origen predeterminado o específico de la organización, los códigos de tipo, las Extraction Paths y la activación segura.

## Páginas relacionadas

Para cada país, las guías por país enumeran las etiquetas exactas de los formatos, la sintaxis XML, las versiones y los componentes de regla disponibles: [Formatos, versiones y guías por país de eDocs](supported-electronic-documents/README.md). Los archivos de ejemplo y las capturas de pantalla de exportación están en [Ejemplos de facturas electrónicas](e-invoice-examples/README.md).

* [Ajustes de EDI](edi/README.md)

Las capturas de pantalla de esta página muestran la interfaz en español.
