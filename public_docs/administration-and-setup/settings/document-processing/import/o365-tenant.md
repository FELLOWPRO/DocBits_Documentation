# Conectar un buzón de Microsoft 365 con su propia aplicación de Entra (Tenant)

Utilice esta guía para conectar un buzón de Microsoft 365 de la organización mediante una aplicación de Microsoft Entra que usted registra y controla (**OAuth Office365 - Tenant**). Esto se diferencia de la opción estándar **OAuth Office365**, en la que un usuario inicia sesión con un código de dispositivo y no hace falta ninguna aplicación de Entra propia; consulte la sección «Añadir nueva conexión OAuth Office365» en [Importar](README.md#anadir-nueva-conexion-oauth-office365). Un administrador necesita acceso al tenant de Entra previsto y a la organización de DocBits correspondiente. Acuerde el buzón, el destino de los documentos y la persona responsable de las credenciales antes de activar la importación.

## 1. Preparar la aplicación de Entra <a href="#register-app-on-azure-a-d" id="register-app-on-azure-a-d"></a>

En el [centro de administración de Microsoft Entra](https://entra.microsoft.com/), abra **Identity → Applications → App registrations → New registration** en el tenant previsto. Elija un nombre reconocible y el tipo de cuenta aprobado por su administrador de identidades. Una aplicación que se usa solo dentro de su organización suele utilizar la opción de cuenta de un solo tenant. Anote su **Directory (tenant) ID** y su **Application (client) ID**. Siga las [instrucciones de registro actuales](https://learn.microsoft.com/en-us/graph/auth-register-app-v2) de Microsoft para los pasos del portal.

El formulario de tenant de DocBits solicita un secreto de cliente. En **Certificates & secrets**, cree el secreto con la política de caducidad aprobada y anote su **Value** mientras esté disponible. Guárdelo de forma segura y asigne la responsabilidad de su renovación antes de que caduque. Introduzca este valor en **Valor de la aplicación del cliente** en DocBits. Mantenga los secretos fuera de capturas de pantalla, tickets y documentación.

Deje desactivados los flujos de cliente público para esta configuración basada en secreto, salvo que su administrador de identidades haya establecido un requisito distinto. La [guía sobre tipos de cliente](https://learn.microsoft.com/en-us/entra/identity-platform/msal-client-applications) de Microsoft explica por qué las aplicaciones de cliente público no pueden guardar secretos de aplicación de forma segura.

## 2. Aprobar el permiso y el alcance del buzón

Pida al administrador de Microsoft 365 que apruebe las operaciones de correo y el alcance del buzón para esta aplicación. El **permiso de aplicación Mail.ReadWrite** de Microsoft Graph permite acceder al correo y modificarlo sin un usuario con sesión iniciada y requiere el consentimiento de un administrador. Mail.ReadWrite no concede permiso para enviar correo; las funciones de envío requieren una revisión de permisos aparte. Consulte la [referencia de permisos de Microsoft Graph](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadwrite).

{% hint style="warning" %}
Una concesión de aplicación Mail.ReadWrite sin restricción de alcance cubre los buzones de toda la organización. Restrínjala al buzón previsto antes de activar el origen.
{% endhint %}

Revise el acceso restringido al buzón con el administrador de Exchange mediante [RBAC for Applications](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac). Las concesiones de permisos de Entra y las de RBAC de Exchange se combinan: añadir únicamente una concesión RBAC con alcance no restringe una concesión de Entra ya existente para todo el tenant. Pida al administrador que confirme el acceso efectivo al buzón previsto antes de activar el origen.

## 3. Configurar la conexión de tenant en DocBits

Abra **Ajustes** → **Procesamiento de documentos** → **Importar** → **Importación de correo electrónico** en la organización de DocBits prevista y seleccione **Nuevo**.

<figure><img src="../../../../.gitbook/assets/import-email-list-20261207-es.png" alt="Tarjeta Importación de correo electrónico con Nuevo, el botón de registro de importación y la lista de conexiones"><figcaption><p>La tarjeta <strong>Importación de correo electrónico</strong>: <strong>Nuevo</strong> inicia el asistente de conexión. Los nombres de buzón y las direcciones son valores de ejemplo.</p></figcaption></figure>

En **Protocolo**, seleccione **OAuth Office365 - Tenant**. Elija el destino en **Enrutamiento de documentos**. En **Configuración de inquilinos de Azure**, introduzca los datos que le facilite su administrador.

| Campo de DocBits | Introduzca |
| ---------------- | ---------- |
| ID de inquilino        | Directory (tenant) ID del tenant de Entra previsto. |
| ID de la aplicación del cliente    | Application (client) ID de la aplicación registrada. |
| Valor de la aplicación del cliente | El valor (Value) del secreto de cliente de ese registro. |
| Tipo de inquilino      | El entorno de nube del tenant, por ejemplo Comercial (Commercial) o GCC High. Seleccione el valor que corresponda a su nube de Microsoft 365; la lista desplegable de DocBits muestra los tipos disponibles. |

<figure><img src="../../../../.gitbook/assets/o365-tenant-wizard-es-20270102.png" alt="Formulario de OAuth Office365 - Tenant con los tres campos de credenciales vacíos y los botones Conexión de prueba, Guardar y Cancelar."><figcaption><p>En este ejemplo, los documentos se envían a DocBits y el tipo de inquilino es Comercial. Los tres campos de credenciales están vacíos.</p></figcaption></figure>

Pulse **Conexión de prueba** para contactar con el servicio configurado mediante las credenciales autorizadas del inquilino. Si la prueba es correcta, pulse **Guardar** para guardar la configuración. La prueba por sí sola no confirma que se haya importado un mensaje o documento. Si solo desea consultar el formulario, pulse **Cancelar** o cierre la ventana.

## 4. Verificar el origen guardado

Para un despliegue autorizado, use un buzón de prueba designado y un adjunto de muestra inofensivo. Tras guardar el origen, envíe un mensaje de prueba a ese buzón, revise la lista Importación de correo electrónico y los registros de importación, y confirme que el documento llega al destino seleccionado. Revise con el administrador, según sea necesario, las opciones de buzón compartido y de traslado de mensajes. Anote la ruta, el buzón y la persona responsable de la caducidad del secreto en el manual interno, sin incluir el secreto.
