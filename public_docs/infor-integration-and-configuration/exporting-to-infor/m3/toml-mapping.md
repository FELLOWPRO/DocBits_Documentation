# Exportar a M3 con un mapeo TOML

Un mapeo TOML indica a DocBits **qué información de la factura debe recibir M3 y cómo prepararla**. Permite asignar el número de factura, la moneda o las líneas de pedido a los campos de M3. También puede contener reglas para determinadas diferencias entre una factura y su pedido de compra.

El archivo contiene instrucciones; no envía facturas por sí solo. DocBits lo utiliza mediante una configuración activa **Infor IDM + M3 (TOML)** para el documento.

## ¿Qué puedo hacer con TOML?

| Objetivo | Configuración | Ejemplo |
| --- | --- | --- |
| Enviar datos de la factura | Asignar un campo de DocBits a un campo de cabecera de M3. | Número de factura en `SINO`. |
| Enviar información del pedido | Asignar valores de cada línea de recepción preparada. | Número de pedido de la línea en `PUNO`. |
| Enviar importes y líneas adicionales | Mapear las líneas de impuestos, costes y cargos que correspondan. | Importe de un coste en una línea de M3. |
| Tratar diferencias con el pedido | Definir criterios y acciones para los casos admitidos por el proceso. | Decidir qué ocurre con un precio fuera de tolerancia. |
| Tratar notas de débito o crédito | Configurar sus mapeos separados cuando el proceso las genera. | Cabecera y líneas de una nota resultante. |

Los campos obligatorios dependen de su instalación de M3. Acuerde las reglas y sus consecuencias contables con los responsables de M3 y finanzas. No todas las facturas generan todos los tipos de línea.

## Siga una factura durante la exportación

Imagine una factura de prueba **INV-1001** con una línea de pedido:

1. DocBits lee la factura y los campos extraídos.
2. Si se coteja con un pedido, las reglas configuradas intervienen en las líneas y valores preparados.
3. TOML coloca los valores en campos de M3: en este ejemplo, el número de factura en `SINO` y el número de pedido de cada recepción en `PUNO`.
4. La configuración TOML activa envía los datos al destino configurado. Compruebe el resultado en DocBits y confirme la recepción y contabilización en M3.

Una vista previa o una configuración activa no demuestran por sí solas la recepción o contabilización. El ejemplo tampoco significa que toda exportación genere líneas de pedido o contabilice automáticamente.

## Paso 1: Preparar una prueba segura

1. Identifique la organización, el tipo de documento y, si procede, la suborganización.
2. Obtenga una plantilla TOML aprobada y los archivos de conexión Infor y mapeo IDM adecuados. El archivo de conexión puede contener credenciales; trátelo de forma segura.
3. Conserve una copia del mapeo que funciona. Prepare una factura representativa y un destino de **prueba** M3, incluidos los casos de pedido y diferencias pertinentes.

## Paso 2: Elegir los datos que recibirá M3

Abra **Configuración → Procesamiento de documentos → Consulta de datos maestros → Gestión de reglas** y el conjunto de reglas aplicable. Duplique primero una plantilla **Default** de solo lectura. El panel del archivo TOML muestra el mapeo; la lista de reglas muestra lo que puede modificar los datos preparados.

Busque la cabecera y las líneas de recepción. Este fragmento es ilustrativo, **no es un archivo completo**:

```toml
[export_configuration.header.fields]
SINO = "[invoice_id]"

[export_configuration.receipt_lines.fields]
PUNO = "[[purchase_order]]"
```

Lea `SINO = "[invoice_id]"` así:

1. `SINO` es el campo de destino de M3.
2. `[invoice_id]` identifica el campo del documento de DocBits que se debe leer.
3. Si contiene `INV-1001`, ese es el valor previsto para `SINO`.

`[[purchase_order]]` lee el pedido de la **línea actual**. En estos ejemplos, corchetes simples dentro de comillas indican un campo del documento y dobles, un valor de línea. El texto sin corchetes es fijo. Los corchetes del encabezado de sección identifican una parte del archivo y tienen otra función.

Confirme los identificadores de origen y destino con su responsable de integración. Mantenga las comillas y los corchetes al editar y guarde el conjunto de reglas. Un TOML válido puede producir valores incorrectos si el campo o el tipo de línea es erróneo.

