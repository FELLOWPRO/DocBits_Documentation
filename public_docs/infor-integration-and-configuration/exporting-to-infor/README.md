# Exportación a Infor

DocBits integra datos con Infor M3, LN y CSD. Elija el ERP y la dirección del intercambio antes de configurar la conexión.

| ERP | Facturas | Proveedores |
| --- | --- | --- |
| M3 | API de M3 o flujo ION/BOD aprobado. | La [plantilla del portal para M3](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-m3.md) utiliza programas MI de M3. |
| [Infor LN](ln/README.md) | API de facturas de LN o flujo ION/BOD aprobado. | Importar proveedores existentes; acordar por separado la escritura desde el portal. |
| [Infor CSD](csd/README.md) | Flujo ION/BOD con transformación y receptor acordados. | Importar vendors existentes; acordar por separado la escritura desde el portal. |

**ERP → DocBits** importa proveedores, pedidos y, cuando se requiera, recepciones para identificar y cotejar. **DocBits → ERP** envía facturas para proveedores existentes. **Portal → ERP** crea o modifica datos maestros y necesita su propia interfaz.

IDM almacena documentos e ION transporta mensajes. Ninguno demuestra por sí solo la aceptación de una factura en el ERP. Utilice la [lista de verificación de LN y CSD](integration-checklist.md).
