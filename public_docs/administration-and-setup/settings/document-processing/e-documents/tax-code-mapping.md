# Asignar categorías de IVA de facturas electrónicas a códigos ERP

Las facturas electrónicas pueden contener una categoría de IVA como **S** en lugar del código fiscal del ERP. La **asignación de códigos fiscales de documentos electrónicos** define la conversión prevista. Es independiente de la edición de importes fiscales y de las reglas de validación de facturas electrónicas.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-page-20261207-es.png" alt="La página Mapeo de códigos tributarios de eDoc con el botón Agregar mapeo y una tabla vacía"><figcaption><p>Mapeo de códigos tributarios con una tabla vacía. Los registros se añaden con Agregar mapeo.</p></figcaption></figure>

## Antes de empezar

Necesita permisos de administrador; la página no está disponible para otros usuarios. Los cambios se aplican solo a la organización actual. Tenga a mano el país fiscal, la categoría de IVA y el tipo impositivo de las facturas afectadas, así como el código fiscal del ERP acordado con su administrador del ERP.

## Añadir una asignación

1. Abra **Ajustes → Procesamiento de documentos → Documentos electrónicos → Mapeo del código tributario**. La tabla muestra los registros existentes con las columnas **País de impuestos**, **Categoría de IVA de la factura electrónica**, **Tasa impositiva (%)**, **Código fiscal ERP**, **Suborganizaciones** y **Activo**. Una tabla vacía solo muestra la fila de encabezado.
2. Seleccione **Agregar mapeo**.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-form-20261207-es.png" alt="El diálogo Agregar asignación de códigos fiscales antes de guardar ningún registro"><figcaption><p>El formulario antes de guardar ningún registro.</p></figcaption></figure>

3. Introduzca el **país de impuestos** como código ISO de dos letras, por ejemplo `DE`. El campo es obligatorio.
4. Seleccione la **Categoría de IVA de la factura electrónica** (por defecto **S — Standard rate**). La lista es fija y contiene las diez categorías siguientes. Tienen significados distintos; no las intercambie para evitar un error.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-category-20261207-es.png" alt="La lista de las diez categorías de IVA de la factura electrónica abierta en el diálogo Agregar asignación de códigos fiscales"><figcaption><p>La lista fija de categorías de IVA.</p></figcaption></figure>

5. Si lo desea, introduzca la **Tasa impositiva (%)**. Déjelo vacío para que coincida con cualquier tipo de esta categoría.
6. Introduzca el **Código fiscal ERP**. Déjelo vacío para permitir expresamente que la categoría original se exporte sin convertir; úselo solo si el destino acepta la categoría. Estos registros se muestran con una insignia naranja **allowed unmapped**.
7. Si lo desea, elija una de las **Suborganizaciones** (selección única). Déjelo vacío para aplicar la asignación a toda la organización. Para varias suborganizaciones, cree un registro para cada una.
8. Seleccione **Agregar**. Los registros nuevos siempre están activos; la columna **Activo** es solo de visualización (marca verde).
9. Pruebe una factura electrónica representativa con un destino de exportación controlado y pruebe también una asignación ausente para comprobar el caso de error.

| Código | Significado |
|---|---|
| S | Tipo estándar |
| AA | Tipo reducido |
| Z | Tipo cero |
| E | Exento de impuestos |
| AE | Inversión del sujeto pasivo |
| K | Exento intracomunitario |
| G | Exportación fuera de la UE |
| O | Fuera del ámbito del impuesto |
| L | Islas Canarias (IGIC) |
| M | Ceuta y Melilla (IPSI) |

Las etiquetas de las categorías se muestran en inglés en todos los idiomas de la interfaz.

Por ejemplo, una factura alemana con categoría `S` y tipo `19` necesita el código del ERP configurado para ese caso. Obtenga el código real de la configuración de su ERP; un código de demostración no es un valor predeterminado de producción.

## Reglas de entrada

* El país fiscal debe tener exactamente dos letras.
* El código fiscal del ERP puede tener como máximo 50 caracteres y no debe contener guion bajo (`_`).
* Solo puede existir un registro activo para la misma combinación de país, categoría, tipo impositivo y suborganización. De lo contrario, DocBits rechaza el registro con el mensaje «An active mapping with this key already exists».

## Qué registro se utiliza

Cuando varios registros encajan con una línea de factura, gana el más específico: un registro de la suborganización prevalece sobre uno de toda la organización, y un registro con un tipo impositivo exacto prevalece sobre uno solo de la categoría. Si dos registros son igual de específicos, la coincidencia es ambigua y la exportación se detiene con un error, así que evite los registros que se solapan.

## Qué ocurre en la exportación

Antes de una exportación, DocBits sustituye las categorías de IVA originales (como `S` o `Z`) en los campos de código fiscal y en las columnas fiscales de las tablas por el código fiscal del ERP asignado. Si una categoría no tiene registro, la exportación se detiene con un error en lugar de enviar al ERP un código fiscal no válido. Un registro con el código del ERP vacío deja pasar la categoría original. Los cambios se aplican solo a las exportaciones posteriores; las exportaciones anteriores no se modifican.

## Cambiar o eliminar una asignación

Los registros no se pueden editar. Para cambiar uno, elimínelo con el icono rojo de papelera de la última columna (confirme el diálogo) y vuelva a añadirlo. La eliminación es permanente y afecta solo a las exportaciones futuras.

## Resolver un error

Ante un error de asignación ausente, compare el país, la categoría, el tipo impositivo y la suborganización de la factura con sus registros. Compruebe la respuesta de la integración antes de repetir una exportación con un resultado de destino incierto.

Consulte [Validación de facturas electrónicas](validation-rules/README.md) y [Exportación](../export/README.md).
