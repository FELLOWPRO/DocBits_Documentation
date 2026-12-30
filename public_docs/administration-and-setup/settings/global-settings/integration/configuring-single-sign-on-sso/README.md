# Configurar el inicio de sesión único (SSO)

Con el inicio de sesión único, sus usuarios inician sesión en DocBits con su acceso de la empresa en lugar de una contraseña de DocBits aparte. DocBits actúa como proveedor de servicios SAML (SP); su proveedor de identidad (IdP) avala al usuario. Usted configura ambos lados: entrega a su IdP los valores de DocBits y entrega a DocBits los metadatos de su IdP.

Necesita acceso de administrador a DocBits y a su proveedor de identidad. Solo los administradores de DocBits ven las secciones de SSO.

{% hint style="warning" %}
Mantenga disponible un inicio de sesión de administrador existente hasta que un usuario de prueba haya iniciado sesión correctamente mediante SSO. Una configuración incorrecta puede impedir que los usuarios inicien sesión.
{% endhint %}

{% hint style="success" %}
**Recomendado:** deje que el asistente le guíe. Muestra cada valor, comprueba el archivo del proveedor, espera un inicio de sesión de prueba y le ayuda a proteger el inicio de sesión: [Configurar SSO con el Settings Assistant](set-up-sso-with-the-assistant.md).
{% endhint %}

## Elija su proveedor de identidad

| Su proveedor de identidad | Guía |
|---|---|
| Microsoft Entra ID | [SSO de Microsoft Entra](sso-configuration/azure-sso.md) |
| Infor Ming.le Portal V1 (con Infor ERP / SAP o una interfaz M3 más antigua) | [Infor Ming.le Portal V1](sso-configuration/v1.md) |
| Infor OS Portal V2 (el portal de Infor más reciente) | [Infor OS Portal V2](sso-configuration/v2.md) |
| Otro proveedor de identidad SAML 2.0 | Siga los pasos generales de abajo y [Configuración del proveedor de servicios de identidad](../identity-service-provider-configuration.md) |

Si no está seguro de si su inquilino de Infor usa Ming.le Portal V1 o el Infor OS Portal V2 más reciente, pregunte a su administrador de Infor antes de empezar.

## Abrir los ajustes de SSO

Inicie sesión en DocBits como administrador y abra **Ajustes → Sistema y administración → Integración y SSO**. La página tiene dos secciones de SSO: **Configuración del proveedor de servicios SSO** (los valores de DocBits para su IdP) y **Configuración del proveedor de servicios de identidad** (donde carga los metadatos de su IdP).

<figure><img src="../../../../../.gitbook/assets/site-extra-sso-settings-es.png" alt="Configuración del proveedor de servicios SSO con los campos de solo lectura ID de entidad, URL SLO y URL SSO, un botón de copiar para cada campo y los botones Certificado de descarga y Descargar metadatos"><figcaption><p>Configuración del proveedor de servicios SSO. Utilice los valores de su propia organización.</p></figcaption></figure>

## Pasos generales

1. **Consulte los valores del proveedor de servicios de DocBits.** DocBits muestra **ID de entidad**, **URL SSO** y **URL SLO** como valores de solo lectura. Cópielos, o utilice los metadatos del SP, al configurar la aplicación DocBits en su IdP. No introduzca valores de sustitución en estos campos de DocBits. El **ID de entidad** identifica al proveedor de servicios; la **URL SSO** es el punto de conexión que recibe la respuesta SAML (la URL de respuesta o ACS); la **URL SLO** es el punto de conexión de cierre de sesión único. No confunda las URL SSO y SLO.
2. **Descargue el certificado y los metadatos si su IdP los necesita.** **Certificado de descarga** y **Descargar metadatos** describen a DocBits como proveedor de servicios. Son distintos de los metadatos del IdP que carga en DocBits en el paso 4.
3. **Configure el IdP.** En su IdP, configure DocBits con los valores del paso 1 o con los metadatos del SP descargados. Utilice el Tenant ID de DocBits si su proveedor lo requiere.
4. **Cargue los metadatos de su IdP en DocBits.** Exporte desde su IdP los metadatos SAML XML de la aplicación configurada. En **Configuración del proveedor de servicios de identidad**, introduzca el **ID de inquilino**, seleccione el archivo XML en **Subir archivo** y haga clic en **Configurar**. No cargue en su lugar los metadatos del SP de DocBits descargados.
5. **Pruebe.** Compruebe que un usuario de prueba puede iniciar sesión en DocBits mediante el IdP. Pruebe el cierre de sesión único solo si tanto su IdP como DocBits lo admiten y está configurado en ambos lados. Cerrar la sesión en DocBits no cierra por sí solo la sesión del usuario en todas las demás aplicaciones conectadas.

## Recomendaciones

* **Mantenga un inicio de sesión de administrador operativo** mientras configura y prueba el SSO, y pruebe con un usuario asignado antes de cambiar a todos.
* **Restrinja los usuarios al SSO** cuando funcione, si ya no deben usar una contraseña de DocBits. Consulte [Inicio de sesión solo mediante SSO](../../company-information/sso-only-sign-in.md).
* **Vigile la caducidad del certificado y de los metadatos** en su proveedor de identidad. Cuando se renueve el certificado, exporte los nuevos metadatos y vuelva a importarlos en la configuración del proveedor de servicios de identidad.
* **Trate los certificados y los metadatos como confidenciales** y guárdelos donde solo puedan acceder los administradores.
* **Anote los cambios** en los ajustes de SSO (quién, cuándo, qué archivo de metadatos) para poder volver a la configuración anterior si es necesario.

## Páginas relacionadas

* [Configuración del proveedor de servicios de identidad](../identity-service-provider-configuration.md)
* [Solución de problemas habituales](../troubleshooting-common-issues.md)
