# Activar y controlar la búsqueda web

> En Ajustes, Organización, Funciones ve el estado. Activo significa que la organización permite la función. Con Desactivado, revise los requisitos previos. Aún no disponible significa que no puede activar la función aquí por ahora. En nuestro entorno de prueba, los modelos propios y los servicios MCP estaban activados. La búsqueda web, las fuentes de datos externas, el entorno de código y los canales aún no estaban disponibles. La visualización de un interruptor por sí sola no prueba una conexión utilizable. [Administración](administration.md)

Con la búsqueda web, Company Brain puede consultar **información pública en internet**. Un administrador la activa **por organización**. Está **desactivada de forma predeterminada**. Tus usuarios encontrarán cómo preguntar y leer los resultados en [Usar la búsqueda web en el asistente](web-search-use.md).

{% hint style="warning" %}
La búsqueda web es una función de **mejor esfuerzo** («best effort»). Los resultados son enlaces con un breve fragmento de texto de sitios web públicos. No están verificados y no sustituyen una consulta en un registro oficial.
{% endhint %}

{% hint style="info" %}
Hemos medido el comportamiento descrito aquí en nuestra instalación de pruebas DocBits Local el 28 de noviembre de 2026. Con qué fiabilidad funciona la búsqueda web en tu entorno no se trata en esta página.
{% endhint %}

## Activar la búsqueda web

1. Abre **Company Brain** → **Ajustes** y elige la pestaña **Organisation**. Solo los administradores ven esta pestaña.
2. Desplázate hasta **Functions**.
3. Activa **Web search**.

El ajuste se aplica a toda la organización. Si la búsqueda web está desactivada, el asistente indica al usuario que un administrador puede activarla en **Functions**.

El aviso de la pantalla dice: «The assistant may search the internet. Search queries leave DocBits.» Activa la búsqueda web solo si tu empresa lo permite.

## Búsqueda sin confirmación

En **Functions** hay un segundo interruptor, **Web search without confirmation**. Requiere que la búsqueda web esté activada y está desactivado de forma predeterminada.

* **Desactivado (predeterminado):** antes de cada búsqueda, el asistente muestra al usuario el texto de búsqueda y pide confirmación (**Send** o **Don't send**). Nada sale de DocBits hasta que el usuario confirma.
* **Activado:** un texto de búsqueda que procede de la pregunta del usuario se envía sin preguntar. Según el aviso de la pantalla, los textos de búsqueda que el propio asistente ha formulado siguen confirmándose siempre.

## Protección de datos

* **Sin números largos en el texto de búsqueda.** El asistente no puede escribir secuencias de números largas, como números de factura, números de cuenta o IBAN, en un texto de búsqueda. El texto de búsqueda se comprueba antes de enviarse. Si contiene caracteres o números que no se envían por motivos de protección de datos, la búsqueda no se envía y el usuario ve un mensaje.
* **Los textos de búsqueda no se registran.**
* **Los resultados web son contenido web no verificado** con una fuente. El asistente nombra la fuente; el usuario decide si se fía de ella.

## Proveedor y mejor esfuerzo

De forma predeterminada, la búsqueda web se ejecuta **a través de DocBits**. No necesitas ninguna clave ni cuenta con un proveedor de búsqueda.

* La búsqueda pasa por DocBits **sin clave**. Está marcada como **Best effort**: con consultas automatizadas puede bloquearse o ser imprecisa, y entonces una búsqueda no devuelve ningún resultado o uno deficiente.
* Un resultado consiste en un **enlace y un breve fragmento de texto**, no en el texto de la página.
* El proveedor no puede cambiarse en pantalla. El uso de tu propio proveedor de búsqueda con tu propia clave está **previsto**, pero **todavía no disponible** en la interfaz.

## Límites

* **Como máximo 3 búsquedas por pregunta.** Las búsquedas rechazadas (**Don't send**) no cuentan para las 3, hasta 10 rechazos.
* La búsqueda web se ejecuta en el modo Smart Reasoning y está desactivada en Quick Answer. Consulta [Elegir el agente adecuado](choose-the-right-agent.md).
* La búsqueda web **no es una consulta de registro** y **no ofrece asesoramiento jurídico**.

## Mensajes que pueden ver tus usuarios

| Mensaje | Qué significa | Qué puedes hacer |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | El interruptor está desactivado. | Activa **Web search** en **Functions**, si tu empresa lo permite. |
| The search text contains characters or numbers that are not sent for data protection reasons. | El texto de búsqueda contenía una secuencia de números larga u otros caracteres. | El usuario debe preguntar sin el número. |
| The web search was not sent because it was not confirmed. | El usuario eligió **Don't send** o no confirmó. | Nada; el usuario vuelve a preguntar. |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | El servicio de búsqueda no respondió o no devolvió nada. Esto puede ocurrir con una búsqueda de mejor esfuerzo. | El usuario lo intenta de nuevo más tarde. |
| Too many web searches in a short time. | El número de búsquedas está limitado. | El usuario espera un momento. |
| Web search is not allowed for this account. | La cuenta no puede usarla. | Comprueba los permisos de la cuenta. |

Consulta también: [Usar la búsqueda web en el asistente](web-search-use.md), [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md) y [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md).
