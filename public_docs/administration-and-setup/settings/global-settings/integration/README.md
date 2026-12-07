# Integración y SSO

La página **Integración y SSO** es donde los administradores permiten que otros sistemas y proveedores de identidad se conecten a DocBits: las **claves API** dan acceso a scripts, a su ERP o a aplicaciones de socios sin que inicie sesión ningún usuario, y el **inicio de sesión único (SSO)** permite a sus usuarios iniciar sesión con el acceso de la empresa. Ábrala en **Ajustes → Sistema y administración → Integración y SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t010-es.png" alt="Página Integración y SSO con las secciones Clave API, ID, Configuración del proveedor de servicios SSO y Configuración del proveedor de servicios de identidad"><figcaption><p>La página Integración y SSO.</p></figcaption></figure>

| Sección de la página | Para qué sirve | Detalles |
|---|---|---|
| **Clave API** | Crear, nombrar, editar, revocar y eliminar las claves que otros sistemas usan para llamar a la API de DocBits | [Administración de claves API](api-key-management.md), [Llamadas a la API y ejemplos](api-calls-and-examples.md) |
| **ID** | Muestra su **Org ID** y el **Sub Org ID** de la suborganización en la que trabaja. Los necesita cuando contacta con el soporte o cuando una integración solicita su organización | abajo |
| **Configuración del proveedor de servicios SSO** | Los valores de DocBits (Entity ID, SSO Url, SLO Url, certificado, metadatos) que entrega a su proveedor de identidad. Visible para los administradores | [Configurar el inicio de sesión único (SSO)](configuring-single-sign-on-sso/README.md) |
| **Configuración del proveedor de servicios de identidad** | Donde introduce el Tenant ID y carga el XML de metadatos de su proveedor de identidad. Visible para los administradores | [Configuración del proveedor de servicios de identidad](identity-service-provider-configuration.md) |

## ID

Muestra los identificadores de su organización:

| Campo | Descripción |
|-------|-------------|
| **Org ID** | El identificador único de su organización. |
| **Sub Org ID** | El ID de la suborganización seleccionada actualmente. Cambia cuando cambia de suborganización. |

## Planificar una integración

Antes de configurar una integración, identifique qué sistemas deben intercambiar datos y qué flujos de trabajo desea automatizar. Use una clave API por sistema, de modo que pueda desactivar una sin molestar a las demás. Consulte [Solución de problemas habituales](troubleshooting-common-issues.md).
