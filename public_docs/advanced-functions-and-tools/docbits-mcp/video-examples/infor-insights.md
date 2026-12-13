---
description: Conecte DocBits con Claude para preguntar por los datos de su ERP sincronizados, comparar pedidos con entregas y facturas, y crear gráficos e informes.
---

# Sus datos de ERP en Claude

Pida a Claude que compare lo que encargó, lo que llegó y lo que se facturó. Utiliza los registros del ERP sincronizados con DocBits, así que puede hacer un seguimiento de una diferencia de cantidad, solicitar los documentos de origen y convertir el resultado en un gráfico.

## Conectar DocBits con Claude

1. Añada DocBits MCP como conector personalizado en Claude. [Quick Connect](../quick-connect.md) indica el endpoint de su región y entorno. En una cuenta de Claude de empresa, puede que su administrador tenga que añadir antes el conector.
2. Conéctese con su inicio de sesión de DocBits y apruebe el acceso.
3. Inicie un nuevo chat con el conector DocBits activado. Pregunte a Claude qué datos puede leer y después pruebe con una pregunta sobre un pedido que conozca.

Claude utiliza los permisos de su cuenta de DocBits. Los registros del ERP por los que puede preguntar son los disponibles en DocBits.

## ERP Insights · Londres

Empiece con una orden de compra y pida a Claude que la compare con los albaranes de entrega y las facturas. Puede hacer un seguimiento de cualquier diferencia en la misma conversación y preguntar qué documentos utilizó.

*Idioma del vídeo · inglés*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.mp4" %}

[Ver con subtítulos en inglés](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.html)

> Compara la orden de compra [number] con sus albaranes de entrega y facturas. Muestra las cantidades de cada línea en un gráfico y explica las diferencias. Mantén separadas las unidades distintas y enumera los documentos que comparaste.

## Detectar problemas recurrentes de proveedores

También puede preguntar por un patrón entre pedidos:

> ¿Qué proveedores entregaron repetidamente menos de lo que pedimos? Compara los pedidos con los registros de entrega y las facturas. Muestra las diferencias por proveedor y enumera los registros que debo revisar.

Si sus registros incluyen fechas de entrega acordadas y fechas de recepción reales, pruebe:

> ¿Qué proveedores entregaron después de la fecha acordada? Muestra las entregas tardías en un gráfico. Enumera los registros en los que faltan fechas para que sepa qué no pudiste verificar.

## Infor insights y briefings matutinos: explicación

*Idioma del vídeo · inglés*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.mp4" %}

[Abrir el reproductor de vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.html)

## Pruebe esta pregunta

> ¿Qué problemas de exportación de Infor debería revisar primero? Agrupa por motivo las respuestas almacenadas en DocBits y muéstralas en un gráfico. Dime qué hacer a continuación e incluye cuándo se registraron los datos.

Compruebe cuándo se registraron o sincronizaron los datos por última vez antes de actuar a partir del resultado.

## Convertir el briefing en una rutina

Una vez que tenga un informe que le guste, puede usar las mismas preguntas para un briefing diario:

> Prepara un briefing de lunes a viernes a las 08:00 en [timezone]. Incluye las diferencias de cantidad, las entregas tardías que puedas verificar y las facturas que debería revisar primero. Añade gráficos y enumera los documentos que respaldan cada incidencia.

Use las [tareas programadas de Claude](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) en una cuenta Cowork o Claude compatible para configurarlo. Revise la programación propuesta, la zona horaria y el acceso a DocBits antes de guardarla. Las 08:00 son la hora de inicio prevista; el informe terminado puede llegar más tarde.

## Continúe en la documentación

- [Indicaciones para analítica e informes](../examples.md#analytics-and-reporting)
- [Conectar DocBits MCP](../setup-and-configuration.md)
- [Ver todos los ejemplos en vídeo](README.md)
