---
description: Consulte, busque, importe y mantenga los datos maestros que DocBits usa para validar documentos, y controle durante cuánto tiempo se conservan los pedidos de compra cerrados.
---

# Búsqueda de datos maestros

La **Búsqueda de datos maestros** (entrada de la barra lateral; en el producto aparece como **Lookup Master Data**) es el lugar donde ve y mantiene los datos de referencia con los que DocBits compara los valores extraídos de los documentos: proveedores, pedidos de compra, recepciones de mercancías y sus propias listas. Unos datos maestros precisos hacen fiables el PO matching, la validación de proveedores y el autocompletado de campos. Ábrala desde **Ajustes → Procesamiento de documentos → Búsqueda de datos maestros** (grupo **Procesamiento de documentos** de la barra lateral). La página solo está disponible para administradores.

<figure><img src="../../../.gitbook/assets/master-data-overview-20261207-es.png" alt="Página Búsqueda de datos maestros con los grupos BOD Datos de entrada, Datos de la API ERP, Importado y Datos maestros de DocBits a la izquierda y la tabla Proveedor con búsqueda, Acciones y paginación a la derecha"><figcaption><p>La página <strong>Búsqueda de datos maestros</strong>: los cuatro grupos de datos a la izquierda (<strong>BOD Datos de entrada</strong> desplegado) y la tabla seleccionada a la derecha.</p></figcaption></figure>

Páginas relacionadas del mismo menú: [Listas de valores](list-of-values.md) y [Gestión de reglas](rule-manager/README.md).

## Fuentes de datos

El panel izquierdo agrupa sus datos maestros en cuatro categorías. Cada grupo contiene una tabla por tipo de dato maestro.

| Fuente | Qué contiene | Qué puede hacer |
|--------|--------------|-----------------|
| **BOD Datos de entrada** | Datos recibidos de su ERP como mensajes BOD: Supplier, Supplier Accounts, Purchase Order, Purchase Order Header, Purchase_order_address, Receive Delivery y Receive Delivery Lines. | Consultar y buscar. El contenido lo rellena la importación de BOD; véase [Importación de datos maestros](../../../infor-integration-and-configuration/importing-customer-master-data/README.md). |
| **Datos de la API ERP** | Datos de sus propios endpoints de API ([Datos maestros personalizados](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)). | El icono de engranaje solo aparece cuando el módulo **Custom Master Data** está activo (**Ajustes → Procesamiento de documentos → Módulo → Document Integration**). Abre el diálogo **Datos maestros personalizados** con **Crear plantilla** y **Crear punto final**. |
| **Importado** | Tablas que usted mismo carga como archivos CSV. | Haga clic en **+** para abrir el diálogo **Cargar CSV** (véase más abajo). |
| **Datos maestros de DocBits** | Datos maestros mantenidos dentro de DocBits, por ejemplo Supplier_item_number_mapping_2 y Customer_item_alias. | Consultar y buscar. |

## Tabla de datos

Al seleccionar una tabla, esta se abre a la derecha. Las pestañas se pueden cerrar y reordenar arrastrando.

* **Búsqueda por columna** y **Buscar Cadena**: elija una columna (la lista contiene todas las columnas de la tabla) e introduzca el texto que desea buscar. Úselo para encontrar los nombres exactos de las columnas de una tabla.
* **Encabezados de columna**: ordene con las flechas; el menú de la columna ofrece más opciones.
* **Paginación**: controles de primera, anterior, siguiente y última página.
* **Acciones**: menú con cuatro entradas:
  * **Descargar como CSV**: exporta la tabla.
  * **Actualizar alias**: elija una tabla (**Select Table**) e introduzca un **Alias**, un nombre para mostrar, para que los usuarios reconozcan la tabla.
  * **Ocultar columnas vacías**: oculta las columnas que no contienen valores, lo que facilita la lectura de las tablas anchas.
  * **Actualizar la etiqueta de la columna personalizada**: da un encabezado significativo a las columnas genéricas (por ejemplo, Custom Field 1 / `custom_field_1`). Solo cambia la etiqueta mostrada, no los datos.

<figure><img src="../../../.gitbook/assets/master-data-actions-menu-20261207-es.png" alt="Menú Acciones de una tabla de datos maestros con Descargar como CSV, Actualizar alias, Ocultar columnas vacías y Actualizar la etiqueta de la columna personalizada"><figcaption><p>El menú <strong>Acciones</strong> de una tabla.</p></figcaption></figure>

