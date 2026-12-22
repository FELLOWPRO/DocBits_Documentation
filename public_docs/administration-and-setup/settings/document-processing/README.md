# Procesamiento de documentos

Los ajustes de **Procesamiento de documentos** determinan cómo DocBits lee, clasifica, enriquece, valida y exporta documentos, y durante cuánto tiempo los conserva. Los encontrará en **Ajustes**, en el grupo **Procesamiento de documentos**.

La mayoría de las áreas cambian el comportamiento para **cada documento nuevo** de la organización. Compruebe un cambio primero con un documento de prueba y cambie una sola área cada vez para poder saber qué cambio tuvo qué efecto.

| Área | Para qué sirve | Cuándo cambiarla |
| --- | --- | --- |
| [Tipos de documentos](../global-settings/document-types/README.md) | Campos, tablas y opciones por tipo de documento. | Cuando un tipo de documento necesita otros campos o comportamiento. |
| [Importar](import/README.md) | Importación automática por FTP/SFTP y correo electrónico. | Cuando los documentos deben llegar automáticamente. |
| [Configuración de OCR](ocr-settings.md) | Cómo se lee el texto de los documentos. | Cuando falta texto o se lee de forma incorrecta. |
| [Clasificación y extracción](classification-and-extraction/README.md) | Cómo se reconoce el tipo de documento y se extraen los valores. | Cuando los documentos se asignan al tipo equivocado o faltan valores. |
| [Búsqueda de datos maestros](master-data-lookup.md) | Compara los valores extraídos con sus datos maestros. | Cuando los valores deben completarse o comprobarse con datos de referencia. |
| [Listas de valores](list-of-values.md) | Listas de valores permitidos para los campos. | Cuando un campo solo debe aceptar valores definidos. |
| [Gestión de reglas](rule-manager/README.md) | Reglas para resolver diferencias entre los datos de la factura y del pedido. | Cuando la correspondencia con el pedido o la exportación necesitan reglas de resolución propias. |
| [Árboles de decisión](decision-trees/README.md) | Enrutamiento y decisiones basados en reglas. | Cuando los documentos deben enrutarse o valorarse según condiciones. |
| [Documentos electrónicos](e-documents/README.md) | Validación de facturas electrónicas (por ejemplo, XRechnung, ZUGFeRD). | Cuando las facturas electrónicas entrantes deben comprobarse con las normas. |
| [Cálculo de fecha de vencimiento](due-date-calculation.md) | Cómo se derivan las fechas de vencimiento y de descuento de las condiciones de pago. | Cuando las fechas de vencimiento difieren de sus condiciones de pago. |
| [Exportar](export/README.md) | Adónde y cómo se exportan los documentos procesados. | Cuando los documentos deben salir de DocBits de otra forma. |
| [Módulo](module/README.md) | Interruptores de los módulos opcionales, por ejemplo pedidos y finanzas. | Cuando un módulo debe activarse o desactivarse. |
| [Caducidad de documentos](documents-expiry.md) | Durante cuánto tiempo se conservan los documentos antes de eliminarse. | Cuando cambian las reglas de conservación. |

## Por dónde empezar cuando algo falla

| Qué quiere comprobar | Guía |
| --- | --- |
| Falta texto o se lee de forma incorrecta | [Configuración de OCR](ocr-settings.md) |
| Un valor debe compararse con datos de referencia | [Búsqueda de datos maestros](master-data-lookup.md) o [Listas de valores](list-of-values.md) |
| Una fecha de vencimiento es inesperada | [Cálculo de fecha de vencimiento](due-date-calculation.md) |
| Un documento debe salir de DocBits | [Exportar](export/README.md) |
| Una regla debe enrutar o cambiar un documento | [Árboles de decisión](decision-trees/README.md) |
