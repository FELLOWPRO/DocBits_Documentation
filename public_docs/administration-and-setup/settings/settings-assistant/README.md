# Settings Assistant

El **Settings Assistant** es un panel de chat dentro del área Settings. Usted hace una pregunta en lenguaje natural y el asistente lee la configuración de su organización, responde y le lleva directamente al ajuste correcto. También puede avisarle cuando algo de su configuración ha dejado de funcionar y, con su confirmación, cambiar un ajuste por usted. Además encuentra la página de ayuda correspondiente en docs.docbits.com.

Ayuda sobre todo cuando sabe **qué** quiere ("dejar de dividir documentos por códigos de barras") pero no **dónde** está el ajuste, o cuando se pregunta **por qué** algo no ocurre ("¿Por qué no está activa la coincidencia con la OC?").

<figure><img src="../../../.gitbook/assets/settings-assistant-panel-open-es.png" alt="El panel del Settings Assistant en el lado derecho del área Settings, con un saludo para la página actual, tres preguntas de ejemplo y el campo de preguntas"><figcaption><p>El Settings Assistant en la página Company Information: un saludo para la página actual, tres preguntas de ejemplo y el campo de preguntas.</p></figcaption></figure>

Qué puede preguntar y qué puede cambiar se describe en [Settings Assistant: qué puede hacer el chat](settings-assistant-chat.md).

## Quién puede usarlo

* El **administrador de la organización** activa o desactiva el asistente para toda la organización. Está **desactivado por defecto**.
* Una vez activado, cada administrador que pueda abrir **Settings** puede mostrar u ocultar el panel para sí mismo.
* Los cambios (aplicar una recomendación, desactivar o eliminar una conexión de importación, crear una regla) están limitados a los **administradores de la organización**. Los demás usuarios reciben el mensaje _Available to administrators only._

## Activarlo

1. Vaya a **Ajustes → Organización y acceso → Información de la empresa**.
2. Abra la sección **Assistants**.
3. Active **Enable the settings assistant**.

<figure><img src="../../../.gitbook/assets/settings-assistant-org-switch-es.png" alt="La sección Assistants de Información de la empresa con los interruptores del asistente de ajustes, del asistente de validación y de la locución explicativa"><figcaption><p>La sección Assistants. El asistente de ajustes tiene su propio interruptor; el asistente de validación y la locución explicativa son funciones independientes.</p></figcaption></figure>

Un mensaje breve confirma **Settings assistant enabled**. Mientras el interruptor está desactivado, el panel y su botón no aparecen en ningún sitio.

{% hint style="warning" %}
El **Validation assistant** de la misma sección es una función distinta. Explica los campos bloqueantes dentro de un documento y no puede cambiar ningún ajuste. Activar uno de los dos no afecta al otro.
{% endhint %}

## Abrir y cerrar el panel

En cada página del área Settings, un pequeño **botón de lámpara de genio** junto al campo de búsqueda de ajustes muestra u oculta el asistente.

<figure><img src="../../../.gitbook/assets/settings-assistant-in-company-settings-es.png" alt="La página Información de la empresa en Settings con la navegación de ajustes a la izquierda, la página en el centro y el panel del Settings Assistant a la derecha"><figcaption><p>El asistente se encuentra en el lado derecho de cada página de Settings. El botón para mostrarlo u ocultarlo es el icono de lámpara junto a <strong>Search Settings</strong>, en la parte superior de la navegación.</p></figcaption></figure>

* El panel recuerda su elección por usuario.
* En una pantalla ancha (1280 píxeles o más) se sitúa junto a la página y puede arrastrar su borde para cambiar el ancho. En una pantalla estrecha se abre como superposición; **Esc** o un clic fuera lo cierra.
* **New chat** (el icono de bocadillo en el encabezado) borra la conversación. La conversación sobrevive a una recarga de la página, pero no al cierre de la pestaña del navegador.

## Haga su primera pregunta

1. Abra **Settings** y vaya al área en la que necesita ayuda. Si el panel está oculto, seleccione el botón de lámpara.
2. Haga clic en una de las tres preguntas sugeridas para la página actual, o escriba su propia pregunta y pulse **Enter**. Por ejemplo: «¿Dónde puedo cambiar las reglas de validación de facturas?».
3. Lea la respuesta. Use **Open setting** para saltar al ajuste, o el enlace de documentación para ver el procedimiento completo.

Mencione el ajuste o la tarea que quiere completar. Si una respuesta no tiene una fuente útil, haga la pregunta más concreta o busque directamente en la [documentación de DocBits](https://docs.docbits.com/espanol).

## Qué sabe el asistente

* **Su configuración.** Lee los ajustes de su organización para responder a preguntas como «¿Está activa la importación por correo electrónico para nosotros?». No lee el contenido de las facturas que ha subido ni de otros documentos de negocio. Para buscar en ellos, use [Fulltext Search](../document-processing/module/fulltext-search.md).
* **Las páginas de ayuda públicas.** Los enlaces de documentación apuntan a docs.docbits.com. La búsqueda en la documentación utiliza las páginas de ayuda en **inglés** y **alemán**; cuando la interfaz de DocBits está en otro idioma, el asistente recurre a resultados en inglés, y la página enlazada muestra su propio idioma. Una página recién publicada puede tardar un poco en aparecer en el asistente.

## Solución de problemas

| Problema | Causa y solución |
|---|---|
| No hay botón de lámpara en el área Settings | El interruptor de la organización está desactivado. Un administrador de la organización lo activa en **Información de la empresa → Assistants**. |
| Falta la sección **Assistants** en Información de la empresa | Solo los administradores de la organización la ven. |
| El panel indica **The assistant is being set up** | La función todavía no está disponible en su entorno. |
| El panel está ahí, pero las respuestas dicen _Available to administrators only._ | Su cuenta no es administrador de la organización. |

## Páginas relacionadas

* [Settings Assistant: qué puede hacer el chat](settings-assistant-chat.md)
* [Información de la empresa](../global-settings/company-information/README.md)

**¿Por qué no veo la bombilla?** · [Conexiones y acceso](../../../practice/50-cases.md#set-4)