## Cargar un archivo CSV

Use **+** junto a **Importado** para cargar su propia tabla.

<figure><img src="../../../.gitbook/assets/master-data-upload-csv-20261207-es.png" alt="Diálogo Cargar CSV con Tipo de datos, Archivo, Delimitador, Sobre el conflicto, Sustituir todo y Generar ID automáticamente"><figcaption><p>El diálogo <strong>Cargar CSV</strong> con sus valores predeterminados: delimitador <code>;</code> y <strong>Sobre el conflicto</strong> REPLACE.</p></figcaption></figure>

| Campo | Significado | Valor predeterminado |
|-------|-------------|----------------------|
| **Tipo de datos** | La tabla en la que se cargan los datos. | – |
| **Archivo** | El archivo CSV que se va a cargar. | – |
| **Delimitador** | Carácter que separa las columnas del archivo (`;` o `,`). Elija el que use su archivo; de lo contrario, las columnas no se separan correctamente. | `;` |
| **Sobre el conflicto** | Qué ocurre cuando ya existe una fila con el mismo ID. **REPLACE** sobrescribe la fila existente; **IGNORE** conserva la fila existente y solo añade las nuevas. | REPLACE |
| **Sustituir todo** | Elimina los datos existentes de la tabla antes de la carga, de modo que después la tabla contenga exactamente el contenido del archivo. Úselo solo para actualizaciones completas; los datos antiguos no se pueden restaurar. | Desactivado |
| **Generar ID automáticamente** | Permite que DocBits cree los ID de fila en lugar de leerlos del archivo. | Desactivado |

## Configuración

Haga clic en **Ajustes** (icono de engranaje) en la parte inferior izquierda del panel de fuentes de datos. No hay botón de guardar: cada cambio se guarda de inmediato.

<figure><img src="../../../.gitbook/assets/master-data-settings-20261207-es.png" alt="Pestaña Ajustes con el interruptor de Proveedor BOD y el Asistente para la eliminación de órdenes de compra con la lista Eliminar orden de compra después abierta"><figcaption><p>La pestaña <strong>Ajustes</strong> con la lista <strong>Eliminar orden de compra después</strong> abierta. No se ha seleccionado nada.</p></figcaption></figure>

### BOD de proveedor

**Permitir la sincronización de varias cuentas de proveedores**: controla qué ocurre cuando un BOD de proveedor contiene varios elementos `<FinancialParty>` (normalmente porque el proveedor tiene varios IBAN o cuentas bancarias).

* **Activado**: se guardan todas las entradas `<FinancialParty>`, de modo que se pueden almacenar varios atributos financieros para el proveedor.
* **Desactivado** (predeterminado): solo se guarda el último elemento `<FinancialParty>`; los anteriores (por ejemplo, IBAN adicionales) se ignoran.

El ajuste se aplica a los BOD importados después del cambio. Actívelo solo si valida con varias cuentas bancarias por proveedor.

### Asistente de eliminación de órdenes de compra

**Eliminar orden de compra después**: mantiene reducidos sus datos de pedidos de compra eliminando automáticamente los pedidos cerrados antiguos.

* **Opciones**: 3 meses, 6 meses, 1, 2, 3, 4 o 5 años (en algunas versiones los dos primeros se muestran como 90D y 180D).
* **Valor predeterminado**: 6 meses. También se aplica a las organizaciones que nunca cambiaron el ajuste.
* **Qué se elimina**: los pedidos de compra (y sus líneas) con estado *cerrado*, una vez que el último cambio del pedido es anterior al período seleccionado. Los pedidos abiertos nunca se eliminan.
* **Cuándo**: la comprobación se ejecuta automáticamente cada 12 horas.
* **Efecto**: la eliminación es permanente; los pedidos eliminados no se pueden restaurar y ya no están disponibles para el PO matching.

{% hint style="warning" %}
Elija un período más largo que el plazo en el que todavía pueden llegar facturas de un pedido. Si una factura llega después de que se haya eliminado su pedido cerrado, DocBits no puede asignarla al pedido.
{% endhint %}

## Tutoriales en vídeo

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/es.mp4" %}
Fuentes de datos maestros, listas de valores y ajustes de datos maestros en DocBits
{% endembed %}

{% embed url="https://youtu.be/hn_bkeUMxJg" %}
Videotutorial de la Búsqueda de datos maestros
{% endembed %}
