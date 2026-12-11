# Configurar la conciliación de unidades de medida

Con **Unit of measure reconcile**, Company Brain puede explicar, para una sola factura, por qué la cantidad, la unidad o el precio no coinciden con el pedido, la recepción de mercancías o el conocimiento de embarque. Compara los cuatro documentos línea por línea, los convierte a una unidad base e indica el factor de conversión con su fuente. Esta página es para **administradores**. Tus usuarios encontrarán ejemplos de preguntas en [Solicitar en el chat una explicación de las diferencias en unidades de medida](uom-reconcile.md).

La función es un interruptor **por organización** y está **desactivada de forma predeterminada**. Solo lee; no modifica documentos, unidades ni factores.

{% hint style="info" %}
Cómo se comporta la función con tus documentos y en tu entorno no se trata en esta página. Los ejemplos de la página para usuarios son documentos de demostración inventados cuyos valores se recalcularon en las pruebas automatizadas de la función.
{% endhint %}

## Activarla

1. Abre **Company Brain** → **Ajustes** y elige la pestaña **Organisation**. Solo los administradores ven esta pestaña.
2. Desplázate hasta **Functions**.
3. Activa **Unit of measure reconcile**.

El ajuste se aplica a toda la organización. En la interfaz en alemán el interruptor se llama **Mengeneinheiten-Abgleich**.

## Requisitos previos

El asistente solo puede comparar lo que existe en DocBits.

* **Factura.** La factura está en DocBits con su tabla de líneas extraída (número de artículo, cantidad, unidad, precio unitario, importe neto).
* **Pedido.** El pedido está disponible en DocBits, por ejemplo mediante la sincronización con el ERP o una importación. La factura debe indicar el número de pedido, o bien la factura del ERP debe contenerlo.
* **Recepción de mercancías y conocimiento de embarque.** Las recepciones de mercancías y los datos del conocimiento de embarque están disponibles en DocBits, por ejemplo mediante la sincronización con el ERP o una importación. Sin recepción de mercancías, el asistente muestra una laguna y trabaja con la unidad base del maestro de artículos, si la hay.
* **Maestro de artículos con unidad base y factor.** La línea del pedido lleva la unidad base y el factor de conversión del artículo. Es la fuente de un factor en la que más se confía. Sin ella, el asistente deduce un factor de la entrega o utiliza la tabla estándar de peso y volumen.
* **Tolerancias en el tipo de documento INVOICE.** Si quieres tolerancias propias para la cantidad y el precio unitario, configúralas en los ajustes de PO match del tipo de documento **INVOICE** y activa allí la tolerancia. Sin una tolerancia configurada se aplica el valor estándar.

## Qué comprobar antes y después de activarla

1. **Calidad de los datos maestros.** Un factor ausente da lugar a **«factor not determinable»**, y un factor que se deduce solo de la recepción de mercancías da lugar a **«not verifiable»**. Comprueba la unidad base y el factor de los artículos por los que preguntan tus usuarios. Un factor que contradice la tabla estándar (por ejemplo 1 gal = 4,54609 l) se notifica como **conflicto de factor** y no se compara nada con él.
2. **Tolerancias.** Comprueba qué tolerancias se aplican en tu organización. El asistente las lee igual que el PO match: la tolerancia del artículo y después el ajuste del tipo de documento INVOICE (solo si la tolerancia está activada allí) y, para el total, la tolerancia total del tipo de documento o los ajustes de redondeo. Si no se ha configurado ninguna de ellas, se aplica el **valor estándar** del 0,1 por ciento para la cantidad y el precio unitario y de 2,00 para el total. La respuesta lo marca como **«Standard»**.
3. **Probar con una factura conocida.** Pregunta en **Chat** con el agente **Smart Reasoning** por una factura cuyo pedido, recepción de mercancías y conocimiento de embarque conozcas. Compara la cantidad, la unidad, el factor y su fuente con los documentos de DocBits.
4. **Probar una factura que coincide.** Una factura sin diferencias no debe mostrar ninguna desviación.
5. **Probar como usuario de otra suborganización.** La factura no debe encontrarse.

## Quién ve qué facturas

La función sigue la **vista de suborganización del usuario que pregunta**. Las facturas de otras suborganizaciones no se encuentran: el asistente responde que no ha encontrado ninguna factura y no da ninguna indicación de si la factura existe. Los pedidos, las recepciones de mercancías y los conocimientos de embarque se leen dentro de la organización y de la suborganización de la factura. Por eso, un usuario que informa de «no invoice found» para una factura que existe suele estar trabajando en otra suborganización.

## Protección de datos

* El asistente trabaja con los datos de **tu organización** y solo para las facturas que el usuario que pregunta puede ver.
* La función **solo lee**. No escribe nada en DocBits ni en tu ERP.
* El texto de los documentos se reduce a **códigos**, por ejemplo números de artículo, unidades y números de documento. El texto libre, como descripciones, notas y nombres, no se transmite.
* La respuesta nombra los ID de documento como fuentes. Quien ve la respuesta ve estos ID.

## Límites de esta fase

* **Una factura por pregunta.** No existe una evaluación de muchas facturas.
* **Solo facturas.** Para otros tipos de documento, por ejemplo albaranes, la función no encuentra un punto de partida.
* **Como máximo 50 líneas de factura y 5 pedidos por pregunta.** La respuesta muestra lo que se dejó fuera («gaps»).
* **Las entregas parciales, las facturas parciales y las notas de crédito** no se valoran como desviación. Las líneas con cantidad o importe negativos no se comparan.
* **Divisa.** Si la divisa de la factura difiere de la del pedido o se desconoce, el precio y el total no son comparables.
* **Los números ambiguos,** como «12,500», no se adivinan ni se comparan.
* **Sin mantenimiento de factores.** La función no modifica factores, unidades ni tolerancias. Las sugerencias de corrección no forman parte de esta función.
* **El motivo de coincidencia** procede del registro del PO match. Si DocBits no registró nada para una línea, la respuesta dice «not logged».

Consulta también: [Solicitar en el chat una explicación de las diferencias en unidades de medida](uom-reconcile.md), [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md) y [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md).
