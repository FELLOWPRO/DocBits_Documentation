# Importar y exportar datos con la API de DocBits

Utilice la API de DocBits para importar datos maestros y obtener datos de documentos procesados tras una notificación. Su integración realiza las solicitudes y transfiere los resultados al sistema de destino. Swagger describe las operaciones disponibles en su entorno.


## Planificar la integración API de DocBits <a id="admin-and-integrator-checklist"></a>

**Administrador de DocBits**

- Identifique entorno, organización, suborganización, tipos y conjuntos de datos. Proporcione una clave dedicada con permisos mediante un canal seguro y planifique responsable, rotación y revocación.
- Acuerde destino y contrato del webhook, autenticación, contenido, evento y errores. Pruebe primero con datos de prueba y configure únicamente la integración necesaria.
- Identifique archivo original o procesado y adjuntos, mapeo de destino y responsables de monitorización y resolución de errores.

**Integrador del cliente**

- Guarde la clave de forma segura, restrinja su uso y no registre credenciales ni documentos. Compruebe conexión y acceso a organización y suborganización.
- Implemente receptor, llamadas, mapeo, transferencia, gestión de duplicados, monitorización y recuperación. Registre IDs y resultados para conciliación.
- Verifique evento y contenido en pruebas y compruebe carga, estado, recuperación, archivos, importación, lectura y transferencia con datos representativos.

![Responsabilidades de configuración de la integración API de DocBits](../../.gitbook/assets/api-integration-setup-es.png)

## Antes de empezar <a id="before-you-start"></a>

1. Solicite la URL base, la URL de Swagger/OpenAPI, una [clave API](../../administration-and-setup/settings/global-settings/integration/api-key-management.md) y el ID de organización del **entorno de pruebas**. Utilice el mismo entorno y organización para el webhook y la API.
2. Conceda a la cuenta de integración acceso a los documentos y datos necesarios. Guarde la clave en un gestor de secretos, no en código, capturas ni registros.
3. Abra Swagger, autorícese y revise parámetros y respuestas. Los ejemplos usan la cabecera `X-API-KEY`; si hay diferencias, prevalece el contrato Swagger implementado.
4. Acuerde con DocBits el destino y contrato de notificación: evento de estado finalizado, autenticación, campo de ID, respuesta esperada y tratamiento de errores.

Los ejemplos usan las variables `DOCBITS_API_BASE_URL`, `DOCBITS_API_KEY`, `DOCBITS_ORG_ID` y `DOC_ID` para el ID recibido. La URL base debe incluir el prefijo del entorno y no terminar en barra.


