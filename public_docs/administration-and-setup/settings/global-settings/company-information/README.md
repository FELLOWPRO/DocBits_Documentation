# Información de la empresa

## Tutorial en vídeo: Empresa, suscripción y auditoría

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/company-subscription-audit-admin/v2/es.mp4" %}
Información de la empresa, plan de suscripción y registros de auditoría en DocBits
{% endembed %}

El vídeo muestra la información y las preferencias de la empresa, el plan de suscripción, la actividad de inicio de sesión y los registros de auditoría.

<figure><img src="../../../../.gitbook/assets/company-information-page-20261207-es.png" alt="Página Información de la empresa con las secciones Información de la empresa, Preferencias de la empresa, Dominios de correo electrónico, Canal de lanzamiento, Autenticación de dos factores y Asistentes"><figcaption><p>Ajustes → Organización y Acceso → Información de la empresa. Al cargar la página solo está abierta la primera sección.</p></figcaption></figure>

**Información de la empresa** contiene los datos maestros de su organización y algunos interruptores válidos para toda la organización: cómo se le entrega DocBits, si se exige un segundo factor de inicio de sesión y si los asistentes están disponibles. Ábrala en **Ajustes → Organización y Acceso → Información de la empresa**. Seleccione el encabezado de una sección para expandirla o contraerla; al cargar la página solo está abierta la primera sección, y un icono de enlace a la documentación en el encabezado de cada sección lleva a esta página. Las dos primeras secciones están disponibles para todas las personas que pueden abrir la página; Dominios de correo electrónico, Canal de lanzamiento, Autenticación de dos factores y Asistentes solo se muestran a los administradores de la organización. Las secciones con formulario (Información de la empresa, Preferencias de la empresa, Canal de lanzamiento, Autenticación de dos factores) tienen su propio botón **Guardar**; Dominios de correo electrónico y Asistentes guardan cada acción de inmediato.

