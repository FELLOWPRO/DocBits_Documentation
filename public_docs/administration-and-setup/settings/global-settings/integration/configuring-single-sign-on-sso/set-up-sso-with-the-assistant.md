---
description: >-
  Deje que el Settings Assistant le guíe por la configuración de SSO: valores, archivos, un
  inicio de sesión de prueba real y, si lo desea, un inicio de sesión más estricto después.
---

# Configurar SSO con el Settings Assistant

El Settings Assistant le guía paso a paso por el inicio de sesión único (SSO). Muestra los valores de DocBits que necesita en su proveedor de identidad, comprueba el archivo que recibe de vuelta, espera un inicio de sesión de prueba real y después ofrece proteger el inicio de sesión. Usted confirma cada paso que realiza en el proveedor. DocBits no cambia nada antes de que haga clic.

¿Prefiere hacerlo a mano? Consulte [Configurar el inicio de sesión único (SSO)](README.md).

## Antes de empezar

* Usted es administrador de su organización en DocBits.
* Usted, o un compañero, tiene acceso de administrador al proveedor de identidad: Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID u otro proveedor SAML 2.0.
* Tiene un usuario de prueba con la **misma dirección de correo electrónico** en DocBits y en el proveedor.

## Iniciar la configuración

Abra el Settings Assistant y pregunte, por ejemplo:

* «Configurar SSO»
* «¿Cómo conecto el SSO de Infor?»
* «Los usuarios solo deben iniciar sesión con SSO»

Después haga clic en **Configurar SSO paso a paso** debajo de la respuesta.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-chat-20261223-es.png" alt="Respuesta del Settings Assistant a una pregunta sobre SSO con el botón Configurar SSO paso a paso"><figcaption><p>El asistente ofrece la configuración guiada debajo de su respuesta.</p></figcaption></figure>

También puede abrir **Ajustes → Sistema y administración → Integración y SSO** y hacer clic en **Configurar SSO con el asistente**. Lo más rápido: escriba `/sso` en el chat y la configuración se abre al momento.

El asistente le pide que confirme lo que ha hecho en el proveedor y marca con una señal cada paso terminado. Haga clic en un paso terminado para volver a verlo. Puede parar en cualquier momento: el asistente continúa en el paso en el que lo dejó.

{% hint style="info" %}
Si ve _La configuración de SSO todavía no está disponible para esta organización_, utilice la [guía manual](README.md).
{% endhint %}

## Ejemplo: conectar Infor OS Portal V2

En este ejemplo, Anna es la administradora de una empresa de demostración y Ben es el usuario de prueba.

### 1. Elegir el proveedor

Seleccione **Infor OS Portal V2** y haga clic en **Siguiente**. Todos los pasos, nombres de campos y rutas de menú siguientes dependen de esta elección.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-provider-20261223-es.png" alt="Selección del proveedor con Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID y Otro proveedor SAML"><figcaption><p>Elija el proveedor de identidad de su organización.</p></figcaption></figure>

### 2. Obtener los valores de DocBits

El asistente muestra el **ID de entidad**, la **URL de SSO** y la **URL de SLO** de su organización, y ofrece el certificado y los metadatos como archivos.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-values-20261223-es.png" alt="Valores de DocBits con ID de entidad, URL de SSO y URL de SLO y los enlaces Descargar certificado y Descargar metadatos"><figcaption><p>Los valores y archivos de DocBits para su proveedor.</p></figcaption></figure>

### 3. Crear DocBits en Infor

El asistente indica la ruta de menú en Infor y enumera cada campo con su valor. Copie cada valor en el campo del mismo nombre y utilice el certificado descargado como **Signing Certificate**. Cuando el proveedor de servicios esté guardado en Infor, haga clic en **Sí, creado**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-register-20261223-es.png" alt="Tabla con los campos de Infor, el valor de DocBits de cada campo y botones para copiar, con el texto de ayuda abierto"><figcaption><p>Cada campo de Infor con su valor de DocBits. <strong>Necesito ayuda</strong> abre una explicación.</p></figcaption></figure>

{% hint style="info" %}
Los nombres de los campos y las rutas de menú se muestran en inglés, tal como los usa el proveedor. Debajo de cada campo puede leer lo que significa.
{% endhint %}

### 4. Exportar los metadatos en Infor

En Infor, abra el proveedor de servicios guardado y elija **View → Export SAML Metadata**. Guarde el archivo y haga clic en **Sí, exportado**.

### 5. Subir los metadatos a DocBits

Introduzca el **ID de inquilino** y elija el archivo del paso 4. DocBits comprueba el archivo y muestra el emisor, la dirección de inicio de sesión y la fecha de caducidad del certificado. Haga clic en **Guardar metadatos** cuando sean correctos.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-upload-20261223-es.png" alt="Resultado de la comprobación del archivo con el emisor, la dirección de inicio de sesión y la fecha de caducidad del certificado, y el botón Guardar metadatos"><figcaption><p>DocBits comprueba el archivo antes de que lo guarde.</p></figcaption></figure>

Si elige el archivo equivocado, el asistente se lo indica. La confusión más habitual es con el archivo de DocBits del paso 2:

<figure><img src="../../../../../.gitbook/assets/sso-assistant-wrong-file-20261223-es.png" alt="Mensaje de que el archivo elegido es el archivo de DocBits del paso 2 y de que se necesitan los metadatos del proveedor"><figcaption><p>Se eligió el archivo de DocBits en lugar del archivo de Infor.</p></figcaption></figure>

