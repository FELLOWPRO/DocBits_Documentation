# Configurar las propiedades de un campo

El **Creador de diseño** controla cómo aparece un campo en el diseño de un documento: su etiqueta, su ancho y cómo se comporta mientras alguien edita un documento. Es independiente de la [configuración de Campos](../fields/configuring-field-properties-1.md) del tipo de documento, donde se configuran los valores obligatorios, la validación, el OCR y la coincidencia.

El panel **Propiedades** situado a la derecha del creador está siempre abierto y sigue lo que usted seleccione, de modo que puede recorrer el diseño y ajustar un campo tras otro sin salir de la pantalla.

## Seleccionar el campo que quiere cambiar

1. Vaya a **Configuración → Procesamiento de Documentos → Tipos de Documento** y seleccione **Diseños** en la tarjeta de un tipo de documento.
2. Seleccione **Editar** en el diseño que quiere cambiar. El Creador de diseño se abre en la pestaña **Campos**.
3. Seleccione el campo en el lienzo o una fila de la pestaña **Estructura** o **Campos**. El campo se resalta en el lienzo y el panel **Propiedades** lo muestra: la etiqueta y, justo debajo del encabezado, el nombre técnico del campo con un icono de copiar.

<figure><img src="../../../../../.gitbook/assets/layout-builder-field-properties-en-20261102.png" alt="Creador de diseño con el campo Número de factura seleccionado en el lienzo de Factura; el panel Propiedades de la derecha muestra la etiqueta Número de factura, el nombre técnico invoice_id con un icono de copiar y la sección Visualización con Ancho de elementos en porcentaje 50 y los valores predefinidos 25, 33, 50, 66, 75 y 100"><figcaption><p><em>Imagen · inglés</em> — El panel Propiedades muestra el campo seleccionado, aquí <strong>Número de factura</strong> con el nombre técnico <code>invoice_id</code>.</p></figcaption></figure>

Lea el nombre técnico del campo antes de cambiar una opción. Dos campos pueden llevar la misma etiqueta, por ejemplo dos campos llamados **Fecha de entrega**, y solo el nombre técnico los distingue.

## Las secciones del panel Propiedades

El panel agrupa sus opciones en secciones plegables. Solo se muestran las secciones que se aplican al elemento seleccionado; un elemento de texto, por ejemplo, no tiene sección **Comportamiento**. Seleccione el encabezado de una sección para abrirla o cerrarla.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-display-en-20261102.png" alt="Panel Propiedades del campo Número de factura con la sección Visualización abierta, que muestra Etiqueta, Nombre del campo, Mostrar la etiqueta a la izquierda, Ancho de elementos en porcentaje con los valores predefinidos de 25 a 100 y Es textarea, y la sección Comportamiento abierta, que muestra Solo lectura, Oculto e Índice de pestañas"><figcaption><p><em>Imagen · inglés</em> — <strong>Visualización</strong> y <strong>Comportamiento</strong> del campo seleccionado.</p></figcaption></figure>

| Sección | Opciones | Qué cambia |
| --- | --- | --- |
| **Visualización** | **Etiqueta**, **Nombre del campo**, **Display Label On Left**, **Ancho de elementos en porcentaje**, **Es textarea** | El texto que se muestra para el campo, el nombre con el que la aplicación lo almacena, la posición de la etiqueta, el ancho dentro de su fila y si la entrada ocupa varias líneas. |
| **Comportamiento** | **Solo lectura**, **Oculto**, **Índice de pestañas** | Si el campo se puede editar, si está oculto en este diseño y su posición cuando alguien se mueve por el formulario con la tecla Tab. |
| **Valores y listas** | **Select AI modeltype**, **Seleccione la lista de valores**, **Longitud del campo**, **Palabras clave prohibidas** | Qué modelo de IA y qué lista de valores puede utilizar el campo, el número máximo de caracteres y las palabras que el campo no debe aceptar. |
| **Automatización** | **Run workflow on change**, **Run script on Change** | Inicia un flujo de trabajo o un script en cuanto cambia el valor del campo. Configure antes el flujo de trabajo o el script. |

**Ancho de elementos en porcentaje** admite un número; los valores predefinidos **25**, **33**, **50**, **66**, **75** y **100** situados junto a él lo establecen con un clic. Un campo con **50** ocupa la mitad de su fila; dos campos con **50** caben uno junto a otro.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-values-automation-en-20261102.png" alt="Panel Propiedades desplazado a las secciones Comportamiento, Valores y listas y Automatización: Solo lectura, Oculto e Índice de pestañas, después Select AI modeltype, Seleccione la lista de valores, Longitud del campo y Palabras clave prohibidas, y después Run workflow on change y Run script on Change"><figcaption><p><em>Imagen · inglés</em> — <strong>Valores y listas</strong> y <strong>Automatización</strong> del mismo campo.</p></figcaption></figure>

