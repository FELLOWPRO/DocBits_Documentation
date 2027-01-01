# Configuración

[Configuración y aceptación](../../practice/implementation.md) · [Pruebas de Automatización de Facturas con DocBits](../../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md)

[Infor LN](../../practice/erp-ln.md) · [Infor M3](../../practice/erp-m3.md) · [Infor CSD](../../practice/erp-csd.md) · [SAP](../../practice/erp-sap.md)

Revise las importaciones y exportaciones pendientes a diario. Agrupe los errores por origen y regla cada semana. Revise permisos de grupo y delegaciones cada mes. Registre organización, valor anterior y efecto previsto de cada cambio.

[¿Qué quiere hacer en DocBits?](../../practice/README.md) · [Asistente de configuración](settings-assistant/README.md) · [50 casos prácticos por tarea](../../practice/50-cases.md)

¿Necesita ayuda con una opción? Pregunte al [Settings Assistant](settings-assistant/README.md).

## Videotutorial: vista general de Configuración y módulos

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/es.mp4" %}
Vista general de Configuración y módulos en DocBits
{% endembed %}

El vídeo muestra los cinco grupos de la vista general de Configuración, la búsqueda y los accesos rápidos, y qué controlan las tres páginas de módulos.

<figure><img src="../../.gitbook/assets/site-extra-settings-overview-es.png" alt="Vista general de Settings con los cinco grupos, el campo de búsqueda y los Quick Links"><figcaption><p>La vista general de Settings con sus cinco grupos y los Quick Links.</p></figcaption></figure>

**Settings** es el lugar donde los administradores configuran DocBits para su organización: quién puede trabajar en él, cómo se importan, procesan y exportan los documentos, qué mensajes se envían y cómo se conecta DocBits con otros sistemas. Settings está pensado para administradores. Un cambio afecta a los documentos en producción y a otros usuarios en cuanto se guarda, así que pruebe las configuraciones nuevas primero en una organización de prueba.

## ¿Por dónde empiezo?

| Quiero... | Abrir Settings → | Página |
|---|---|---|
| Cambiar el nombre de la empresa, la dirección o los identificadores legales | Organization & Access → Company Information | [Company Information](global-settings/company-information/README.md) |
| Añadir un usuario o cambiar un rol | Organization & Access → Users | [Users](global-settings/groups-users-and-permissions/users/README.md) |
| Limitar quién ve qué documentos | Organization & Access → Groups and Permissions | [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md) |
| Dar a la aplicación los colores de mi empresa | Organization & Access → Appearance | [Appearance](appearance.md) |
| Configurar un nuevo tipo de documento (campos, tablas, scripts) | Document Processing → Document Types | [Document Types](global-settings/document-types/README.md) |
| Recibir documentos por correo, FTP o carga de archivos | Document Processing → Import | [Import](document-processing/import/README.md) |
| Enviar los documentos procesados al ERP | Document Processing → Export | [Export](document-processing/export/README.md) |
| Obtener una clave de API o configurar el inicio de sesión único | System & Administration → Integration & SSO | [Integration](global-settings/integration/README.md) |
| Conectar Infor ION o Vertex Tax | Sistema y administración → Integraciones con terceros | [Integraciones con terceros](third-party-integrations.md) |
| Cambiar quién recibe las alertas por correo | Communication & Notifications → Email Notification | [Email Notification](global-settings/email-notification/README.md) |

Use el campo de búsqueda situado en la parte superior de la vista general de Settings para encontrar cualquier página por su nombre; los Quick Links saltan a las páginas más utilizadas.

## Los cinco grupos

El menú izquierdo y la vista general agrupan las páginas según su finalidad. Algunas páginas tienen subpáginas; por ejemplo, Document Types contiene Classification and Extraction y OCR Settings.

## 1. Organización y acceso

Gestione el perfil de su empresa y controle quién puede acceder a qué.

* **Company Information**: nombre de la empresa, dirección, NIF y otros identificadores legales. Consulte [Company Information](global-settings/company-information/README.md).
* **Users**: añada, edite o desactive cuentas de usuario y asigne roles (Admin, System Admin). Consulte [Users](global-settings/groups-users-and-permissions/users/README.md).
* **Sub-Organizations**: cree y gestione suborganizaciones para configuraciones con varias sociedades. Consulte [Sub-Organizations](global-settings/groups-users-and-permissions/sub-organizations/README.md).
* **Groups and Permissions**: defina grupos de usuarios y configure permisos detallados para cada grupo. Consulte [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md).
* **Subscription Plan**: su plan, las aplicaciones que incluye y su uso. Consulte [Subscription Plan](global-settings/subscription-plan/README.md).
* **Infrastructure**: los componentes de DocBits y la región en la que se ejecuta su organización. Consulte [Infrastructure](infrastructure.md).
* **Appearance**: los colores, el radio de esquina, la densidad y la fuente de la organización; toda la aplicación sigue este tema en modo claro y oscuro. Consulte [Appearance](appearance.md).

## 2. Procesamiento de documentos

Configure cómo se importan, procesan y exportan los documentos.