Puede deshacer la subida durante 15 minutos con **Deshacer**.

### 6. Dominio SSO

El dominio SSO es la parte de las direcciones de correo electrónico de sus usuarios que va después de la @, por ejemplo _empresa.com_. **DocBits lo introduce y lo confirma**, por lo que este paso no le detiene. Si falta el dominio, póngase en contacto con el soporte de DocBits.

### 7. Asignar el usuario de prueba

Dé a Ben acceso a DocBits en Infor y haga clic en **Sí, asignado**.

### 8. Probar el inicio de sesión

Copie el enlace de inicio de sesión y ábralo en una **ventana privada**, para que su propia sesión siga abierta. Ben inicia sesión con el acceso de la empresa. El asistente detecta el inicio de sesión por sí solo.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-test-20261223-es.png" alt="Paso de prueba con el enlace de inicio de sesión y el mensaje de que el asistente está esperando el inicio de sesión de prueba"><figcaption><p>El asistente espera un inicio de sesión real.</p></figcaption></figure>

Si en cinco minutos no llega ningún inicio de sesión, el asistente enumera las causas habituales. Consulte [Si la prueba no funciona](#si-la-prueba-no-funciona).

### 9. Añadir el mosaico del portal (opcional)

Solo para Infor OS Portal V2: añada DocBits como mosaico. Utilice la dirección normal de DocBits, no la URL de SSO. Si no necesita un mosaico, haga clic en **Continuar (añadido o no es necesario)**.

### 10. Confirmar el resultado

El asistente muestra quién inició sesión y cuándo. Si es correcto, haga clic en **Sí, es correcto**. SSO ya está configurado.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-confirm-20261223-es.png" alt="Confirmación de que SSO funciona, con el nombre del usuario de prueba y la hora del inicio de sesión"><figcaption><p>El inicio de sesión de prueba ha llegado.</p></figcaption></figure>

## Proteger el inicio de sesión

Tras la confirmación, el asistente ofrece cuatro puntos. Cada uno es opcional.

| Punto | Qué hace |
|---|---|
| **Administradores de emergencia** | Muestra qué administradores pueden seguir iniciando sesión con contraseña. Debe quedar al menos uno, para que pueda acceder a DocBits si su proveedor no está disponible. |
| **Solo SSO** | Los usuarios seleccionados ya no pueden usar contraseña. |
| **Nuevos usuarios** | Los nuevos usuarios que inician sesión con SSO solo pueden usar SSO desde el principio. |
| **Doble factor obligatorio** | Los usuarios deben configurar el inicio de sesión de doble factor. |

**Ejemplo.** Anna quiere que todos, excepto los administradores de emergencia, usen solo SSO:

1. En **Solo SSO** hace clic en **Cambiar**. Los administradores de emergencia ya están marcados: una marca significa que el usuario **conserva** la contraseña.
2. Hace clic en **Vista previa**. El asistente enumera todos los usuarios que se cambiarán e indica por qué un usuario no se puede cambiar, por ejemplo porque también pertenece a otra organización.
3. Hace clic en **Sí, ejecutar**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-secure-20261223-es.png" alt="Los cuatro puntos para un inicio de sesión seguro con una vista previa que cambia dos usuarios a Solo SSO"><figcaption><p>La vista previa nombra a cada usuario antes de que cambie nada.</p></figcaption></figure>

{% hint style="warning" %}
Los usuarios que cambie a «Solo SSO» cierran sesión de inmediato. Después inician sesión a través de su proveedor de identidad.
{% endhint %}

Puede revertir el cambio durante 15 minutos con **Deshacer**. Después, cambie los usuarios de uno en uno como se describe en [Inicio de sesión solo mediante SSO](../../company-information/sso-only-sign-in.md).

Al final, el asistente muestra un resumen de lo que está activo y lo que sigue pendiente.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-summary-20261223-es.png" alt="Resumen de SSO con el número de usuarios con Solo SSO, los administradores de emergencia y el ajuste para nuevos usuarios"><figcaption><p>El resumen al final de la configuración.</p></figcaption></figure>

## Diferencias con otros proveedores

| Proveedor | Qué es diferente |
|---|---|
| Infor Ming.le Portal V1 | La ruta de menú del paso 3 es **User Management → Security Administration → Service Provider**. No hay paso de mosaico. |
| Microsoft Entra ID | Usted crea una aplicación empresarial con inicio de sesión SAML. En el paso 4 descarga **Federation Metadata XML**. No hay paso de mosaico. |
| Otro proveedor SAML | Los nombres de los campos pueden ser distintos. Busque «IdP metadata» o «SAML metadata» para obtener el archivo del paso 5. |

## Si la prueba no funciona

| Causa | Qué hacer |
|---|---|
| La URL de SSO y la URL de SLO están intercambiadas | Compare ambos campos en el proveedor con el paso 3. |
| Se subió el archivo equivocado | Haga clic en **Subir otro archivo de metadatos** y elija el archivo del proveedor. |
| La dirección de correo electrónico es distinta | Utilice la misma dirección para el usuario en DocBits y en el proveedor. |
| El usuario no está asignado | Dé al usuario acceso a DocBits en el proveedor. |

## Páginas relacionadas

* [Configurar el inicio de sesión único (SSO)](README.md)
* [Inicio de sesión solo mediante SSO](../../company-information/sso-only-sign-in.md)
* [Settings Assistant: qué puede hacer el chat](../../../settings-assistant/settings-assistant-chat.md)
