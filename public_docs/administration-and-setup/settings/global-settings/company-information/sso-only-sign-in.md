# Inicio de sesión solo mediante SSO

## Descripción general

Puede restringir usuarios concretos al **inicio de sesión único (SSO)**. Un usuario restringido inicia sesión a través del proveedor de identidad de su organización y ya no puede usar una contraseña de DocBits, una clave de acceso ni el inicio de sesión con Microsoft, Google o LinkedIn.

Usted lo decide para cada usuario. Los demás conservan sus formas actuales de iniciar sesión, de modo que al menos un administrador pueda acceder a DocBits si su proveedor de identidad no está disponible.

## Antes de empezar

* Configure SAML para su organización y pruébelo con un usuario. Consulte [Configurar el inicio de sesión único (SSO)](../integration/configuring-single-sign-on-sso/README.md). Sin una configuración SAML, DocBits rechaza la restricción.
* ¿Prefiere una guía? El asistente le acompaña en la configuración y puede cambiar varios usuarios a la vez: [Configurar SSO con el Settings Assistant](../integration/configuring-single-sign-on-sso/set-up-sso-with-the-assistant.md).
* Mantenga al menos un administrador que pueda iniciar sesión sin SSO. DocBits no permite restringir al último.
* No puede restringir su propia cuenta ni a un usuario que también pertenezca a otra organización. Las suborganizaciones de su propia organización no cuentan como otra organización.

## Restringir un usuario al SSO

1. Vaya a **Ajustes → Organización y Acceso → Usuarios**.
2. Busque al usuario y elija **Editar** en el menú de fila.
3. Marque **Solo se puede iniciar sesión a través de SSO** y haga clic en **Guardar**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-dialog-20261223-es.png" alt="Diálogo Editar usuario con la opción Solo se puede iniciar sesión a través de SSO marcada"><figcaption><p>El diálogo Editar usuario con <strong>Solo se puede iniciar sesión a través de SSO</strong> marcado.</p></figcaption></figure>

{% hint style="warning" %}
Al guardar se cierran las sesiones actuales del usuario. El usuario debe iniciar sesión de nuevo, a través de su proveedor de identidad.
{% endhint %}

La lista de usuarios marca a los usuarios restringidos con **Solo SSO**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-list-20261223-es.png" alt="Lista de usuarios con la etiqueta Solo SSO junto al nombre de un usuario"><figcaption><p>La etiqueta <strong>Solo SSO</strong> en la lista de usuarios.</p></figcaption></figure>

Para levantar la restricción, desmarque la opción y guarde. El usuario podrá volver a iniciar sesión con una contraseña.

## Restringir automáticamente a los nuevos usuarios

DocBits puede crear una cuenta cuando alguien inicia sesión por primera vez a través de su proveedor de identidad. Para restringir estas cuentas nuevas al SSO desde el principio:

1. Vaya a **Ajustes → Organización y Acceso → Información de la empresa**.
2. Abra la sección **Inicio de sesión solo mediante SSO**.
3. Active **Los nuevos usuarios que inicien sesión a través de SSO solo podrán usar SSO** y haga clic en **Guardar**.

<figure><img src="../../../../.gitbook/assets/company-sso-policy-20261223-es.png" alt="Sección Inicio de sesión solo mediante SSO con el interruptor Los nuevos usuarios que inicien sesión a través de SSO solo podrán usar SSO"><figcaption><p>La sección Inicio de sesión solo mediante SSO en Información de la empresa.</p></figcaption></figure>

El interruptor no modifica a los usuarios existentes.

## Qué ven los usuarios restringidos

* Hacen clic en **Iniciar sesión con SSO** en la página de inicio de sesión e introducen su dirección de correo electrónico profesional. DocBits los lleva a su proveedor de identidad.
* Si intentan iniciar sesión con una contraseña, DocBits les indica que usen el SSO.
* Si solicitan restablecer la contraseña, reciben en su lugar un correo electrónico con un enlace al inicio de sesión SSO.

## Páginas relacionadas

* [Modificar los detalles del usuario](../groups-users-and-permissions/users/modifying-user-details.md)
* [Autenticación de Dos Factores (Admin)](two-factor-authentication.md)