* **Documents Expiry**: defina reglas de eliminación automática de documentos (por ejemplo, eliminar tras 48 horas o 1 semana). Consulte [Documents Expiry](document-processing/documents-expiry.md).
* **Document Types**: defina y configure los tipos de documento que procesa DocBits (Invoices, Orders, Delivery Notes, etc.), incluidos campos, columnas de tabla y scripts. Consulte [Document Types](global-settings/document-types/README.md).
  * **Classification and Extraction**: separación de documentos, formato de importes, métodos de extracción de tablas, reglas de clasificación y modelos de IA. Consulte [Classification and Extraction](document-processing/classification-and-extraction/README.md).
  * **OCR Settings**: umbrales de calidad del OCR, uso de E-Text, versión de AI OCR y comportamiento de la extracción de tablas. Consulte [OCR Settings](document-processing/ocr-settings.md).
* **Import**: cómo entran los documentos en DocBits, por correo (IMAP/Office 365), FTP o carga de archivos, incluidos los tipos de archivo y los límites de páginas. Consulte [Import](document-processing/import/README.md).
* **Lookup Master Data**: cómo se validan los datos extraídos con los datos maestros de su ERP (por ejemplo, cuentas de proveedor y pedidos). Consulte [Master Data Lookup](document-processing/master-data-lookup.md).
  * **List of Values**: listas de valores predefinidas para menús desplegables y la validación de datos. Consulte [List of Values](document-processing/list-of-values.md).
  * **Rule Management**: reglas de resolución de conflictos para la conciliación de facturas con pedidos, incluidas tolerancias y flujos de aprobación. Consulte [Rule Manager](document-processing/rule-manager/README.md).
* **E-Documents**: reglas de validación, enrutamiento de notificaciones y asignación de códigos de impuesto para facturas electrónicas. Consulte [E-Documents](document-processing/e-documents/README.md).
* **Export**: cómo y adónde se envían los documentos procesados, mediante Webhook, SFTP, SMB o las integraciones con Infor (IDM, ION, M3). Aquí se configuran los destinos Infor ERP / SAP. Consulte [Export](document-processing/export/README.md).
* **Due Date Calculation**: cómo se calculan los vencimientos de las facturas y de los descuentos. Consulte [Due Date Calculation](document-processing/due-date-calculation.md).
* **Module**: active o desactive funciones opcionales como PO Dashboard, Auto Accounting, Supplier Portal, Workflow Builder y QR-Code Extraction. Consulte [Module](document-processing/module/README.md).
* **Decision Trees**: lógica de decisión basada en reglas creada con un diseñador visual, con varias políticas (Unique, First, Priority, Collect y otras). Consulte [Decision Trees](document-processing/decision-trees/README.md).

## 3. Comunicación y notificaciones

Controle cómo se comunica DocBits con los usuarios.

* **Email Notification**: alertas por correo para eventos de procesamiento de documentos y cambios de estado. Consulte [Email Notification](global-settings/email-notification/README.md).
* **Email Templates**: plantillas de correo reutilizables para notificaciones, organizadas por tipo de documento. Consulte [E-Mail templates](global-settings/e-mail-templates.md).

## 4. Sistema y administración

Gestione integraciones, supervise la actividad del sistema y mantenga la seguridad.

* **Integration & SSO**: claves de API para integraciones externas e inicio de sesión único con proveedores de identidad. Consulte [Integration](global-settings/integration/README.md).
* **[Integraciones con terceros](third-party-integrations.md)** – Configure Infor ION y Vertex Tax y elija qué datos de Infor puede consultar DocBits.
* **Watchdog**: importación automática de documentos desde directorios locales. Consulte [Watchdog](../setup/watchdog/README.md).
* **Dashboard**: comportamiento del panel, como filtros, ajustes de exportación, permisos de acciones y visualización de estados. Consulte [Dashboard](global-settings/dashboard/README.md).
* **Activity & Audit**: eventos del sistema y pistas de auditoría de inicios de sesión y cambios en su organización. Consulte [Access Audit](log-settings/access-audit.md) y [Analytics](log-settings/analytics.md).
* **System Licenses**: información sobre licencias de API y su uso. Consulte [System Licenses](api-licenses.md).
  * **Cache Management**: intervalos automáticos (TTL) para vaciar las cachés. Consulte [Cache Management](cache-management.md).
  * **Fulltext Search Settings**: búsqueda de texto completo en sus documentos y datos (requiere el módulo Fulltext Search). Consulte [Fulltext Search Settings](log-settings/fulltext-search-settings.md).

## 5. Ajustes de proveedores

Configure el Supplier Portal y los flujos relacionados con proveedores. Consulte [Supplier Settings](supplier-setting/README.md).

* **Supplier General Settings**: campos de invitación, estados del flujo (Not Invited, Open, Pending Registration, Approved, Rejected) y ajustes de aprobación.
* **Email Templates**: plantillas de correo para la comunicación con proveedores.
* **Supplier Layout**: diseño y apariencia del Supplier Portal.
* **Export Configuration**: cómo se exportan los datos de proveedores a sistemas externos.
* **Supplier Group**: grupos que clasifican a sus proveedores.
* **User and Supplier Group Mapping**: vincule usuarios internos a grupos de proveedores para controlar la visibilidad y el acceso.
