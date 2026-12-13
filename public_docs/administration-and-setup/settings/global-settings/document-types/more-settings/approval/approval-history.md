# Historial de aprobaciones

El historial de aprobaciones muestra cómo pasó un documento por el [flujo de aprobación](README.md): quién lo aprobó o rechazó, cuándo y con qué nota. Responde directamente en el documento a la pregunta de auditoría «¿quién liberó este documento?», sin tener que buscar en registros.

## Qué ven los usuarios

Con la opción activada, la pantalla de aprobación y la validación de campos ofrecen el historial de aprobaciones del documento. Es una línea de tiempo con una entrada por decisión:

* el nombre del revisor, con el grupo al que se asignó el documento,
* la fecha y la hora de la decisión,
* una etiqueta **Approved** o **Rejected** (los rechazos se muestran en rojo),
* la nota que introdujo el revisor, si la hay.

En un flujo con más de un aprobador, las entradas muestran la secuencia de decisiones. Un documento sin ninguna decisión muestra **No approval history available**.

## Activar el historial

1. Abra **Ajustes → Procesamiento de Documentos → Tipos de Documento**.
2. En la tarjeta del tipo de documento, por ejemplo **Factura**, seleccione el **icono de engranaje** para abrir **Más ajustes**.

   <figure><img src="../../../../../../.gitbook/assets/dbdc568-invoice-card-native-es-20261103.png" alt="Tarjeta completa Factura en español, marcada como Estándar, con el icono de engranaje a la derecha para Más ajustes"><figcaption><p>Abra «Más ajustes» en el tipo de documento cuyo flujo de aprobación desea revisar.</p></figcaption></figure>

3. Despliegue **Aprobación y rechazo** y active **Historial de aprobaciones**. El interruptor es independiente de **Aprobar antes de la exportación**, **Segunda aprobación** y **Sello de aprobación**, de modo que puede mostrar el historial sin sello y al revés.

   <figure><img src="../../../../../../.gitbook/assets/dbdc561-568-approval-panel-native-es-20261103.png" alt="Panel completo Aprobación y rechazo en español para Factura, con Historial de aprobaciones activado y el resto de ajustes sin modificar"><figcaption><p>El interruptor «Historial de aprobaciones» en la tarjeta Aprobación y rechazo.</p></figcaption></figure>

El ajuste se aplica a un tipo de documento. Decida quién puede ver las decisiones antes de activarlo, porque el historial es visible para los usuarios que pueden abrir la vista de aprobación del documento.

## Comprobar el resultado

Apruebe o rechace un documento de prueba de este tipo, abra su vista de aprobación y compare el historial con lo que hizo: revisor, hora y nota. Si no se ve ningún historial, compruebe el tipo de documento, el estado del flujo, el interruptor y los permisos de visualización.

**¿Quién ha decidido ya?** · [Aprobación y flujo](../../../../../../practice/50-cases.md#set-5)
