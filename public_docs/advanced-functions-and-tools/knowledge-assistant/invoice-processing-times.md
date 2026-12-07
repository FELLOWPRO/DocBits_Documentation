# Solicitar en el chat una explicación de los tiempos de procesamiento de facturas

Si una factura se pagó tarde, Company Brain puede decirte **a dónde fue el tiempo**. Preguntas por una sola factura y el asistente explica el tiempo de procesamiento paso a paso, con los días de cada paso. Construye la respuesta a partir del historial del documento, los datos de la factura y el momento de la importación.

{% hint style="info" %}
Esta función es opcional y está **desactivada de forma predeterminada**. Un administrador la activa por organización (consulta [Configurar los tiempos de procesamiento de facturas](invoice-processing-times-setup.md)). Si el asistente no te da una cronología, pregunta a tu administrador si **Invoice processing times** está activado.
{% endhint %}

{% hint style="info" %}
Los ejemplos de esta página utilizan **facturas de demostración inventadas**. Hemos medido el comportamiento descrito aquí en nuestra instalación de pruebas DocBits Local el 28 de noviembre de 2026. Cómo se comporta la función con tus facturas y en tu entorno no se trata en esta página.
{% endhint %}

## Qué obtienes

Para una factura, el asistente explica el tiempo de procesamiento en estos pasos, cada uno con su número de días:

1. **Recepción**: la fuente y la marca de tiempo en la que llegó la factura.
2. **Creación en el sistema**
3. **Extracción**
4. **Validación**
5. **Aprobación**
6. **Exportación**
7. **Pago**

Si un contrato contiene un plazo de pago (por ejemplo, en un contrato marco), el asistente lo compara con el vencimiento de tu ERP y señala una contradicción si la hay. Consulta [Condiciones contractuales](#contract-terms).

## Cómo preguntar

1. Abre **Company Brain** → **Chat**.
2. Elige el agente **Smart Reasoning** debajo del campo de entrada. Consulta [Elegir el agente adecuado](choose-the-right-agent.md).
3. Pregunta por una factura e indica el **número de factura** o el **ID de documento**.

Ejemplos de preguntas:

* «¿Por qué se pagó tarde la factura DEMO-UC1-R09?»
* «¿A dónde fue el tiempo con la factura DEMO-UC1-R09?»
* «¿Cuántos días tardó la aprobación de la factura DEMO-UC1-R09?»
* «¿Se incumplió el plazo de descuento en la factura DEMO-UC1-R09?»

El asistente necesita **una factura**. Esta función no responde a una pregunta sobre muchas facturas a la vez («¿Qué facturas se pagaron tarde este mes?»). Consulta [Límites](#limits).

## Ejemplo de respuesta

Los valores proceden de la factura de demostración inventada DEMO-UC1-R09. La redacción de una respuesta varía de un caso a otro; lo que puedes tener por seguro es que cada paso lleva sus días.

> **La factura DEMO-UC1-R09 se pagó con 6 días de retraso.**
>
> * De la recepción al pago: **20 días** en total, frente a un plazo de pago de 14 días netos.
> * Recepción: 10 días.
> * Aprobación: 9 días.
> * Pago: 1 día.

Cómo leerlo: las partes más largas fueron los primeros 10 días y los 9 días de aprobación. Estos dos pasos explican la mayor parte del retraso. Abre la factura en DocBits para ver el historial que hay detrás de cada paso.

<a href="#contract-terms" id="contract-terms"></a>

## Condiciones contractuales

Las condiciones de un contrato, por ejemplo el plazo de pago de un contrato marco, las **lee el asistente de los contratos de una base de conocimiento**. No están almacenadas como campos estructurados.

* Si el contrato y el vencimiento del ERP **se contradicen**, el asistente nombra ambos valores.
* Para una factura **sin contrato** ves «no structured contract». El asistente trabaja entonces solo con los datos de la factura.

## Qué significa «not recorded»

Algunos pasos no están registrados en el sistema para todas las facturas, por ejemplo la aprobación, la exportación o el pago. El asistente no adivina un valor para un paso así. Escribe **«not recorded»**. Eso significa: DocBits no tiene ninguna marca de tiempo para este paso, no que el paso no haya tardado nada.

## Por qué aparece «no invoice found»

Solo ves las facturas de **tu propia vista**. Si tu usuario trabaja en una suborganización, las facturas de otras suborganizaciones **no se encuentran**. El asistente responde entonces «no invoice found» y no dice si la factura existe en otro lugar. Si esperas que la factura exista, comprueba el número de factura y pregunta a tu administrador en qué organización estás trabajando.

<a href="#limits" id="limits"></a>

## Límites

* **Sin importes.** El asistente explica tiempos, no sumas. Por ejemplo, falta el importe de un descuento por pronto pago. Un plazo de descuento incumplido solo puede reconocerse a través de los días.
* **Una factura por pregunta.** Todavía no existe una evaluación de muchas facturas (por ejemplo, el tiempo medio de procesamiento por proveedor). Está prevista, pero no está disponible.
* **No se evalúa a la persona que aprueba.** Ves cuánto tardó la aprobación, no quién aprobó.
* **Días naturales.** Todos los días son días naturales, incluidos fines de semana y festivos.
* **Valores redondeados.** El asistente redondea. Por ejemplo, una aprobación de 8,83 días se indica como 9 días.

## Mensajes que puedes ver

| Mensaje | Qué significa | Qué hacer |
| --- | --- | --- |
| no invoice found | No existe en tu vista ninguna factura con este número o ID, o pertenece a otra suborganización. | Comprueba el número o el ID. Pregunta a tu administrador en qué organización estás trabajando. |
| not recorded (en un paso) | DocBits no tiene ninguna marca de tiempo para este paso. | Abre la factura y comprueba su historial. |
| no structured contract | No hay ninguna condición contractual disponible para esta factura. | No hace falta nada; el asistente trabaja solo con los datos de la factura. |

Consulta también: [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md), [Elegir el agente adecuado](choose-the-right-agent.md) y [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md).