Producción: URL base `https://api.docbits.com/prod-api`, [Swagger](https://api.docbits.com/docs), [OpenAPI](https://api.docbits.com/prod-api/openapi.json). En **Authorize**, introduzca la clave en `X-API-KEY` sin prefijo `Bearer`. **Try it out** habilita la edición y **Execute** envía una solicitud real. Compruebe la conexión con una lectura:


```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/document_type/get_document_types" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

La respuesta correcta contiene `success: true` y un array `data` de tipos de documento. Revise el contenido; conectar no garantiza acceso a todos los datos.

## Operaciones API

| Método y ruta | Datos obligatorios | Uso |
| --- | --- | --- |
| `GET /document_type/get_document_types` | Clave autenticada | [Tipos de documento](#before-you-start) |
| `POST /document/process_documents` | Formulario: `org_id`, `files` | [Cargar documento](#upload-a-document-and-check-its-status) |
| `GET /document/status/by-id/{doc_id}` | Ruta: `doc_id`; consulta: `org_id` | [Estado](#upload-a-document-and-check-its-status) |
| `GET /document/by-id/{doc_id}` | Ruta: `doc_id`; consulta: `org_id` | [Obtener datos](#export-receive-a-notification-and-retrieve-a-document) |
| `GET /master_data_lookup/get_dataset_types` | Clave autenticada | [Conjuntos](#import-send-supplier-and-purchase-order-data) |
| `GET /master_data_lookup/get_dataset_fields` | Consulta: `dataset_name` | [Campos](#import-send-supplier-and-purchase-order-data) |
| `POST /master_data_lookup/import_data` | Formulario: `data_type` y CSV en `file` o `csv_data` | [Importar CSV](#import-send-supplier-and-purchase-order-data) |
| `GET /master_data_lookup/get_data` | Consulta: `data_type` | [Leer páginas](#read-back-and-reconcile) |
| `GET /master_data_lookup/download_csv` | Consulta: `data_type`; establecer `delimiter` | [Descargar CSV](#read-back-and-reconcile) |
| `GET /resource/document/{doc_id}/{filename}` | Ruta: `doc_id`, `filename`; consulta: `token` para autenticación | [Obtener archivo](#export-receive-a-notification-and-retrieve-a-document) |

## Cargar un documento y consultar su estado <a id="upload-a-document-and-check-its-status"></a>

Envíe un PDF de prueba mediante multipart con `org_id` y `files`; repita `files` para varios archivos. La `sub_org_id` opcional debe pertenecer a la organización. Revise cada resultado y `doc_id`; un ID no significa que haya terminado el procesamiento. `X-Idempotency-Key` solo ofrece protección de duplicados de mejor esfuerzo y puede fallar en abierto, sin garantía de ejecución única. Investigue resultados inciertos antes de reenviar. Consulte el estado:


```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/document/process_documents" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "org_id=$DOCBITS_ORG_ID" \
  -F "files=@invoice.pdf;type=application/pdf"
```


```bash
curl --fail-with-body --get \
  "$DOCBITS_API_BASE_URL/document/status/by-id/$DOC_ID" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Una respuesta correcta abreviada tiene esta forma; estado y nombre dependen del documento:


```json
{"success": true, "status": "<status>", "name": "<filename>", "is_locked": false}
```

Si el documento no existe, la respuesta puede ser `{"success": false, "message": "No record found"}`.

Incluso con HTTP 200 puede aparecer `success: false`. Consulte con una frecuencia acordada y escale errores o tiempos agotados. No cambie el estado a terminado para confirmar recepción.

## Exportación: recibir una notificación y obtener un documento <a id="export-receive-a-notification-and-retrieve-a-document"></a>

![Flujo de notificación webhook y recuperación de documentos](../../.gitbook/assets/api-integration-export-es.png)

### Distinguir contratos de webhook

Un webhook de exportación configurado puede enviar datos transformados como JSON durante la exportación, antes del estado finalizado. Confirme la recepción rápidamente y procese de forma asíncrona; esperar al estado finalizado en la solicitud puede bloquear la exportación. Una notificación separada de estado finalizado con ID requiere evento y contenido acordados. `POST /export-configurations/webhook` tiene un contrato administrativo separado: revise esquema y permisos en Swagger.


La notificación indica a su integración que debe recuperar el documento. Configure el webhook acordado para documentos finalizados y use el ID recibido. Confirme la estructura JSON y el comportamiento de entrega; no suponga que la notificación contiene los datos extraídos o el archivo.

1. Reciba y autentique la notificación según lo acordado. Registre el ID junto con el evento.
2. Obtenga el documento con su ID y el de organización. Codifique los parámetros para URL al crear solicitudes mediante programación:

```bash
curl --fail-with-body --get \
  "$DOCBITS_API_BASE_URL/document/by-id/$DOC_ID" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

3. Compare la respuesta, campos de cabecera, tablas, tipo y estado con DocBits. Exporte solo si el estado es el esperado para un documento finalizado; investigue otros estados. Asigne los campos necesarios. Revise errores en el cuerpo, incluido `success: false` con HTTP 200; el éxito HTTP no garantiza la transferencia al destino.
4. Para recuperar el archivo: `GET /resource/document/{doc_id}/{filename}` valida el parámetro `token` con el mismo validador que la autenticación por cabecera API; esta ruta no lee la cabecera por sí sola. Confirme token admitido y nombre exacto con DocBits. Defina `DOCBITS_FILE_TOKEN` y exporte `DOCBITS_FILENAME` como variable de entorno. Confirme cuál es el original o archivo procesado y qué adjuntos necesita. Proteja credenciales en argumentos de proceso, registros proxy, historial y monitorización; verifique el contenido porque pueden usarse rutas alternativas.


   ```bash
   ENCODED_FILENAME=$(python3 -c 'import os, urllib.parse; print(urllib.parse.quote(os.environ["DOCBITS_FILENAME"], safe=""))')
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/resource/document/$DOC_ID/$ENCODED_FILENAME" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     --data-urlencode "token=$DOCBITS_FILE_TOKEN" \
     --data-urlencode "download=true" \
     --output downloaded-document
   ```


5. Transfiera datos y archivo y registre el resultado con el ID. Gestione notificaciones duplicadas y compruebe si el destino ya contiene el documento antes de repetir.

Pruebe un documento finalizado de extremo a extremo y compare ID y valores en DocBits, webhook, respuesta y destino. Pruebe también documentos ausentes o sin permiso, fallos temporales del destino y notificaciones repetidas. Acuerde cómo detectar y recuperar notificaciones perdidas o fallidas; no presuponga una política de reintentos.

## Importación: enviar proveedores y pedidos <a id="import-send-supplier-and-purchase-order-data"></a>

![Flujo de importación y verificación de datos maestros](../../.gitbook/assets/api-integration-import-es.png)


La importación admite CSV como formulario multipart. El sistema cliente proporciona los datos; DocBits no los extrae del origen en este flujo. Se usa la organización de la clave autenticada; `sub_org_id` permite seleccionar una suborganización autorizada. Consulte `POST /master_data_lookup/import_data` y los tipos disponibles en Swagger.

| Campo | Uso |
| --- | --- |
| `data_type` | Seleccione `supplier` o `purchase_order`. |
| `file` | Archivo CSV; deje `csv_data` vacío porque, si contiene datos, tiene prioridad. |
| `delimiter` | Separador CSV `,` o `;`, según el archivo. |
| `replace_all` | Por defecto `false`. `true` elimina datos existentes del tipo elegido antes de importar; puede afectar a registros de la organización. No lo use para importaciones incrementales. |
| `on_conflict` | Por defecto `REPLACE`; `IGNORE` omite registros existentes donde esté disponible. No evita el borrado con `replace_all=true`. Confirme el comportamiento de su versión. |
| `sub_org_id` | Suborganización opcional; confirme alcance y acceso con su administrador. |

### Descubrir conjuntos y campos

Consulte conjuntos y campos; si corresponde añada `sub_org_id` codificado a las consultas GET y como campo al formulario de importación:


```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_types" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_fields" \
  --data-urlencode "dataset_name=supplier" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

### Diseñar la carga de proveedores y pedidos <a id="design-the-supplier-and-order-feed"></a>

Importe proveedores antes de pedidos. Asigne identificadores estables a `supplier_number` y al `supplier_id` del pedido y confirme la relación con DocBits; no se garantiza automáticamente. Acuerde `customer_number`, `supplier_name`, `purchase_order_number`, `line_number`, `item_id`, `quantity`, `unit_of_measure`, `unit_price`, unidades y decimales. Use un número estable por pedido y otro distinto por línea.

| Valor de origen | CSV de proveedor | CSV de pedido | Comprobación |
| --- | --- | --- | --- |
| Identificador de proveedor | `supplier_number` | `supplier_id` | Confirme la relación en DocBits antes de importar pedidos. |
| Nombre del proveedor | `supplier_name` | `supplier_name` | Mantenga coherencia con el proveedor identificado. |
| Identificador de empresa/cliente | `customer_number` | Según el mapeo | Mantenga coherencia de organización y empresa. |
| Identificador del pedido | — | `purchase_order_number` | Repita un valor estable en cada línea. |
| Identificador de línea | — | `line_number` | Utilice un valor estable y distinto para cada línea. |
| Artículo, cantidad, unidad y precio | — | `item_id`, `quantity`, `unit_of_measure`, `unit_price` | Mapee unidades y decimales y compruebe el emparejamiento. |

Pruebe la carga inicial en lotes pequeños. Para cambios use `replace_all=false`. `REPLACE` no es PATCH: los campos omitidos pueden vaciar valores existentes; envíe registros completos. Las líneas omitidas en un CSV posterior no se eliminan automáticamente. Acuerde otro proceso para líneas eliminadas o cerradas. `replace_all=true` elimina datos antes de importar incluso con `IGNORE`.

Empiece con un archivo de prueba aprobado `suppliers.csv` y sustituya los valores ficticios:

```csv
customer_number,supplier_number,supplier_name,country_code
TEST-CUSTOMER,SUP-001,Example Supplier,DE
```

Envíelo de forma incremental:

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=supplier" \
  -F "file=@suppliers.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

Cada fila representa una línea. La primera fila del pedido aporta la cabecera; repita número y valores de cabecera coherentes. Los valores siguientes son ilustrativos:

Guarde el siguiente archivo de pedidos separado como `purchase-orders.csv`.

```csv
purchase_order_number,supplier_id,supplier_name,line_number,item_id,description,quantity,unit_of_measure,unit_price,currency
PO-001,SUP-001,Example Supplier,10,ITEM-001,Example item,2,EA,12.50,EUR
PO-001,SUP-001,Example Supplier,20,ITEM-002,Second item,1,EA,5.00,EUR
```

Importar el pedido:


```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=purchase_order" \
  -F "file=@purchase-orders.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

Un pedido nuevo con dos líneas cuenta como tres registros insertados: cabecera y dos líneas. Los contadores son texto en el mensaje de éxito, no campos numéricos independientes. Revise respuesta y registros.

Consulte la [referencia de campos CSV](../importing-supplier-and-purchase-order-data-into-docbits-from-csv-files.md) y acuerde la asignación completa, especialmente identificadores de proveedor y línea, unidades y estados. Verifique la cabecera y cada línea en DocBits antes de automatizar.

Revise el estado HTTP y el cuerpo, incluidos indicador de éxito, errores y cantidades insertadas/actualizadas. Compruebe el proveedor o pedido y sus líneas en DocBits y repita una importación controlada para verificar los conflictos. Conserve los identificadores de origen y compare cantidades. Programe más importaciones solo después de comprobar asignación y actualización.

## Consultar y conciliar <a id="read-back-and-reconcile"></a>

Use `skip` y `limit` para recorrer las páginas y compare IDs y campos en la misma organización/suborganización; las lecturas pueden almacenarse en caché. Use `purchase_order` para pedidos:


Aumente `skip` en el tamaño de página `limit` en cada solicitud hasta verificar todas las páginas relevantes.

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_data" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "skip=0" \
  --data-urlencode "limit=10" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Puede descargar una instantánea CSV. La implementación examinada limita la exportación a 100.000 registros; para conjuntos mayores use `get_data` paginado:


```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/download_csv" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "delimiter=," \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  --output suppliers-export.csv
```

## Solución de problemas <a id="troubleshooting"></a>

| Síntoma | Comprobación |
| --- | --- |
| Error de autenticación o acceso | URL, entorno, clave, organización y permisos; confirme la autenticación en Swagger. |
| Documento no encontrado | ID de la notificación, organización, entorno y acceso. |
| CSV rechazado o una sola columna | Codificación, cabeceras y separador; deje `csv_data` vacío al enviar archivo. |
| Importación aceptada pero faltan datos | Cuerpo y cantidades, organización/suborganización, asignación, conflictos y registros en DocBits. |
| Notificación recibida pero destino vacío | Correlacione por ID y revise recuperación, asignación y transferencia por separado. |

Para soporte proporcione entorno, operación, fecha y hora, ID de documento o lote y error depurado. No comparta claves ni datos sensibles sin ocultar. La implementación y asistencia dependen del alcance acordado.

## Alcance de la verificación

Se comprobaron rutas y parámetros contra OpenAPI de producción y la implementación. Los ejemplos no se ejecutaron con credenciales reales de clientes; valide acceso, permisos, webhook y archivo en pruebas.
