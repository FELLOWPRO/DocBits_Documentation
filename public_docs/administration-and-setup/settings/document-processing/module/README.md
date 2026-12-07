# Módulo

<figure><img src="../../../../.gitbook/assets/site-extra-modules-order-finance-es.png" alt="Módulos de pedidos y finanzas en su estado de configuración existente."><figcaption><p>Módulos de pedidos y finanzas en su estado de configuración existente.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/site-extra-modules-document-integration-es.png" alt="Módulos de integración de documentos: scripts, escaneo, extracción de códigos de barras y datos maestros personalizados."><figcaption><p>Módulos de integración de documentos: scripts, escaneo, extracción de códigos de barras y datos maestros personalizados.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/module-dashboards-card-en-20261109.png" alt="La tarjeta Dashboards de Settings → Document Processing → Module → Dashboards &amp; Analytics: los interruptores Advance Shipment Dashboard, Invoice Dashboard con su Invoice Date Limit, Fact Sheet PDF, Invoice Document, Full text search, Analytics dashboard, Change log y Touchless Intelligence y, debajo del último interruptor, los cuatro campos del informe Touchless."><figcaption><p>La tarjeta Dashboards con los interruptores y los campos del informe Touchless.</p></figcaption></figure>

Los módulos son funciones opcionales que usted activa o desactiva para su organización. Activar un módulo hace que su función esté disponible para los usuarios; algunos módulos necesitan además una configuración adicional o una suscripción adicional, como se indica más abajo.

Ábralos en **Settings → Document Processing → Module** (grupo **Document Processing** de la barra lateral). Los módulos se reparten en tres páginas: **Order & Finance**, **Dashboards & Analytics** y **Document Integration**. Cuando un módulo tiene su propia guía, se enlaza en las tablas.

## Orden de compra

Ajustes de PO Matching y validación.

| Ajuste | Descripción |
|---------|-------------|
| **Auto Export if PO matched 100%** | Exporta automáticamente el documento cuando el PO matching alcanza el 100 %. Consulte [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md). |
| **PO Dashboard** | Activa el panel de pedidos de compra (Purchase Order). Incluye un campo **PO Date Limit** para restringir los datos de pedidos por fecha. |
| **PO Shipment Order** | Activa el procesamiento de órdenes de envío vinculadas a pedidos de compra. Consulte [PO Shipment Order](po-shipment-order-setting.md). |
| **Shipment Order Dashboard** | Activa un panel específico para órdenes de envío. |

## Contabilización automática

| Ajuste | Descripción |
|---------|-------------|
| **Auto Accounting** | Activa la contabilización automática de documentos. Seleccione el tipo de ERP (por ejemplo, Infor ERP / SAP o M3). |

## Paneles

| Ajuste | Descripción |
|---------|-------------|
| **Advance Shipment Dashboard** | Panel para supervisar actividades de envío avanzadas. |
| **Invoice Dashboard** | Panel para la supervisión y el análisis de facturas. Con el interruptor activado, **Invoice Date Limit** limita las facturas que carga el panel a las de esa fecha en adelante. |
| **Full Text Search** | Activa la búsqueda de texto completo en los documentos. Consulte [Fulltext Search](fulltext-search.md). |
| **Analytics Dashboard** | Activa el panel de resumen analítico y su informe Touchless Intelligence. |
| **Change log** | Activa el Change Log. |
| **Touchless Intelligence** | Activa el informe Touchless Intelligence. Los valores de objetivo y de coste del informe se establecen en los campos situados debajo del interruptor. |

### Ajustes del informe Touchless

El informe Touchless muestra cuántos documentos pasaron sin intervención de procesamiento y cuánto cuesta una intervención. Necesita dos grupos de valores: el objetivo con el que se mide y la vista de costes. Ambos son ajustes de la organización.

Los cuatro campos situados debajo del interruptor **Touchless Intelligence** se muestran mientras **Analytics dashboard** está activado. Deje un campo vacío para usar el valor predeterminado que muestra su marcador de posición: 70 %, 6 min, 40 por hora, EUR. DocBits guarda un campo en cuanto sale de él y no guarda un valor que no pueda utilizar.

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="El interruptor Touchless Intelligence de la tarjeta Dashboards con la indicación «Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)» y los campos Touchless target (pure rate) con un signo de porcentaje, Minutes per AP intervention con el sufijo min, Cost per AP hour y Currency (ISO code)."><figcaption><p>Los campos del informe Touchless aparecen debajo del interruptor Touchless Intelligence.</p></figcaption></figure>