**Palabras clave prohibidas** admite una lista separada por comas, por ejemplo `_, *`. **Longitud del campo** limita cuántos caracteres acepta el campo.

### Opciones que dependen del elemento

Algunas opciones solo aparecen para determinados elementos:

| Elemento | Opción | Qué hace |
| --- | --- | --- |
| Campo con **Display Label On Left** activado | **Label Width in Percentage** | Parte de la fila que ocupa la etiqueta, de 3 a 100. |
| Campo de texto | **Aplicar lista de valores** (tras seleccionar una lista de valores) | Solo se aceptan valores de la lista seleccionada. |
| Check Box | **Grupo de campo**, **Umbral de campo** | Grupo y umbral al que pertenece la casilla. |
| Button | **Select Button Type** | Qué hace el botón. Los botones de los diseños de aprobación también tienen **Select Button Appearance**. |
| Botón Save and go back to Dashboard | **Enforce validation** | Valida el documento antes de que el botón lo guarde. |
| Horizontal Separator | **Color**, **Size** | Color y grosor (de 1 a 10) de la línea. |
| Extracted Tables | **Column Header Prefix** | Texto que se antepone a las cabeceras de las columnas. |
| Grupo | **¿Es Sticky Group?**, **Is Hidden Group**, acceso directo del grupo | Un grupo fijo se marca como zona fija de la pantalla de validación. Un grupo oculto se deja fuera, véase más abajo. Con el acceso directo define una combinación de teclas para el grupo; si ya está en uso, el creador lo indica y **Mayús+K** muestra los accesos directos existentes. |
| Grupo | **Bordes y espaciado**: **Active Right Border**, **Active Bottom Border** | Qué bordes del grupo se dibujan. |
| Horizontal Separator | **Bordes y espaciado**: **Space From Top**, **Space From Bottom** | El espacio por encima y por debajo de la línea. |
| Table Of Checkboxes, Extracted Table | Sección **Tabla** | Ajustes de la tabla, fila o columna seleccionada. |
| Button | **Translation Key** | Traducción de la etiqueta, véase [Layout Builder](../../../../setup/document-types/layout-builder.md). |

Si un campo está marcado como oculto en la [configuración de Campos](../fields/configuring-field-properties-1.md), los usuarios no lo ven aunque forme parte del diseño; el panel **Propiedades** se lo indica y ofrece un botón **Hacer visible**.

## Ocultar un grupo

Un grupo completo, por ejemplo **Invoice Details**, se puede ocultar en la pantalla de validación. Seleccione el grupo en el lienzo o en la pestaña **Estructura** y active **Is Hidden Group** en el panel **Propiedades**. Los grupos nuevos empiezan visibles.

Un grupo oculto solo se deja fuera de la pantalla de validación. Sus campos conservan sus valores y se siguen validando y exportando.

Para ocultar o mostrar un grupo por documento, utilice en cambio la función de script [`set_group_is_hidden()`](../script/scripting-in-docbits/field-functions.md#set_group_is_hidden). Un ajuste de script prevalece sobre el interruptor para ese documento: un script puede mostrar un grupo que el diseño oculta u ocultar un grupo que el diseño muestra.

## Guardar el cambio

Cada cambio se muestra de inmediato en el lienzo y permanece sin guardar hasta que seleccione **Guardar** en la cabecera del creador. Consulte [Guardar y aplicar cambios](save-and-apply-changes.md) para las demás acciones de la cabecera, incluidas la generación de plantillas y las plantillas predeterminadas.

La validación, el OCR, la coincidencia y los valores obligatorios no forman parte de este panel. Configúrelos en la configuración de Campos del tipo de documento, descrita en [Configuración de Propiedades de Campo](../fields/configuring-field-properties-1.md). Para un recorrido por toda la pantalla, consulte [Navegando el Administrador de Diseño](navigating-the-layout-manager.md).

Los nombres técnicos de los campos y los nombres de origen configurados no se traducen automáticamente. Guarde únicamente los cambios previstos y pruebe la pantalla de validación resultante con documentos representativos. Para los umbrales de validación y reconocimiento del tipo de documento, consulte [Validación y puntuación de coincidencia](../fields/setting-validation-and-match-score.md).
