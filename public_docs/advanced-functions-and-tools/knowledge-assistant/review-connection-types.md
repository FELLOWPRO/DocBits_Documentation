# Revisar los tipos de conexión

Cuando Knowledge Assistant lee tus documentos, puede construir un **grafo de conocimiento**: los elementos que encuentra (empresas, facturas, pedidos, contratos) y las **conexiones** entre ellos, por ejemplo «el proveedor emite la factura». La clase de una conexión, aquí «emite», se llama **tipo de conexión**.

Con **Find new connection types automatically** activado, el asistente propone también tipos de conexión que nadie había indicado de antemano. Una propuesta no cambia nada hasta que decides: sus conexiones permanecen **ocultas** y no se usan en la búsqueda ni en el chat. Apruebas, modificas o rechazas cada tipo, y puedes deshacer tus decisiones.

{% hint style="info" %}
Todos los ejemplos de esta página utilizan **datos de demostración inventados**: empresas, números de documentos y pedidos ficticios. No son datos de clientes.
{% endhint %}

## Activarlo

1. Abre la base de conocimiento y elige su **configuración** (el símbolo de engranaje junto a las pestañas **Documents** y **Graph**).
2. Abre **Knowledge Graph** y activa **Find new connection types automatically**.

El ajuste se aplica a los documentos que se lean **a partir de ahora**. Si está desactivado, las conexiones se adoptan sin revisión, como hasta ahora. Las conexiones que ya existen no cambian al activarlo.

## Abrir la revisión

Necesitas el derecho de **editar** la base de conocimiento. Abre la pestaña **Graph**. Junto a la línea «Showing all … entities» aparece un botón con **N suggestions to review**. Si no hay nada pendiente, dice **Manage connection types**, de modo que aun así puedes consultar los tipos aprobados y rechazados.

<figure><img src="../../.gitbook/assets/ka-ontology-review-list-en.png" alt="Pestaña Graph de una base de conocimiento con el panel Review connection types a la derecha: pestañas To review, Approved y Rejected, y una lista de tipos de conexión propuestos con el número de conexiones y un ejemplo de cada uno"><figcaption><p>El panel Review connection types junto al grafo. Cada tipo muestra cuántas conexiones tiene y un ejemplo. La captura muestra la interfaz en inglés.</p></figcaption></figure>

## Tres listas

| Lista | Qué contiene | Qué significa para la búsqueda y el chat |
| --- | --- | --- |
| **To review** | Tipos que el asistente ha encontrado y sobre los que nadie ha decidido todavía | Sus conexiones permanecen ocultas hasta que decidas |
| **Approved** | Tipos que has aprobado y los tipos que ya figuran en la configuración de la base de conocimiento | Visibles en todas partes |
| **Rejected** | Tipos que has rechazado | Ocultos. No se vuelven a proponer hasta que los restablezcas |

Cada pestaña muestra su número. Cuando hay muchos tipos aparece un cuadro de búsqueda. Cada lista muestra como máximo los 100 tipos más frecuentes.

## Decidir sobre un tipo propuesto

Haz clic en un tipo de **To review**. Verás conexiones de ejemplo, cada una con el pasaje del documento en el que se encontró y el nombre del documento. Elige uno de los tres botones:

* **Approve.** El tipo pasa a los aprobados. Sus conexiones se hacen visibles en la búsqueda y en el chat.
* **Change …** Abre un pequeño formulario con dos opciones:
  * **Give it another name.** Aprueba el tipo con el nombre que elijas. Los hallazgos futuros con el nombre antiguo se asignan automáticamente al nuevo.
  * **It is the same as …** Indica que el tipo significa lo mismo que un tipo aprobado que ya existe (el asistente preselecciona uno parecido cuando lo encuentra). Las conexiones pasan a ese tipo y los hallazgos futuros también se asignan a él.
* **Reject.** Las conexiones permanecen ocultas y el tipo no se vuelve a proponer.

Después de una decisión, la revisión pasa al tipo siguiente, de modo que puedes recorrer la lista con un clic por tipo.

Si hay muchos tipos pendientes, **Approve all found more than once** aprueba de una vez todos los tipos que tienen al menos dos conexiones. El botón muestra a cuántos tipos afecta antes de que hagas clic.

## Deshacer

Después de una decisión, una línea verde indica lo que ha ocurrido y ofrece **Undo**. También puedes cambiar de opinión más tarde desde otra lista:

* En **Approved**, elige **Change …** para renombrar un tipo o fusionarlo con otro tipo aprobado, o elige **Take approval back**. El tipo vuelve a **To review** y sus conexiones se ocultan de nuevo.
* En **Rejected**, elige **Restore**. El tipo vuelve a **To review**.

<figure><img src="../../.gitbook/assets/ka-ontology-approve-undo-en.png" alt="Panel Review connection types con el mensaje de que un tipo se ha aprobado y ya es visible en la búsqueda y en el chat, con el enlace Undo"><figcaption><p>Después de una decisión, el panel indica qué ha cambiado y ofrece Undo. La captura muestra la interfaz en inglés.</p></figcaption></figure>

{% hint style="warning" %}
**Una fusión no se deshace con un solo clic.** Después de **It is the same as …**, las conexiones se trasladan al otro tipo. Si tienes dudas, usa **Give it another name** o **Reject**; ambas opciones se pueden revertir.
{% endhint %}

## Eliminar definitivamente

Un tipo rechazado conserva sus conexiones ocultas para que puedas restablecerlo. **Delete for good** en la lista **Rejected** elimina esas conexiones de forma definitiva, tras una confirmación que indica cuántas conexiones se eliminan. El tipo sigue rechazado hasta que lo restablezcas. Este es el único paso que no se puede deshacer.

<figure><img src="../../.gitbook/assets/ka-ontology-rejected-en.png" alt="La pestaña Rejected con un tipo rechazado, su conexión de ejemplo y los botones Restore y Delete for good"><figcaption><p>Un tipo rechazado con Restore y Delete for good. La captura muestra la interfaz en inglés.</p></figcaption></figure>

## Qué significa «oculta»

Las conexiones ocultas no se utilizan cuando el asistente busca en el grafo de conocimiento y no forman parte de las respuestas a tus preguntas. En la imagen del grafo, las conexiones del tipo que estás viendo se dibujan como **líneas discontinuas**, para que veas por dónde discurren. Las conexiones ocultas se conservan; solo se dejan fuera hasta que las apruebes.

## Preguntas frecuentes

| Pregunta | Respuesta |
| --- | --- |
| Lo he activado, pero no veo sugerencias. | El ajuste se aplica a los documentos que se lean a partir de ahora. Carga documentos nuevos o procesa de nuevo los existentes. Las sugerencias aparecen cuando el asistente encuentra un tipo de conexión que aún no está en tu lista. |
| Dos tipos significan lo mismo («emite» y «emitió»). | Abre uno, elige **Change …** y después **It is the same as …**. |
| He aprobado un tipo por error. | Elige **Undo** en la línea verde, o **Take approval back** en la lista **Approved**. |
| ¿Puede ver la revisión alguien sin derecho de edición? | No. La revisión es para las personas que pueden editar la base de conocimiento. |
| ¿Qué ocurre con un tipo rechazado cuando llegan documentos nuevos? | Las conexiones nuevas de ese tipo no se almacenan, y el tipo no se vuelve a proponer hasta que lo restablezcas. |

Consulta también [Elegir de dónde procede una conexión](set-connection-source.md) para permitir un tipo de conexión solo desde determinadas fuentes, y [Modelos, límites y glosario](models-limits-glossary.md).