| Ajuste | Valor predeterminado | Qué controla |
|---------|---------|------------------|
| **Touchless target (pure rate)** | 70 % | La proporción de documentos que deben pasar sin intervención de procesamiento. El informe la utiliza como marca de objetivo en el gráfico de la tasa. |
| **Minutes per AP intervention** | 6 min | El tiempo que necesita un empleado de AP para corregir y liberar un documento. |
| **Cost per AP hour** | 40 | El coste de una hora de trabajo de AP, en la moneda indicada a continuación. |
| **Currency (ISO code)** | EUR | La moneda de la vista de costes, como código ISO 4217 de tres letras, por ejemplo `EUR`, `CHF` o `USD`. DocBits guarda el código en mayúsculas y rechaza un valor que no sea un código de moneda. |

El informe y su cálculo se describen en la [guía de Touchless Intelligence](../../../analytics-dashboard/touchless-intelligence/README.md).

## Acceso a la base de datos

| Ajuste | Descripción |
|---------|-------------|
| **DB Access** | Activa el acceso directo a la base de datos para la organización. Consulte [Acceso directo a la base de datos](how-to-create-database-access-for-a-specific-organization-user/README.md). |

## Panel de IA

Estos interruptores están agrupados en la sección **AI Dashboard** de la página **Settings → Document Processing → Module → Dashboards & Analytics**. **AI Document Warehouse** requiere una suscripción a Clickhouse; **Clickhouse Direct Access** y **Supplier Statistics** solo aparecen después de activar **AI Document Warehouse**.

| Ajuste | Descripción |
|---------|-------------|
| **AI Document Warehouse** | Análisis del almacén de documentos basado en IA. |
| **Clickhouse Direct Access** | Activa el acceso directo a la base de datos Clickhouse. |
| **Supplier Statistics** | Activa las estadísticas e informes a nivel de proveedor. Consulte la guía de usuario de [Supplier Statistics](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md). |

## Envío y proveedor

| Ajuste | Descripción |
|---------|-------------|
| **Supplier Portal** | Activa el portal de proveedores para la colaboración con proveedores. |

## Tipo de documento

| Ajuste | Descripción |
|---------|-------------|
| **Workflow Builder** | Cree y personalice flujos de trabajo de procesamiento de documentos. |
| **Annotation Mode** | Permite a los usuarios anotar documentos en la vista de validación. Consulte [Annotation Mode](annotation-mode.md). |
| **Show Report** | Activa la generación de informes para documentos. |
| **Inbound Emails** | Activa la gestión de correos electrónicos entrantes por tipo de documento. Consulte [Inbound Emails](inbound-emails.md). |
| **Models & Labels** | Gestione modelos de IA y etiquetas para el reconocimiento de documentos. |
| **Document Script** | Activa los scripts personalizados para el procesamiento de documentos. |
| **Document Scan** | Activa la funcionalidad de escaneo de documentos. Consulte [Doc Scan](doc-scan.md). |
| **Bar-Code/QR Code Extraction** | Extrae datos de códigos de barras y códigos QR de los documentos. Seleccione los tipos de código admitidos. Consulte [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md). |
| **Custom Master Data** | Activa los campos de datos maestros personalizados. |
| **Tasks & Notifications** | Activa la gestión de tareas y las funciones de notificación. Incluye el interruptor **Dashboard Tasks Count**. Consulte [Tasks & Notifications](tasks-and-notifications.md). |
| **DocBits Operator** | Activa la función de automatización del navegador DocBits Operator. |
| **DocNet** | Activa la red de documentos DocNet. |
| **IDM ACL Updater** | Actualiza las listas de control de acceso de Infor Document Management. Cargue un archivo ION-Mapping y configure las asignaciones de Infor-Doctype a ACL. Consulte [IDM ACL Updater](idm-acl-updater.md). |
| **Barcode Assignment** | Activa la asignación de códigos de barras a documentos. Consulte [Barcode Assignment](barcode-assignment.md). |
| **Set Negative Sign For Credit Notes** | Aplica automáticamente signos negativos a los importes de las notas de crédito. Consulte [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |

## Flujo de conexión BOD

| Ajuste | Descripción |
|---------|-------------|
| **BOD Connection Stream** | Activa la integración BOD (Business Object Document). Muestra el **Stream Name** utilizado para la conexión. |

## Análisis

| Ajuste | Descripción |
|---------|-------------|
| **Use PostgreSQL for Quality Analytics** | Alterna entre Prometheus (en tiempo real, se reinicia con cada despliegue) y PostgreSQL (persistente durante 90 días, análisis de tendencias, campos con peor rendimiento). |

## Integración fiscal de Vertex

| Ajuste | Descripción |
|---------|-------------|
| **Vertex Tax Integration** | Activa el cálculo de impuestos de Vertex. Configure **Base URL**, **Client ID** y **Client Secret**. Utilice **Test Connection** para verificarlo. |

## Tutorial en vídeo: Configuración y Módulos

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/es.mp4" %}
Descripción general de la configuración y Módulos en DocBits
{% endembed %}

El vídeo muestra los cinco grupos de la Descripción general de la configuración, la búsqueda y los accesos rápidos, y lo que controlan las tres páginas de Módulos.
