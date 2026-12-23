# Integración y SSO

La página **Integration & SSO** es donde los administradores permiten que otros sistemas y proveedores de identidad se conecten a DocBits: **API keys** dan acceso a scripts, a su ERP o a aplicaciones de socios sin que inicie sesión ningún usuario, y **single sign-on (SSO)** permite que sus usuarios inicien sesión con el acceso de la empresa. Ábrala en **Settings → System & Administration → Integration & SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t010-en.png" alt="Integration and SSO page with the sections API Key, ID, SSO Service Provider Settings and Identity Service Provider Settings"><figcaption><p>La página Integration & SSO.</p></figcaption></figure>

| Sección de la página | Para qué sirve | Detalles |
|---|---|---|
| **API Key** | Crear, nombrar, editar, revocar y eliminar las claves que otros sistemas usan para llamar a la API de DocBits | [Administrar API keys](api-key-management.md), [Llamadas a la API y ejemplos](api-calls-and-examples.md) |
| **ID** | Muestra su **Org ID** y el **Sub Org ID** de la suborganización en la que trabaja. Los necesita cuando contacta con el soporte o cuando una integración solicita su organización | abajo |
| **SSO Service Provider Settings** | Los valores de DocBits (Entity ID, SSO Url, SLO Url, certificado, metadatos) que entrega a su proveedor de identidad. Visible para los administradores | [Configurar el single sign-on (SSO)](configuring-single-sign-on-sso/README.md) |
| **Identity Service Provider Settings** | Donde introduce el Tenant ID y carga el XML de metadatos de su proveedor de identidad. Visible para los administradores | [Configurar el Identity Service Provider](identity-service-provider-configuration.md) |

## ID

| Campo | Descripción |
|-------|-------------|
| **Org ID** | El identificador único de su organización. |
| **Sub Org ID** | El ID de la suborganización que está seleccionada en este momento. Cambia cuando cambia de suborganización. |

## Planificar una integración

Antes de configurar una integración, determine qué sistemas deben intercambiar datos y qué workflows desea automatizar. Use una API key por sistema, para poder desactivar una sin afectar a las demás. Consulte [Administrar API keys](api-key-management.md) y [Solucionar problemas comunes](troubleshooting-common-issues.md).
