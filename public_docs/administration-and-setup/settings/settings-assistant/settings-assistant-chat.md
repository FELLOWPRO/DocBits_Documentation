# Settings Assistant: qué puede hacer el chat

El chat del [Settings Assistant](README.md) responde a preguntas sobre sus ajustes, le avisa cuando una importación deja de funcionar y, con su confirmación, cambia un ajuste por usted. Le ahorra buscar en el menú Settings cuando sabe **qué** quiere pero no **dónde** está el ajuste, o cuando se pregunta **por qué** algo no ocurre.

{% hint style="warning" %}
El asistente puede cambiar ajustes de su organización en producción, incluido desactivar tipos de documento y eliminar un campo o una conexión de importación. Nunca cambia nada por sí solo: siempre ve una vista previa y confirma primero. Lea la vista previa con atención, sobre todo los valores **current → proposed**. Consulte [Cambiar ajustes de forma segura](#cambiar-ajustes-de-forma-segura).
{% endhint %}

## Qué puede hacer

| Usted quiere… | Ejemplo | Qué obtiene |
|---|---|---|
| Encontrar un ajuste | "¿Dónde encuentro los ajustes de importación por correo electrónico?" | La ruta (por ejemplo Settings / Import) y un botón **Open setting** que salta al ajuste y lo resalta |
| Entender un ajuste | "¿Cómo activo la detección de códigos de barras?" | Una breve explicación de cada ajuste coincidente: cuándo activarlo y cuándo dejarlo desactivado |
| Comprobar su configuración | "¿Por qué no está activa la coincidencia con la OC?" | El valor actual de cada ajuste relacionado en su organización (**Current: On** o **Current: Off**) y cuál le bloquea |
| Detectar una importación averiada | Una tarjeta roja en la parte superior del panel | Qué buzón o conexión FTP falla, con qué frecuencia y un posible motivo |
| Cambiar un ajuste de forma segura | **Switch off** en un buzón con fallos de una tarjeta de aviso | Una vista previa del cambio. No se guarda nada hasta que usted confirme. |
| Aprender una página | **Watch video explanation** | Un vídeo breve de la página en la que está (solo páginas seleccionadas) |

## Hacer preguntas

Escriba una pregunta en el campo de la parte inferior ("Ask a question about your settings…") y pulse **Enter**. El asistente muestra lo que está haciendo ("Reading configuration…", "Searching documentation…", "Writing answer…") y puede detenerlo en cualquier momento con **Stop**.

Cuando abre el panel en una página de ajustes, le saluda **para esa página** y ofrece tres preguntas que encajan con ella. Haga clic en una pregunta y se envía de inmediato. Durante una conversación, el chip **Help with this page** permanece en la parte inferior y pregunta "What can I configure on this page?".

| Página | Preguntas de ejemplo |
|---|---|
| Company Information | "How do I change our company address?", "Where do I upload our logo?", "Which domains are registered for our organization?" |
| Import | "Is email import active for us?", "Which email address do we send documents to?", "How do I set up an FTP or SFTP import?" |
| Classify & Extract | "Which AI model is used for extraction?", "Is splitting documents on barcodes active for us?", "Can I use a different AI model for one supplier?" |
| Users | "How do I invite a new user?", "How do I make a user an administrator?", "How do I deactivate a user?" |
| Settings overview | "How do I enable barcode detection?", "Why isn't PO matching active?", "Where do I find the email import settings?" |

### Elegir un experto

El botón junto al campo de pregunta muestra **Automatic** hasta que elige un experto. Haga clic en él para abrir **Choose an expert**:

| Experto | Cubre |
|---|---|
| Automatic | Según su pregunta |
| DocBits Table Expert | Filas, columnas y entrenamiento |
| PO-Matching | Pedidos de compra y recepciones |
| Export | Errores, mapeo e Infor IDM |
| Touchless & readiness | Reducir los pasos manuales |
| Rules & scripts | Diseñar y probar la validación |
| Document types & fields | Reconocimiento, diseño y campos obligatorios |

Elija un experto cuando ya conozca el área sobre la que pregunta; con **Automatic** el asistente decide a partir de su pregunta. Mientras hay un experto seleccionado y la conversación está vacía, el panel ofrece una pregunta sugerida para ese experto. El experto permanece seleccionado para las preguntas que envíe hasta que vuelva a **Automatic** o inicie una nueva conversación. Mientras se está generando una respuesta, el selector no está disponible.

### Ejemplo: encontrar un ajuste

Usted pregunta **"How do I change our company address?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-company-address-es.png" alt="El asistente responde con la ruta a la dirección de la empresa y un botón Open setting"><figcaption><p>La respuesta nombra el lugar; la tarjeta da la ruta exacta y un botón <strong>Open setting</strong>.</p></figcaption></figure>

Haga clic en **Open setting**: DocBits abre la página, se desplaza hasta el ajuste y lo resalta durante unos segundos.

### Ejemplo: entender un ajuste que tiene varios nombres

Usted pregunta **"How do I enable barcode detection?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-barcode-es.png" alt="El asistente explica los tres ajustes de códigos de barras y cuándo activar cada uno"><figcaption><p>Cuando una palabra encaja con varios ajustes, el asistente enumera cada uno con <strong>Enable when</strong> y <strong>Leave off when</strong>.</p></figcaption></figure>

"Detección de códigos de barras" puede significar tres ajustes distintos, así que el asistente pregunta _Did you mean: QR Code Extraction, Barcode Assignment, or Split Document on Barcode?_ y explica cada uno:

* **QR Code Extraction**: lee automáticamente códigos de barras y códigos QR admitidos durante el procesamiento. Actívelo cuando sus documentos lleven códigos útiles.
* **Barcode Assignment**: permite a un revisor asignar manualmente a campos los valores de códigos de barras decodificados durante la validación. Necesita que la extracción detecte primero el código y no hace que el procesamiento sea touchless.
* **Split Document on Barcode**: divide un archivo cargado en documentos separados en las páginas separadoras. Úselo solo cuando los códigos separadores sean fiables.

### Ejemplo: averiguar por qué algo no ocurre

Usted pregunta **"Why isn't PO matching active?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-po-matching-es.png" alt="El asistente muestra el valor actual de cada ajuste de la coincidencia con la OC"><figcaption><p>Ante una pregunta de tipo "por qué", el asistente lee su configuración y muestra cada ajuste con su valor <strong>Current</strong>.</p></figcaption></figure>

En este ejemplo, PO Matching está **On** para los cuatro tipos de documento y el ajuste **Auto export if PO matched 100%** está **Off**, de modo que la coincidencia y la exportación automáticas no se ejecutan. Cada tarjeta muestra **Current: On / Off** y un botón **Open setting**, para que pueda corregirlo de inmediato. Para las reglas y tolerancias de coincidencia, consulte [Reglas de coincidencia de órdenes de compra](../global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md). Para ver por qué no coinciden los documentos de un proveedor, abra [Touchless Intelligence: Diagnóstico de la coincidencia con la OC](../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### Ejemplo: reglas de validación personalizadas

En **Settings → Document Types → Custom Validation Rules**, el panel sugiere preguntas para esa página, como **Which validation rules exist for this document type?** y **What happens when a validation rule fails?**

<figure><img src="../../../.gitbook/assets/settings-assistant-in-custom-validation-rules-es.png" alt="La página Custom Validation Rules con la lista de reglas en el centro y el Settings Assistant con tres preguntas sugeridas a la derecha"><figcaption><p>La página <strong>Custom Validation Rules</strong> con el asistente a la derecha.</p></figcaption></figure>

Use aquí el asistente para encontrar el ajuste correcto y para saber qué hace una regla. Para crear o cambiar una regla, trabaje en la propia página: consulte [Reglas de validación personalizadas](../global-settings/document-types/custom-validation-rules.md) y [Duplicar una regla de validación personalizada](../global-settings/document-types/duplicate-a-custom-validation-rule.md). No confunda **Custom Validation Rules** (reglas para los campos de un tipo de documento) con **E-Invoice Validation** (la comprobación de archivos XRechnung, ZUGFeRD y Factur-X).

### Enlaces y capturas de pantalla en las respuestas

* Las respuestas pueden contener enlaces **View documentation**. Solo apuntan a docs.docbits.com y se abren en una pestaña nueva. Aparecen cuando la búsqueda en la documentación está disponible para su entorno.
* Las respuestas pueden mostrar **capturas de pantalla** de la documentación. Haga clic en una miniatura para ampliarla.
* **Copy answer** (el pequeño icono de copiar junto a una respuesta) copia el texto.

Si una pregunta queda fuera del área de ajustes, o el asistente no encuentra nada al respecto en la información de DocBits de la que dispone, lo dice (_I can't find anything about … in the DocBits information available here_) y enlaza a la página más cercana. No adivina.

## Findings: el asistente le avisa

Cuando algo de su configuración ha dejado de funcionar, aparece una **tarjeta roja** en la parte superior del panel. No tiene que preguntar. El asistente vuelve a comprobarlo cada vez que abre el panel y cada vez que vuelve a la pestaña del navegador.

<figure><img src="../../../.gitbook/assets/settings-assistant-finding-expanded-es.png" alt="Una tarjeta de aviso expandida que muestra un buzón desactivado tras tres intentos fallidos"><figcaption><p>Un aviso expandido: el buzón, su estado (<strong>Switched off</strong>), el número de intentos fallidos y el motivo.</p></figcaption></figure>

Actualmente hay dos comprobaciones:

| Comprobación | Título de la tarjeta | Qué cuenta |
|---|---|---|
| Importación de correo electrónico | "Email import: 1 mailbox affected" | Buzones con inicios de sesión fallidos |
| Importación FTP | "FTP import: 2 connections affected" | Conexiones con intentos fallidos de conexión o de inicio de sesión |

Cada tarjeta tiene tres botones:

* **Show errors** (después **Hide**) enumera hasta diez buzones o conexiones afectados con el estado (**Switched off** o **Retrying**), el número de intentos fallidos y el motivo.
* **Open import settings** abre **Settings → Import**.
* **Help me fix this** inicia un chat en el que el asistente le guía por el motivo.

La línea de resumen le indica la gravedad: _Switched off: nothing is being imported from here._ significa que no llega nada; _Still being retried, but imports are probably failing._ significa que DocBits sigue intentándolo pero el inicio de sesión no funciona; una mezcla de ambos se muestra, por ejemplo, como _1 switched off, 2 still being retried._

### Motivos que puede ver

| Motivo mostrado | Qué hacer |
|---|---|
| Sign-in blocked by policy (por ejemplo, autenticación básica desactivada o se requiere una contraseña de aplicación/MFA) | Pida a su administrador de correo una contraseña de aplicación o cambie el buzón a autenticación moderna |
| Sign-in rejected (check username and password) | La contraseña cambió. Introduzca la nueva en los ajustes de importación |
| Mailbox or path not found | El buzón se renombró o se eliminó. Compruebe la dirección o la carpeta |
| Server not reachable | Compruebe el nombre del servidor y su cortafuegos |
| Timeout while connecting | El servidor es lento o está bloqueado. Inténtelo de nuevo más tarde |
| Certificate or TLS connection failed | Compruebe el ajuste de cifrado y el certificado del servidor |
| Reason could not be determined | Abra los ajustes de importación y pruebe la conexión |

### Desactivar o eliminar una conexión con fallos

En una fila expandida puede usar **Switch off** (solo se muestra mientras la conexión está activada) o **Delete**. Ambos piden confirmación primero. Tras **Switch off** aparece una línea de resultado con un botón **Undo**. **Delete es permanente**: _It is removed permanently and cannot be undone_, y la línea de resultado no tiene **Undo**. Si otra persona cambió el buzón entretanto, verá _This mailbox was changed in the meantime. Please check it and try again._ y no se cambia nada.

## Cambiar ajustes de forma segura

El asistente nunca cambia nada por sí solo. Cada cambio sigue los mismos pasos:

1. **Preview**: ve el ajuste, su alcance (**Organization**) y el valor **current → proposed**. Todavía no se guarda nada.
2. **Su confirmación**: hace clic en **Confirm** (o **Yes**). Solo un administrador de la organización puede hacerlo.
3. **Línea de resultado**: el chat muestra **Changed: (setting) → (value)**.
4. **Undo**: cuando un cambio se puede deshacer, un botón con cuenta atrás (por ejemplo "14 min left") le permite revertirlo durante 15 minutos. El cambio también queda registrado en el log.

Si el valor cambió desde que abrió el diálogo, verá _This setting changed since you opened this dialog. Preview it again._ y no se aplica nada.

**Ejemplo (ilustrativo).** Una tarjeta de recomendación para **Auto export if PO matched 100%** muestra un botón **Apply** junto a **Open setting**. Usted hace clic en **Apply**; el diálogo **Apply this change?** muestra _Current: Off → Proposed: On_; usted hace clic en **Confirm**; aparece **Setting updated.** con un botón **Undo**. Las tarjetas sin botón **Apply** son solo de navegación: use **Open setting** y cambie usted mismo el valor.

### Qué puede cambiar el asistente

| Cambio | Solicitud de ejemplo (ilustrativa) |
|---|---|
| Un único ajuste de la organización (**Apply** en una recomendación) | "Switch on automatic PO match and export" |
| Activar o desactivar tipos de documento | "Deactivate document type Delivery Note" |
| Renombrar un grupo de acceso | "Rename the group Buyers to Purchasing" |
| Modo de búsqueda de un campo de consulta (Auto o Manual) | "Search suppliers manually instead of automatically" |
| Eliminar un campo | "Delete the field Cost Center" |
| Crear una regla de validación inactiva a partir de un catálogo | Abra **Custom Validation Rules** y describa la comprobación |
| Crear una regla de transformación inactiva | "Create a rule that removes dashes from the supplier VAT number" |
| Desactivar o eliminar una conexión de importación | Use los botones de la tarjeta de aviso |

Desactivar un tipo de documento, eliminar un campo y eliminar una conexión de importación afectan al procesamiento en producción. Revise dos veces la vista previa. Eliminar una conexión de importación no se puede deshacer, y en los demás cambios no dé por supuesto que se ofrezca **Undo**.

### Borradores de reglas

Si pide una **regla de transformación**, el asistente muestra primero una **Rule preview**: el nombre de la regla y una frase sencilla ("Remove dashes from the supplier VAT number"), el destino (campo de cabecera, columna de una tabla, filas de una tabla, atributo del documento) y una prueba con documentos de muestra, por ejemplo **Applies to 4 of 5 samples** (las cifras son un ejemplo), con cada documento marcado como **Applies**, **Does not apply** o **Applies, no change**.

Con **Create rule** la guarda. La regla se crea **inactiva**: usted la activa después de comprobarla. Puede deshacer la creación durante 15 minutos; pasado ese tiempo, elimine la regla en la lista de reglas.

## Guías paso a paso

Para tareas más grandes, el asistente le guía paso a paso:

* [Rescatar exportaciones fallidas](rescue-failed-exports.md): `/export`
* [Go-live paso a paso](go-live-step-by-step.md): `/golive`
* [Mejorar un proveedor](improve-a-supplier.md): `/suppliers`
* [Llevar la configuración a otra organización](bring-settings-to-another-organisation.md): `/transport`
* [¿Por qué no puedo ver o cambiar un documento?](ask-for-document-access.md): para todos los usuarios, en el panel y en el documento

## Explicaciones en vídeo

En páginas seleccionadas (actualmente **Layouts**, **Users** y **Sub-Organizations**) el asistente ofrece **Watch video explanation**. El vídeo se reproduce en el panel, tiene subtítulos y una transcripción (**Show transcript**) y usa su idioma cuando existe una versión.

## Límites y mensajes

Una pregunta puede tener hasta 4000 caracteres, una conversación conserva los últimos 50 turnos en su navegador y se pueden crear como máximo 10 reglas por hora mediante el asistente.

| Mensaje | Significado |
|---|---|
| Too many requests. Please wait a moment. | Envió muchas preguntas seguidas. **Retry** se activa tras una breve espera. |
| Available to administrators only. | Su cuenta no es administrador de la organización. |
| The assistant is temporarily unavailable. | Inténtelo de nuevo en unos minutos. |
| The assistant is taking too long to respond. | La respuesta no empezó a tiempo. Haga clic en **Retry**. |
| Something went wrong. Please try again. | Un error general. El **Error ID** se puede copiar para el soporte. |
| The assistant is being set up | La función todavía no está disponible en su entorno. |
| You've switched organizations — this response no longer applies here. | Cambió de organización mientras había una respuesta o un cambio abierto. |

## Consejos

* Pregunte **una cosa cada vez**. "Where is the email import and is it on?" funciona mejor como dos preguntas.
* Diga **lo que quiere lograr**, no el nombre de un ajuste. "I want invoices to be exported without anyone looking at them" encuentra los ajustes correctos.
* ¿No está seguro? Utilice **Open setting** y mire la página.

## Páginas relacionadas

* [Settings Assistant](README.md)
* [Panel de Análisis](../../analytics-dashboard/README.md)
* [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md)

**¿Cómo reviso una propuesta de cambio?** · [Operación y entrega](../../../practice/50-cases.md#set-9) · [Administración de la organización · cambiar la extracción de códigos QR](../../../practice/50-cases.md#chat-5)
