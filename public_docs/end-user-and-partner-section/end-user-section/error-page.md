# Vista de errores

[Revise una factura en 5 minutos](../../practice/invoice-check.md) · [Diagnóstico por síntoma](../../practice/diagnosis.md) · [Estado del documento](dashboard/document-status.md)

Si falla el procesamiento, la vista **Error** permite consultar la etapa afectada, el mensaje y la excepción disponibles.

## Revisar los detalles

<figure><img src="../../.gitbook/assets/s150-error_2-es.png" alt="Secciones de mensaje y excepción sin un mensaje de error concreto."><figcaption><p>Secciones de mensaje y excepción sin un mensaje de error concreto.</p></figcaption></figure>

Este ejemplo explica la interfaz sin un error almacenado. Los textos `no message found` y `no exception found` no son un diagnóstico de un incidente. Para un fallo real, revise los mensajes disponibles y el flujo del documento.

## Acciones disponibles

<figure><img src="../../.gitbook/assets/s150-error_1-es.png" alt="Acciones de la vista de errores sin detalles de error almacenados."><figcaption><p>Acciones de la vista de errores sin detalles de error almacenados.</p></figcaption></figure>

| Acción | Uso |
| --- | --- |
| Reiniciar procesamiento | Repetir el procesamiento tras comprobar o corregir la causa. |
| Ver DocFlow | Consultar las etapas y sus estados. |
| Copiar detalles | Recopilar los datos técnicos disponibles. |
| Crear ticket | Preparar una solicitud de soporte. |

Los controles de documento y vista previa dependen de que el documento pueda cargarse. La antigua barra de herramientas PDF no es un componente fiable de esta vista.

Si el error vuelve a aparecer, facilite a soporte el ID del documento, el mensaje exacto, la hora y las comprobaciones realizadas. Revise los detalles antes de compartir información confidencial.
