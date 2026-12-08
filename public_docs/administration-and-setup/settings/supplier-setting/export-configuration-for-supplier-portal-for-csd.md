# Portal de proveedores e Infor CSD

La [integración de facturas con Infor CSD](../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md) utiliza proveedores existentes. Importar sus datos a DocBits y enviar una factura no equivale a crear o modificar su registro en el ERP desde el portal.

## Alcance de la plantilla estándar

La [plantilla M3](export-configuration-for-supplier-portal-for-m3.md) utiliza programas MI como `CRS620MI` y operaciones de M3. No constituye una configuración lista para crear o actualizar proveedores en CSD. Cambiar una URL o reutilizar un mapping de facturas no sustituye la interfaz de proveedores.

## Definir la escritura en el ERP

Documente y apruebe:

1. Compañía de destino, transporte y operaciones admitidas de creación/actualización.
2. Estado de aprobación del portal que dispara la escritura y tratamiento de cambios posteriores.
3. Mapping de identificadores, nombre, direcciones, contactos, impuestos y pagos requeridos.
4. Sistema que asigna el identificador, reglas de duplicados y distinción entre crear y actualizar.
5. Respuesta del ERP, almacenamiento del identificador y conciliación con la importación habitual.
6. Errores, responsable de resolverlos y efecto de un fallo sobre la aprobación.

Pruebe la creación, una modificación posterior y un rechazo en un entorno no productivo. Compare el registro del ERP y el proveedor de DocBits. Hasta acordar y validar esta interfaz, mantenga el proveedor en el ERP e impórtelo a DocBits.
