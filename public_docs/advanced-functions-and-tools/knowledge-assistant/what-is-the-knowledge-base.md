# ¿Qué es la base de conocimiento de DocBits?

La **base de conocimiento de DocBits** es tu propia biblioteca dentro de Company Brain. Subes documentos y el asistente responde a las preguntas exactamente a partir de esos documentos. Cada respuesta indica el documento del que procede y un clic abre ese documento junto a la respuesta, en el lugar donde se encontró la información.

<figure><img src="../../.gitbook/assets/knowledge-base-overview-es.png" alt="Resumen en tres columnas: añadir documentos, hacer preguntas, comprobar la fuente. Cada columna muestra tres pasos."><figcaption><p>La base de conocimiento en tres pasos: los documentos entran, preguntas con palabras normales y cada respuesta muestra su fuente.</p></figcaption></figure>

## En resumen

* **Qué es:** una colección de tus propios documentos en la que el asistente puede buscar. Puedes crear varias bases de conocimiento, por ejemplo una por tema o departamento.
* **Para qué sirve:** encontrar información en contratos, políticas, albaranes y otros documentos haciendo una pregunta en lugar de buscar entre archivos.
* **Cómo funciona:** DocBits lee cada documento, lo hace consultable y responde con el documento como fuente.
* **Qué no es:** un archivo, una herramienta de informes ni un órgano de decisión (véase más abajo).

## Qué puedes incluir

* **Archivos:** PDF, PDF escaneado, Word, Excel, Markdown, texto y fotos. La pantalla indica un máximo de 50 MB por archivo.
* **Carpetas completas:** se conserva la estructura de carpetas.
* **Texto que escribes tú:** con **Online Edit** escribes un documento Markdown directamente en la base de conocimiento.
* **Documentos que DocBits ya tiene,** por ejemplo facturas: usa **From DocBits** en lugar de subirlos de nuevo.

{% hint style="warning" %}
Todas las personas que pueden abrir una base de conocimiento pueden leer el contenido de los documentos que añadas, aunque no puedan abrirlos en DocBits. Añade solo documentos que puedan ver todos los lectores de la base de conocimiento.
{% endhint %}

## Qué ocurre con un documento

1. DocBits lo **lee**. Los PDF escaneados se leen mediante reconocimiento de texto.
2. El texto se **divide en secciones**. Puedes ver las secciones y corregirlas (**View Chunks**).
3. El documento pasa a ser **consultable**. La columna de estado muestra Completed, Failed o May be stuck.

Ordenas los documentos con carpetas y etiquetas, y puedes añadir hasta 20 campos propios por documento.

## Cómo se usa

1. Abre **Company Brain** → **Chat**, elige un agente y haz tu pregunta con tus propias palabras.
2. Lee la respuesta y haz clic en la referencia de la fuente situada debajo. El documento se abre junto a la respuesta, en el lugar donde se encontró la información.
3. Si la información no está en tus documentos, el asistente lo dice («no está en los documentos») en lugar de inventar un valor.

La respuesta sigue el idioma de tu pregunta, incluso cuando el documento está escrito en otro idioma.

## Qué no es

* **No es un archivo.** Tu archivo o sistema de gestión documental sigue siendo el lugar de los originales.
* **No sustituye los informes ni los paneles** de DocBits. Los totales, las listas y los filtros sobre muchos documentos proceden del panel de DocBits y de los campos extraídos.
* **No da asesoramiento jurídico** ni toma decisiones de aprobación, pago o cumplimiento.
* **No es un sistema validado.** Abre la fuente y comprueba el valor antes de decidir.

## Contexto técnico

Técnicamente, la base de conocimiento funciona con Retrieval-Augmented Generation (RAG): los documentos se dividen en secciones y se indexan; para cada pregunta se buscan las secciones más adecuadas y se entregan al modelo de lenguaje como base de su respuesta.

## Siguientes pasos

[Company Brain](README.md) · [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md) · [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md)