El color de la interfaz (color de la aplicación) y el plan de suscripción **ya no** forman parte de esta página: consulte [Ajustes relacionados](#ajustes-relacionados).

| Sección | Qué controla | Dónde se describe |
|---|---|---|
| Información de la empresa | Nombre, dirección, identificadores legales, datos de contacto | más abajo |
| Preferencias de la empresa | Cómo se muestran las fechas y los importes | [Preferencias de la empresa](company-preferences.md) |
| Dominios de correo electrónico | Qué inicios de sesión se asignan automáticamente a esta organización | más abajo |
| Canal de lanzamiento | Solo parches (Vesta) o nuevas funciones tras cada versión (Nova) | más abajo |
| Autenticación de dos factores | Exigir un segundo factor de inicio de sesión a todos los miembros | [Autenticación de dos factores (Admin)](two-factor-authentication.md) |
| Inicio de sesión solo mediante SSO | Restringir a los nuevos usuarios de SSO al inicio de sesión único | [Inicio de sesión solo mediante SSO](sso-only-sign-in.md) |
| Asistentes | Interruptores del asistente de configuración, del asistente de validación y de la narración de los vídeos explicativos | [Asistente de configuración](../../settings-assistant/README.md) |

## Información de la empresa

Esta sección contiene los datos principales de su empresa, agrupados en cuatro áreas. Solo **Nombre** es obligatorio; si se deja vacío aparece «This field is required».

### Identificación de la empresa

* **Nombre** *(obligatorio)*: el nombre legal de su empresa.

### Dirección

* **Calle + número**: la dirección postal de su empresa.
* **Código postal**: código postal.
* **Ciudad**: nombre de la ciudad.
* **País**: seleccione su país en la lista desplegable.

Si selecciona **United States**, los campos de dirección cambian a **City**, **State** y **Zip Code** en lugar de **Código postal** y **Ciudad**.

### Información legal

* **ID de la compañía**: un identificador interno de su empresa (la información emergente del icono **?** indica «Internal company identifier»).
* **Impuesto ID**: su número de identificación fiscal.
* **ID de registro comercial**: su número de registro mercantil.

### Contacto

* **Teléfono oficial de la empresa**: el número de teléfono principal de su empresa.
* **Correo electrónico**: la dirección de correo electrónico principal utilizada para las comunicaciones oficiales. DocBits comprueba el formato y muestra «Email is invalid» si no parece una dirección de correo electrónico.

Después de introducir o actualizar cualquier campo, haga clic en **Guardar** para aplicar los cambios. Un mensaje confirma «Company information updated successfully». Los iconos **?** junto a los identificadores legales muestran una breve orientación sobre el campo.

## Dominios de correo electrónico

Los administradores de la organización pueden abrir **Ajustes → Organización y Acceso → Información de la empresa → Dominios de correo electrónico** para gestionar los dominios utilizados para la asignación automática de organización. Cuando una persona inicia sesión con Microsoft o Google y todavía no es miembro de una organización, DocBits puede asignarla a esta organización si su dirección de correo electrónico utiliza uno de los dominios indicados. Un dominio solo puede pertenecer a una organización.

<figure><img src="../../../../.gitbook/assets/company_email_domains_en.png" alt="Sección Dominios de correo electrónico expandida con una lista de dominios vacía, el campo de entrada y el botón Agregar dominio"><figcaption><p><em>Imagen · inglés</em> — La sección Dominios de correo electrónico antes de añadir un dominio. Introduzca un dominio de la empresa y seleccione Agregar dominio.</p></figcaption></figure>

Introduzca únicamente el dominio, por ejemplo `example.com`, en el campo de entrada y seleccione **Agregar dominio** o pulse Intro. El primer dominio que añada se convierte en el dominio principal (marcado con una insignia **Primario**). Si hay más dominios en la lista, utilice **Hacer primario** en otra fila para cambiarlo, o el icono de la papelera (**Eliminar dominio**) para eliminar un dominio. No hay botón Guardar: cada alta, cambio y baja surte efecto de inmediato. Los errores aparecen debajo del campo de entrada: «This is not a valid domain.», «Public e-mail domains (e.g. gmail.com) cannot be assigned.» y «This domain is already assigned to an organisation.». **Todavía no hay dominios asignados** significa que esta organización no tiene ninguna regla de dominio.

Antes de añadir un dominio, compruebe qué organización debe recibir los nuevos inicios de sesión. Para gestionar las pertenencias existentes, continúe con [Usuarios](../groups-users-and-permissions/users/README.md).

## Canal de lanzamiento

La sección **Canal de lanzamiento** (solo para administradores de la organización) controla cómo recibe esta organización las actualizaciones de DocBits. En la parte superior muestra la versión que ejecuta actualmente su organización («Esta organización actualmente gestiona API v…») junto con la insignia de su canal.

<figure><img src="../../../../.gitbook/assets/company-release-channel-20261207-es.png" alt="Sección Canal de lanzamiento expandida con el aviso de versión actual y las opciones Vesta y Nova"><figcaption><p>La sección Canal de lanzamiento con el aviso de versión. Vesta entrega solo parches; Nova entrega nuevas funciones tras cada versión.</p></figcaption></figure>

| Canal | Usted recibe | Elíjalo cuando |
|---|---|---|
| **Vesta** | Solo parches (hotfixes) | La organización debe permanecer en una versión probada para obtener la máxima estabilidad |
| **Nova** | Nuevas funciones tras cada versión | Desea disponer de nuevas funcionalidades con cada versión |

Seleccione un canal y haga clic en **Guardar**. El cambio surte efecto en un minuto, y DocBits recarga la aplicación (incluidas sus otras pestañas abiertas) para que utilice el nuevo canal. La elección se aplica a toda la organización, así que acuérdela con las personas que gestionan sus procesos de DocBits antes de cambiarla. Consulte las [Notas de la versión](../../../../overview-and-basics/release-notes/README.md) para ver qué contiene cada versión.

{% hint style="warning" %}
En algunos entornos el canal está bloqueado. Ambas opciones aparecen entonces en gris, **Guardar** está desactivado y la sección muestra «El canal de versiones está bloqueado en este entorno por ahora. Contacta con soporte si necesitas cambiarlo.» En ese caso, póngase en contacto con el soporte de DocBits.
{% endhint %}

Algunas funciones de Appearance (temas de la organización) solo están disponibles en el canal Nova; consulte [Appearance](../../appearance.md).

## Autenticación de dos factores

La sección **Autenticación de dos factores** permite a un administrador de la organización exigir a cada miembro que confirme un inicio de sesión con contraseña mediante un segundo factor. Los inicios de sesión con inicio de sesión único (SSO) están exentos porque el proveedor de identidad ya aplica la MFA. El panel **Adopción de MFA** muestra cuántos miembros ya utilizan un segundo factor. Activar el requisito bloquea los inicios de sesión con contraseña de los miembros sin segundo factor hasta que lo hayan configurado; se les guía por el registro en su próximo inicio de sesión. Lea primero [Autenticación de dos factores (Admin)](two-factor-authentication.md).

## Asistentes

La sección **Asistentes** (solo para administradores de la organización) tiene tres interruptores. Cada interruptor guarda de inmediato al cambiarlo y muestra un mensaje de confirmación; no hay botón Guardar.

| Interruptor | Qué hace | Valor predeterminado |
|---|---|---|
| **Asistente de configuración** (*Habilitar el asistente de configuración*) | Un chat en el área de ajustes que lee la configuración de su organización y responde preguntas sobre ella. Solo se realiza un cambio después de que un administrador haya confirmado una vista previa. | Desactivado |
| **Asistente de validación** (*Activar el asistente de validación*) | Un chat en la validación de documentos que explica qué campos bloquean el documento abierto y por qué. Lo puede usar cualquier persona que pueda abrir un documento; no puede cambiar ajustes ni valores. | Desactivado |
| **Narración de los vídeos explicativos** (*Reproducir la narración de los vídeos explicativos*) | Permite que las explicaciones del asistente de validación reproduzcan una narración hablada. Si está desactivado, las explicaciones se reproducen en silencio con subtítulos. | Activado, pero el interruptor solo se puede cambiar mientras el asistente de validación está activado («Enable the validation assistant to change this preference.») |

Consulte [Asistente de configuración](../../settings-assistant/README.md).

<figure><img src="../../../../.gitbook/assets/company-assistants-20261207-es.png" alt="Sección Asistentes expandida con los interruptores Asistente de configuración, Asistente de validación y Narración de los vídeos explicativos"><figcaption><p>La sección Asistentes con sus tres interruptores.</p></figcaption></figure>

## Ajustes relacionados

* **Preferencias de la empresa** (patrón de fecha y formato de cantidad): [Preferencias de la empresa](company-preferences.md).
* El **color de la aplicación** (el color principal de la interfaz) forma parte de **Ajustes → Organización y Acceso → Appearance**: [Definir el color de la aplicación](defining-app-color-in-company-settings.md) y [Appearance](../../appearance.md).
* El **plan de suscripción y el uso** tienen su propia página en **Ajustes → Plan de suscripción** (`/settings/subscriptions`): [Plan de suscripción](../subscription-plan/README.md).

**¿Qué organización está activa?** · [Operación y entrega](../../../../practice/50-cases.md#set-9)
