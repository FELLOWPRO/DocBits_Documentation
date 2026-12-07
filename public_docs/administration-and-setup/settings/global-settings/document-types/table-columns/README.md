# Columnas de tabla

Table Columns define qué columnas tiene la tabla de líneas de un tipo de documento: qué extrae DocBits en cada columna, qué ve el usuario en la pantalla de validación y qué se envía al ERP en la exportación.

**Dónde:** Settings → Document Processing → Document Types → tarjeta del tipo de documento → enlace **Tables** (la página se titula *Table columns*). Solo los administradores pueden abrirla. Esta página configura las columnas de la tabla de líneas, no las columnas del panel.

<figure><img src="../../../../../.gitbook/assets/table-columns-use-ai-20261207-es.png" alt="Página Columnas de tabla con el desplegable Utilizar IA de una columna abierto con Predeterminado, Sí y No"><figcaption><p>La lista de columnas de tabla. El desplegable <strong>Utilizar IA</strong> de una columna ofrece Predeterminado, Sí y No.</p></figcaption></figure>

## Qué se ve

Cada fila es una columna de una tabla. La lista muestra:

| Columna | Significado |
|---|---|
| **Column name** | Nombre técnico, generado a partir del título (mayúsculas, guiones bajos). Se utiliza en scripts, mapeos de exportación y en la API. No se puede cambiar después. |
| **Title** | Etiqueta que se muestra en la pantalla de validación. Haga clic en el título para editarlo en la propia lista, o use el icono de traducción en la columna *Actions* (*Actualizar clave de traducción*). |
| **Column Type** | Amount, STRING, Date, Number o BOOLEAN. Determina la validación y el formato. |
| **Table name** | La tabla a la que pertenece la columna, por ejemplo `INVOICE_TABLE`. |
| **Is Required** | El documento no se puede aprobar mientras esta columna esté vacía en alguna fila. |
| **Read Only** | Los usuarios ven el valor, pero no pueden editarlo. |
| **Hidden** | La columna no se muestra ni se exporta. Sirve para desactivar las columnas predeterminadas que no necesita. |
| **Use AI** | Selección de tres estados: Predeterminado hereda la selección de IA del tipo de documento, Sí solicita expresamente la columna y No la excluye del esquema base. Es independiente de Obligatoria, Solo lectura y Oculta. Consulte [Use AI: Predeterminado, Sí o No](editing-and-deleting-columns.md#use-ai-predeterminado-si-o-no). |
| **Actions** | Icono de traducción: abrir el cuadro de diálogo *Actualizar clave de traducción*. Icono de información: de dónde procede la etiqueta mostrada (su traducción, la predeterminada, la clave). Menú de tres puntos: *Borrar*, solo para columnas creadas por su organización; las columnas predeterminadas solo se pueden ocultar. |

Sobre la lista, un **campo de búsqueda** filtra las filas (busca en todas las celdas). Las columnas de la lista se pueden reordenar arrastrando y soltando; este orden se guarda solo en su navegador. Dos botones:

* **Crear nueva tabla**: una segunda tabla de líneas para el tipo de documento (por ejemplo, una tabla de cargos junto a la tabla de artículos). El cuadro de diálogo pide un *Table name*: se guarda en mayúsculas, puede contener letras, números, guion y guion bajo (sin espacios) y debe ser único.
* **Agregar nueva columna de tabla**: abre el cuadro de diálogo descrito en [Añadir una nueva columna](adding-a-new-column.md).

## Columnas predeterminadas y columnas propias

Cada tipo de documento incluye un conjunto de columnas predeterminadas (para facturas: número de artículo, descripción, cantidad, precio unitario, importe total, impuesto, …). Pertenecen a DocBits, no a su organización, por lo que no se pueden eliminar; oculte las que no necesite. Las columnas que usted añade pertenecen a su organización y se pueden eliminar.

{% hint style="info" %}
**Los cambios se aplican solo a los documentos nuevos.** Una columna que añada, oculte o elimine aparece en los documentos que se carguen o se reinicien después del cambio. Los documentos que ya están en el dashboard conservan su tabla tal como se extrajo. Reinicie un documento para que adopte la nueva configuración.
{% endhint %}

## Páginas relacionadas

* [Propósito y uso](purpose-and-use.md): dónde aparecen las columnas de tabla
* [Añadir una nueva columna](adding-a-new-column.md)
* [Editar y eliminar columnas](editing-and-deleting-columns.md)
* [Buenas prácticas](best-practices-2.md)
* [Solución de problemas](troubleshooting-1.md)
* [Structured Output para tablas](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md): cómo usa la IA las columnas
* [Training Line Fields / Table Training](../../../../setup/document-training/training-line-fields-table-training/README.md): enseñe a DocBits dónde está la tabla de un proveedor
* [AI Table](../../../../../end-user-and-partner-section/end-user-section/ai-table/README.md): lo que ve el usuario en la pantalla de validación
