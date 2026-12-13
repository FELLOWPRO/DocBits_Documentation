---
description: Inicie sesión en DocBits mediante Microsoft Entra ID con SSO SAML.
---

# SSO de Microsoft Entra

Utilice esta guía si su organización quiere que los usuarios inicien sesión en DocBits mediante Microsoft Entra ID. Necesita un administrador tanto de DocBits como del inquilino de Microsoft Entra. Pruebe con un usuario asignado antes de cambiar el inicio de sesión para todos.

## 1. Obtenga los datos del proveedor de servicios de DocBits

En DocBits, abra **Ajustes → Sistema y administración → Integración y SSO**. En **Configuración del proveedor de servicios SSO**, elija **Descargar metadatos** para obtener el XML de metadatos del proveedor de servicios. Contiene el ID de entidad, la URL del Assertion Consumer Service (ACS) y la URL de cierre de sesión único necesarios para la configuración de Entra. **Certificado de descarga** proporciona el certificado de DocBits si su proveedor de identidad lo solicita. Utilice el archivo de su propia organización y entorno; la imagen oculta los valores específicos de la organización.

Los botones de copiar junto a **ID de entidad**, **URL SSO** y **URL SLO** copian los valores mostrados. Antes de usarlos, compare cada dirección completa con el XML descargado. Si un valor difiere, utilice el valor correspondiente de los metadatos e informe de la discrepancia. Conserve el esquema, el host y la ruta completos, incluido cualquier prefijo de ruta.

<figure><img src="../../../../../../.gitbook/assets/site-extra-sso-settings-es.png" alt="Ajustes de integración y SSO de DocBits con ID de entidad, URL SSO y SLO, descarga de metadatos, ID de inquilino, importación de archivo y Configurar"><figcaption><p>Ajustes de SSO de DocBits: consulte los valores del proveedor de servicios o descargue sus metadatos y su certificado; seleccione el XML del proveedor de identidad y configúrelo. Los valores específicos de la organización están ocultos.</p></figcaption></figure>

## 2. Cree la aplicación de Microsoft Entra

En el [centro de administración de Microsoft Entra](https://entra.microsoft.com/), cree una **aplicación empresarial** con **Nueva aplicación → Crear su propia aplicación** y la opción que no es de galería. Abra **Inicio de sesión único → SAML**. En **Configuración básica de SAML**, utilice el ID de entidad de los metadatos de DocBits (`EntityDescriptor` → `entityID`) como **Identificador (ID de entidad)** de Microsoft. Utilice la dirección ACS (`AssertionConsumerService` → `Location`) como **URL de respuesta (URL de ACS)**. Establezca la URL de cierre de sesión de `SingleLogoutService` → `Location` si su configuración lo requiere. Compruebe con su administrador de identidades cualquier URL de inicio de sesión adicional y los requisitos de notificaciones (claims).

Asigne un usuario o grupo de prueba en **Usuarios y grupos**. La [guía actual de Microsoft para configurar SAML y asignar usuarios](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso) muestra los pasos del portal de Entra y explica estos campos. Microsoft mantiene las capturas de pantalla del portal de Entra.

## 3. Importe los metadatos de Microsoft en DocBits

En la configuración SAML de la aplicación de Entra, descargue el **XML de metadatos de federación** (Federation Metadata XML). Microsoft documenta este archivo en su [guía de metadatos de federación](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso-rpsts#download-metadata-and-certificates-from-microsoft-entra). Vuelva en DocBits a **Ajustes → Sistema y administración → Integración y SSO → Configuración del proveedor de servicios de identidad**. Introduzca el **ID de inquilino** de Microsoft. En la fila **Subir archivo**, utilice **Importar** para seleccionar el archivo XML de metadatos de federación y seleccione después **Configurar** para cargarlo y guardarlo. Seleccione el archivo XML antes de elegir **Configurar**; un ID de inquilino por sí solo no basta. Mantenga disponible un inicio de sesión de administrador operativo mientras prueba el SSO.

## 4. Pruebe el inicio de sesión

Pida al usuario de prueba asignado que inicie una sesión nueva del navegador e inicie sesión con la cuenta de Microsoft configurada. Compruebe que el usuario llega a la organización de DocBits prevista y tiene el acceso esperado. Si el inicio de sesión falla, compare el ID de entidad, la URL de ACS, el inquilino, las asignaciones, las notificaciones y los metadatos en ambos sistemas antes de cambiar la configuración.

**Guías relacionadas** · [Configurar el inicio de sesión único (SSO)](../README.md) · [Conectar DocBits con Infor SSO](../../../../../../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md)
