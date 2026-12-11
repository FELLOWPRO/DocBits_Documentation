# Configurar los tiempos de procesamiento de facturas

Con **Invoice processing times**, Company Brain puede explicar, para una sola factura, a dónde fue el tiempo de procesamiento: recepción, creación en el sistema, extracción, validación, aprobación, exportación y pago, cada uno con sus días. Esta página es para **administradores**. Tus usuarios encontrarán ejemplos de preguntas en [Solicitar en el chat una explicación de los tiempos de procesamiento de facturas](invoice-processing-times.md).

La función es un interruptor **por organización** y está **desactivada de forma predeterminada**.

{% hint style="info" %}
Hemos medido el comportamiento descrito aquí en nuestra instalación de pruebas DocBits Local el 28 de noviembre de 2026. Cómo se comporta la función con tus facturas y en tu entorno no se trata en esta página.
{% endhint %}

## Activarla

1. Abre **Company Brain** → **Ajustes** y elige la pestaña **Organisation**. Solo los administradores ven esta pestaña.
2. Desplázate hasta **Functions**.
3. Activa **Invoice processing times**.

El ajuste se aplica a toda la organización. En la interfaz en alemán el interruptor se llama **Rechnungs-Durchlaufzeiten**.

## Requisitos previos

* **Existen datos de facturas e historial en DocBits.** El asistente calcula los tiempos a partir del historial del documento, los datos de la factura y el momento de la importación. Los pasos para los que DocBits no tiene ningún registro se muestran como «not recorded». Esto puede afectar a la aprobación, la exportación y el pago de algunas facturas.
* **Para las condiciones contractuales: contratos en una base de conocimiento.** Una condición como el plazo de pago de un contrato marco la **lee el asistente de los contratos** de una base de conocimiento. No está almacenada como campo estructurado. Para facturas sin contrato, el asistente responde «no structured contract» y trabaja solo con los datos de la factura. Si tus usuarios quieren comparar los vencimientos del ERP con las condiciones contractuales, carga primero los contratos en una base de conocimiento. Consulta [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md).

## Quién ve qué facturas

La función sigue la **vista de suborganización del usuario que pregunta**. Las facturas de otras suborganizaciones no se encuentran: el asistente responde «no invoice found» y no da ninguna indicación de si la factura existe. Por eso, un usuario que informa de «no invoice found» para una factura que existe suele estar trabajando en otra suborganización.

## Qué comprobar tras activarla

1. Pregunta por **una factura conocida** mediante el número de factura o el ID de documento en **Chat** con el agente **Smart Reasoning**.
2. Compara cada paso y sus días con el historial de la factura en DocBits.
3. Comprueba una factura sin contrato: debes ver «no structured contract».
4. Comprueba una factura con contrato: si la condición contractual y el vencimiento del ERP difieren, el asistente señala la contradicción.
5. Comprueba, como usuario de **otra suborganización**, que la factura no se encuentra.

## Protección de datos

* El asistente trabaja con los datos de facturas y el historial de **tu organización** y solo para las facturas que el usuario que pregunta puede ver.
* Las condiciones contractuales se leen de los contratos de una base de conocimiento. Comprueba quién puede abrir esa base de conocimiento antes de incluir en ella contratos.

## Límites de esta fase

* **Sin importes.** La función explica tiempos, no sumas. Falta el importe de un descuento por pronto pago; un plazo de descuento incumplido solo puede reconocerse a través de los días.
* **Una factura por pregunta.** Una evaluación de muchas facturas está prevista y **no está disponible**.
* **Los pasos que no están registrados** aparecen como «not recorded».
* **No se evalúa a la persona que aprueba.**
* **Días naturales**, redondeados: 8,83 días de aprobación se indican como 9 días.

Consulta también: [Solicitar en el chat una explicación de los tiempos de procesamiento de facturas](invoice-processing-times.md), [Tareas y dónde encontrarlas](tasks-and-where-to-find-them.md) y [Qué puede y qué no puede hacer](what-it-can-and-cannot-do.md).
