# Configuración de ZUGFeRD

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
Tutorial de factura electrónica de DocBits: procesar XRechnung / ZUGFeRD (Factur-X), validar datos y automatizar flujos de trabajo
{% endembed %}

Las facturas ZUGFeRD funcionan desde el primer momento: la configuración estándar está siempre activa. Modifíquela solo si los archivos de sus proveedores llevan valores en lugares que la configuración predeterminada no lee, o si necesita un campo adicional en la pantalla de validación. Esta página explica dónde modificar los tres pasos de configuración de un formato ZUGFeRD y cómo ponerlo en producción de forma segura. Para la lista de campos que DocBits lee de forma predeterminada, consulte el [Resumen de ZUGFeRD](README.md).

## Versiones compatibles

DocBits admite las versiones de ZUGFeRD 1.0, 2.0, 2.1, 2.2, 2.3, 2.3.2, 2.4 y 2.5 (CII y UBL), cada una con sus propias entradas de E-Doc. Consulte la [tabla de versiones](README.md#versiones-de-zugferd-admitidas) y la [guía de Alemania](../supported-electronic-documents/germany.md) para más detalles.

## Abrir la configuración

1. Vaya a **Configuración → Procesamiento de Documentos → Tipos de documento → Factura**.
2. Haga clic en **E-Doc**. La lista muestra todos los formatos de documento electrónico disponibles, agrupados por país.
3. Abra la versión de ZUGFeRD que desea modificar. Cada versión tiene los tres pasos **Transformation**, **Preview** y **Extraction Paths**.

## ¿Qué paso debo modificar?

| Paso | Qué hace | Modifíquelo cuando |
| --- | --- | --- |
| **Transformation** | Lee el XML incrustado en el PDF y guarda los valores en una estructura XML nueva y más sencilla. | Un valor está en un lugar que la configuración predeterminada no lee, o quiere derivar un valor. |
| **Preview** | Genera una vista legible del documento. | Solo para **Factur-X**. Los documentos ZUGFeRD utilizan el PDF original como vista previa. |
| **Extraction Paths** | Rellena los campos de DocBits en la pantalla de validación, por ejemplo la tabla de la factura. | Quiere otro valor XML en un campo de DocBits existente, o que se rellene un campo nuevo. |

## Modificar un paso de forma segura

Los tres pasos siguen el mismo patrón. Un borrador nunca afecta a los documentos en producción hasta que lo activa.

1. Abra el paso (**Transformation**, **Preview** o **Extraction Paths**).
2. Cree un nuevo borrador con el **icono del lápiz** y seleccione el borrador.
3. Cree un campo nuevo o modifique uno existente (consulte las notas específicas de cada paso más abajo).
4. Haga clic en **Save**. Guardar solo almacena un borrador.
5. Pruebe el borrador con el panel de pruebas de **Preview** y un documento representativo cargado.
6. Active el borrador con la **marca de verificación**.

{% hint style="warning" %}
Tras la activación, la nueva versión se utiliza para todos los documentos ZUGFeRD futuros de este formato en su organización. Pruebe primero con una factura representativa y una nota de crédito.
{% endhint %}

### Transformation

En la transformación define la ruta que localiza un valor en el archivo XML y lo guarda en una estructura nueva, lo que facilita el acceso posterior a los datos.

Si añade o cambia el nombre de valores aquí, debe utilizar las **rutas XML recién creadas**, no las originales, en la **Preview** y en las **Extraction Paths**.

### Preview

La vista previa se utiliza solo para **Factur-X** y no para ZUGFeRD; ZUGFeRD utiliza el PDF original. Para Factur-X genera una versión legible del documento que puede personalizar con HTML. Si ha modificado la Transformation, haga referencia a las nuevas rutas XML en el diseño de la vista previa.

### Extraction Paths

Las rutas de extracción rellenan la pantalla de validación, como la tabla de la factura o los campos configurados en el diseño de la factura.

* El lado izquierdo es el **ID del campo de DocBits**. Encontrará los ID en **Configuración → Procesamiento de Documentos → Tipos de documento → Factura → Fields**.
* El lado derecho es la **ruta al valor** creado en la Transformation.

## Reglas utilizadas y activación

Las reglas específicas de la organización tienen prioridad sobre las predeterminadas para el formato eDoc detectado. Compruebe la Transformation activa y compruebe qué nodo proporciona `invoice_type` en el XML transformado; la ruta depende del formato. Una Preview renderizada no demuestra el tipo de documento almacenado. Consulte la [guía de resolución de problemas de clasificación](../credit-note-recognized-as-invoice.md) para conocer los códigos 381/261, los scripts posteriores y las precauciones para volver a procesar documentos.