### Otras partes del archivo

| Sección | Función |
| --- | --- |
| `metadata` | Describe la versión y el archivo; no activa la exportación. |
| `export_configuration.header.fields` | Mapea datos de toda la factura. |
| `export_configuration.receipt_lines.fields` | Mapea cada línea de recepción preparada. |
| `tax_lines`, `cost_lines`, `order_header_charges`, `order_line_charges` | Mapean los impuestos, costes y cargos presentes. |
| `debit_note`, `credit_note` | Mapeos separados de las notas generadas por el proceso. |
| `conflict_resolution.rule` | Reglas con indicador activo, criterios y acciones. |
| `enums` | Opciones con nombre; no las activa automáticamente como reglas. |

Consulte [Gestión de reglas](../../../administration-and-setup/settings/document-processing/rule-manager/README.md) para editar criterios y acciones. Pruebe un caso que cumpla la condición y otro que no; el resultado correcto depende de la regla acordada.

## Paso 3: Asignar TOML a la exportación

<figure><img src="../../../.gitbook/assets/prior-u024-es.png" alt="Configuración de exportación Infor IDM + M3 con TOML"><figcaption><p>Configuración de exportación Infor IDM + M3 con TOML</p></figcaption></figure>

1. Abra **Configuración → Exportar** en la organización prevista. Cree o abra una configuración que tenga permiso para mantener.
2. Elija **Tipo de Documento** y, si corresponde, **Suborganización**.
3. En **Exportar**, seleccione **Infor** y, en el tipo de Infor, **Infor IDM + M3 (TOML)**. En la captura, la marca Infor aparece como **Información** y el subtipo como **Tipo de información**.
4. Añada los archivos de conexión y mapeo IDM necesarios. En el campo de mapeo TOML, cargue el archivo aprobado o seleccione el conjunto guardado con la opción de selección TOML. En la captura se llama **Seleccionar muestra Toml**; otras versiones usan **Select Toml Sample** o **Select TOML**. El mapeo `.properties` de la otra variante M3 es distinto.
5. Revise tipo de documento, ámbito y archivos antes de guardar. Vuelva a abrir la configuración para comprobar la TOML asignada. Siga su proceso de aprobación al activar o modificar una configuración.

## Paso 4: Comprobar la exportación TOML activa

Busque la fila del documento y suborganización correctos en la lista de exportaciones:

1. Debe estar **activa**, con indicador verde.
2. **Método de exportación** debe ser `infor-m3-toml-cloud`. `infor-m3-cloud` corresponde a la otra variante de mapeo M3.
3. Abra la configuración y confirme el archivo o conjunto TOML previsto. El título puede elegirse libremente y no basta para identificar el método.

Esto muestra la configuración actual; no demuestra qué archivo utilizó una exportación anterior ni que M3 recibiera una factura.

## Paso 5: Probar valores y transferencia

1. En un entorno no productivo, guarde y asigne el conjunto a la configuración pertinente. Abra **Test Export Json** en Gestión de reglas, introduzca el ID del documento y pulse **Test**. Se usa la configuración guardada y asignada; los cambios sin guardar no se usan.
2. Compare número de factura, proveedor, moneda, fechas y total con el documento. Después revise todas las líneas de recepción, impuestos, costes y cargos aplicables. En el ejemplo, `SINO` debe contener `INV-1001`.
3. Pruebe los casos de pedido y diferencias relevantes. Una cabecera correcta no valida por sí sola las líneas o reglas.
4. Ejecute la prueba completa con un destino autorizado. Compruebe DocBits y confirme con el responsable de M3 **recepción y contabilización por separado**. Una solicitud aceptada no confirma la contabilización.

## Si el resultado no coincide

| Observación | Primera comprobación |
| --- | --- |
| Campo vacío o incorrecto | ID de DocBits, corchetes, tipo de línea y TOML guardada asignada a la configuración activa. |
| Línea ausente o importe diferente | Documento de origen, líneas preparadas y resultado de las reglas antes de modificar el mapeo. |
| M3 rechaza la transferencia | Respuesta, requisitos del campo de destino y conexión. Antes de reenviar, compruebe si ya se recibió el documento. |

Véase también la [integración M3](README.md).
