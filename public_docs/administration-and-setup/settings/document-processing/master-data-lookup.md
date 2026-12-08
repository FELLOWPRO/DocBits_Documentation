---
description: Consulte, busque, importe y mantenga los datos maestros que DocBits usa para validar documentos, y controle durante cuánto tiempo se conservan los pedidos de compra cerrados.
---

# Búsqueda de datos maestros

La **Búsqueda de datos maestros** (entrada de la barra lateral; en el producto aparece como **Lookup Master Data**) es el lugar donde ve y mantiene los datos de referencia con los que DocBits compara los valores extraídos de los documentos: proveedores, pedidos de compra, recepciones de mercancías y sus propias listas. Unos datos maestros precisos hacen fiables el PO matching, la validación de proveedores y el autocompletado de campos. Ábrala desde **Ajustes → Procesamiento de documentos → Búsqueda de datos maestros** (grupo **Procesamiento de documentos** de la barra lateral). La página solo está disponible para administradores.

<figure><img src="../../../.gitbook/assets/site-extra-master-data-overview-es.png" alt="Fuentes y tabla de datos maestros con los valores ocultos. Address y Custom Field son nombres de columnas de la fuente."><figcaption><p>Fuentes y tabla de datos maestros con los valores ocultos. Address y Custom Field son nombres de columnas de la fuente.</p></figcaption></figure>

Páginas relacionadas del mismo menú: [Listas de valores](list-of-values.md) y [Gestión de reglas](rule-manager/README.md).

## Fuentes de datos

El panel izquierdo agrupa sus datos maestros en cuatro categorías. Cada grupo contiene una tabla por tipo de dato maestro.

| Fuente | Qué contiene | Qué puede hacer |
|--------|--------------|-----------------|
| **BOD Input data** | Datos recibidos de su ERP como mensajes BOD: Supplier, Supplier Accounts, Purchase Order, Purchase Order Header, Purchase_order_address, Receive Delivery y Receive Delivery Lines. | Consultar y buscar. El contenido lo rellena la importación de BOD; véase [Importación de datos maestros](../../../infor-integration-and-configuration/importing-customer-master-data/README.md). |
| **ERP API Data** | Datos de sus propios endpoints de API ([Datos maestros personalizados](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)). | El icono de engranaje solo aparece cuando el módulo **Custom Master Data** está activo (**Ajustes → Procesamiento de documentos → Módulo → Document Integration**). Abre el diálogo **Custom Master Data** con **Create Template** y **Create Endpoint**. |
| **Imported** | Tablas que usted mismo carga como archivos CSV. | Haga clic en **+** para abrir el diálogo **Upload CSV** (véase más abajo). |
| **DocBits Master Data** | Datos maestros mantenidos dentro de DocBits, por ejemplo Supplier_item_number_mapping_2 y Customer_item_alias. | Consultar y buscar. |

## Tabla de datos

Al seleccionar una tabla, esta se abre a la derecha. Las pestañas se pueden cerrar y reordenar arrastrando.

* **Search by column** y **Search String**: elija una columna (la lista contiene todas las columnas de la tabla) e introduzca el texto que desea buscar. Úselo para encontrar los nombres exactos de las columnas de una tabla.
* **Encabezados de columna**: ordene con las flechas; el menú de la columna ofrece más opciones.
* **Paginación**: controles de primera, anterior, siguiente y última página.
* **Actions**: menú con cuatro entradas:
  * **Download as CSV**: exporta la tabla.
  * **Update alias**: elija una tabla (**Select Table**) e introduzca un **Alias**, un nombre para mostrar, para que los usuarios reconozcan la tabla.
  * **Hide Empty Columns**: oculta las columnas que no contienen valores, lo que facilita la lectura de las tablas anchas.
  * **Update custom column label**: da un encabezado significativo a las columnas genéricas (por ejemplo, Custom Field 1 / `custom_field_1`). Solo cambia la etiqueta mostrada, no los datos.

## Cargar un archivo CSV

Use **+** junto a **Imported** para cargar su propia tabla.

| Campo | Significado | Valor predeterminado |
|-------|-------------|----------------------|
| **Data Type** | La tabla en la que se cargan los datos. | – |
| **File** | El archivo CSV que se va a cargar. | – |
| **Delimiter** | Carácter que separa las columnas del archivo (`;` o `,`). Elija el que use su archivo; de lo contrario, las columnas no se separan correctamente. | `;` |
| **On Conflict** | Qué ocurre cuando ya existe una fila con el mismo ID. **REPLACE** sobrescribe la fila existente; **IGNORE** conserva la fila existente y solo añade las nuevas. | REPLACE |
| **Replace All** | Elimina los datos existentes de la tabla antes de la carga, de modo que después la tabla contenga exactamente el contenido del archivo. Úselo solo para actualizaciones completas; los datos antiguos no se pueden restaurar. | Desactivado |
| **Auto Generate Id** | Permite que DocBits cree los ID de fila en lugar de leerlos del archivo. | Desactivado |

## Configuración

Haga clic en **Settings** (icono de engranaje) en la parte inferior izquierda del panel de fuentes de datos. No hay botón de guardar: cada cambio se guarda de inmediato.

<figure><img src="../../../.gitbook/assets/site-extra-master-data-settings-es.png" alt="Configuración de sincronización de proveedores y de conservación de pedidos de compra."><figcaption><p>Configuración de sincronización de proveedores y de conservación de pedidos de compra.</p></figcaption></figure>

### BOD de proveedor

**Permitir sincronización de cuentas de múltiples proveedores**: controla qué ocurre cuando un BOD de proveedor contiene varios elementos `<FinancialParty>` (normalmente porque el proveedor tiene varios IBAN o cuentas bancarias).

* **Activado**: se guardan todas las entradas `<FinancialParty>`, de modo que se pueden almacenar varios atributos financieros para el proveedor.
* **Desactivado** (predeterminado): solo se guarda el último elemento `<FinancialParty>`; los anteriores (por ejemplo, IBAN adicionales) se ignoran.

El ajuste se aplica a los BOD importados después del cambio. Actívelo solo si valida con varias cuentas bancarias por proveedor.

### Asistente de eliminación de órdenes de compra

**Delete Purchase Order After**: mantiene reducidos sus datos de pedidos de compra eliminando automáticamente los pedidos cerrados antiguos.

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
