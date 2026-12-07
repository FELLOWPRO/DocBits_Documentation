# Configuración del proveedor de servicios de identidad

La **Configuración del proveedor de servicios de identidad** indica a DocBits qué proveedor de identidad (IdP) inicia la sesión de sus usuarios. Configúrela después de haber registrado DocBits en su IdP, porque el archivo de metadatos del IdP que necesita aquí solo está disponible entonces. La sección se aplica a cualquier proveedor SAML, por ejemplo Microsoft Entra ID o Infor OS Portal.

**Dónde:** Ajustes → Sistema y administración → Integración y SSO → Configuración del proveedor de servicios de identidad. Necesita acceso de administrador.

<figure><img src="../../../../.gitbook/assets/image (83).png" alt="Configuración del proveedor de servicios de identidad con el campo ID de inquilino, la fila Subir archivo con el botón Importar y el botón Configurar"><figcaption><p>Configuración del proveedor de servicios de identidad: ID de inquilino, archivo de metadatos y Configurar.</p></figcaption></figure>

## Campos

| Campo | Qué introducir |
| --- | --- |
| **ID de inquilino** | El identificador del inquilino de su proveedor de identidad, por ejemplo el ID de inquilino de Microsoft o el de Infor. |
| **Subir archivo** | El XML de metadatos SAML exportado desde su proveedor de identidad. Utilice **Importar** para seleccionar el archivo. |
| **Configurar** | Carga el archivo junto con el ID de inquilino y guarda la configuración. |

## Pasos

1. Registre DocBits en su proveedor de identidad con los valores de **Configuración del proveedor de servicios SSO** (ID de entidad, URL SSO, URL SLO o los metadatos del proveedor de servicios descargados).
2. Exporte el XML de metadatos SAML del proveedor de identidad.
3. En DocBits, introduzca el **ID de inquilino**, seleccione el archivo XML con **Importar** y elija **Configurar**. Un ID de inquilino por sí solo no basta; seleccione el archivo antes de elegir **Configurar**.
4. Pruebe el inicio de sesión con un usuario asignado.

No cargue aquí los metadatos del proveedor de servicios de DocBits. Describen a DocBits, no a su proveedor de identidad.

{% hint style="warning" %}
Un ID de inquilino o un archivo de metadatos incorrectos pueden impedir que los usuarios inicien sesión mediante SSO. Mantenga abierta una sesión de administrador mientras configura y prueba, y pruebe con un usuario antes de informar a todos.
{% endhint %}

Para los procedimientos completos, consulte [SSO de Microsoft Entra](configuring-single-sign-on-sso/sso-configuration/azure-sso.md) e [Infor OS Portal V2](configuring-single-sign-on-sso/sso-configuration/v2.md). Las notas generales están en [Configurar el inicio de sesión único (SSO)](configuring-single-sign-on-sso/README.md) y [Solución de problemas habituales](troubleshooting-common-issues.md).
