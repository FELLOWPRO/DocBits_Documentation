# Planificar la integración API de DocBits

Esta guía ayuda al integrador a conectar un sistema cliente con DocBits. Abarca la importación de proveedores y pedidos y la entrega de documentos procesados y datos. Consulte la [guía API detallada](import-and-export.md) para operaciones, ejemplos y precauciones.

![Proceso de integración de DocBits desde la configuración hasta la monitorización](../../.gitbook/assets/api-integration-overview-es.png)

| Etapa | Responsable | Resultado |
| --- | --- | --- |
| 1. Acordar alcance | Cliente, administrador de DocBits e integrador | Entornos, organización, datos, tipos, mapeos y responsabilidades acordados. |
| 2. Conectar | Administrador e integrador | Credenciales de prueba y comprobación de conexión de lectura. |
| 3. Cargar proveedores | Integrador y responsable del sistema de origen | Archivo mapeado, importación correcta y registros verificados. |
| 4. Cargar pedidos | Integrador y responsable del sistema de origen | Cabeceras y líneas mapeadas, proveedores vinculados y registros verificados. |
| 5. Cargar documentos si procede | Integrador | IDs de prueba y estado de procesamiento comprobado. |
| 6. Entregar datos y archivos terminados | Administrador e integrador | Notificación, recuperación y transferencia acordadas con resultados registrados. |
| 7. Probar y operar | Cliente e integrador | Pruebas aceptadas y responsables de horarios, monitorización y recuperación. |

## 1. Acordar alcance y entrega

El cliente es responsable de los sistemas de origen y destino y sus mapeos. El integrador implementa solicitudes, transformaciones, reintentos y monitorización. Acuerden el alcance y las responsabilidades de la asistencia de DocBits antes de empezar.

El administrador de DocBits proporciona:

- URLs base de API y Swagger de prueba y producción, ID de organización y, cuando corresponda, de suborganización.
- Una clave API dedicada con los permisos necesarios mediante un canal seguro aprobado, y el responsable de su rotación y revocación.
- Tipos de documento, conjuntos de proveedores y pedidos, definiciones de campos y relación entre identificadores de proveedor.
- Evento, contenido, autenticación del receptor y respuesta acordados; para archivos, token aceptado y selección del nombre.
- Contacto de soporte, restricciones de entorno y tratamiento de errores esperado.

El integrador documenta el mapeo y valida los supuestos con datos representativos. Consulte la [lista de configuración](import-and-export.md#planificar-la-integración-api-de-docbits).

## 2. Conectar e inspeccionar Swagger

Abra Swagger del entorno seleccionado, autorícese con `X-API-KEY` y consulte los tipos de documento. Confirme organización y permisos antes de escribir datos. Consulte [conexión y ejemplos](import-and-export.md#antes-de-empezar).

## 3. Mapear y cargar proveedores

Acuerde identificadores estables de proveedor y cliente y asigne los campos de origen a las columnas CSV de DocBits. Importe un lote pequeño, examine la respuesta y lea los registros. Acuerde las actualizaciones y el tratamiento de proveedores eliminados. Consulte [importación de proveedores](import-and-export.md#importación-enviar-proveedores-y-pedidos).

## 4. Mapear y cargar pedidos

Tras verificar los proveedores, mapee cabeceras y líneas, incluidos identificadores estables, referencia de proveedor, cantidades, unidades y precios. Repita la cabecera en cada línea. Compruebe un pedido de dos líneas y su proveedor. Acuerde carga inicial, actualizaciones incrementales y tratamiento de líneas eliminadas o cerradas. Consulte [mapeo y conciliación](import-and-export.md#diseñar-la-carga-de-proveedores-y-pedidos).

## 5. Cargar documentos si procede

Si la integración proporciona documentos, envíe un archivo de prueba y guarde el ID. Compruebe por separado estado y errores. Consulte [carga y estado](import-and-export.md#cargar-un-documento-y-consultar-su-estado).

## 6. Recuperar y entregar datos y archivos

Acuerde si la integración recibe un webhook de exportación con datos o una notificación separada de estado finalizado con ID: el contrato y el momento son distintos. Cree un receptor, recupere datos y archivos según corresponda, asígnelos al destino y registre cada resultado por ID. Consulte [webhook y recuperación](import-and-export.md#exportación-recibir-una-notificación-y-obtener-un-documento).

## 7. Probar, programar y monitorizar

Pruebe notificaciones normales y duplicadas, falta de acceso, CSV inválidos, actualizaciones y fallos de destino. Compare origen, DocBits y destino; registre identificadores, errores y recuperación sin secretos. Acuerde horarios, responsables de alertas, conciliación, reintentos seguros y recuperación antes de producción. Consulte [conciliación](import-and-export.md#consultar-y-conciliar) y [solución de problemas](import-and-export.md#solución-de-problemas).
