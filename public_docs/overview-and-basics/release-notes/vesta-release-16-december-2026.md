# VESTA · Versión de diciembre V2612 (Prevista)

> **Disponible en el entorno de pruebas desde el 8 de diciembre de 2026. El paso a producción está previsto para el miércoles 16 de diciembre de 2026.**

Este avance refleja el entorno de pruebas del 11 de diciembre. La disponibilidad depende de la versión final, los módulos activos y los permisos.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/v6/es.mp4" %}

## Nuevas funciones

V2612 incorpora dos versiones de OCR en DocBits, **Nexus** y **Nexus Classic**.

### Company Brain

Haga preguntas sobre los documentos de su organización y abra los fragmentos citados para comprobar las respuestas. Por ejemplo, compare una ficha de producto con los certificados del proveedor para saber cuál vence primero y cuál carece de fecha de caducidad.

Los administradores pueden activar Company Brain en **Configuración → Módulos → Integración de documentos**. Los equipos pueden organizar documentos en bases de conocimiento, compartir fuentes y utilizar agentes para consultas recurrentes.

Si está habilitado, el grafo de conocimiento relaciona al proveedor con el artículo y sus certificados. El equipo puede reunir estos documentos en una base de conocimiento y asignarlos a un agente para revisiones periódicas. El administrador elige los modelos y las funciones disponibles. La aplicación web 11.55.6 incluye la interfaz de Company Brain 0.10.23. La lista de servicios no indica la versión de su servidor.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md) · [Configurar una base de conocimiento](../../advanced-functions-and-tools/knowledge-assistant/set-up-a-knowledge-base.md) · [Chat con fuentes](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md)

### Recepción de pedidos

La recepción de pedidos (Order Intake) prepara un pedido de venta a partir de un correo del cliente o de texto pegado. DocBits compara cada línea con el maestro de artículos. Si el cliente pide «dos filtros» sin indicar el código, puede comparar las sugerencias y elegir el filtro correcto antes de aprobar el pedido. En pedidos recibidos por correo también puede pedir aclaraciones al cliente.

La organización necesita **AI Workforce**. El administrador concede los permisos y configura una exportación activa para **Sales Order (Order Intake)**. Por ahora no se admiten pedidos en PDF.

Se confirmó una exportación a **Infor M3** en sandbox. El procesamiento de texto pegado puede quedarse bloqueado. Falta verificar la corrección en sandbox y confirmar otros destinos ERP.

[Recepción de pedidos](../../end-user-and-partner-section/end-user-section/order-intake.md) · [Cómo activarla](../../end-user-and-partner-section/end-user-section/order-intake.md#como-activarla) · [Comprobar un pedido nuevo](../../end-user-and-partner-section/end-user-section/order-intake.md#comprobar-un-pedido-nuevo) · [Configurar la exportación al ERP (administradores)](../../end-user-and-partner-section/end-user-section/order-intake.md#configurar-la-exportacion-al-erp-administradores)

### Delegación de aprobaciones

**Vista previa · Pendiente de confirmación para V2612**

Elija quién puede asumir sus aprobaciones personales durante las vacaciones. En una ausencia imprevista, el responsable del equipo puede activar la sustitución de inmediato. [Delegación de aprobaciones](../../end-user-and-partner-section/end-user-section/approval-delegation.md)

### Del informe Touchless Intelligence a los documentos

Seleccione el motivo de intervención manual, el período y el tipo de documento. Al abrir **Documentos**, el panel lateral conserva el motivo, el área, el recuento y los filtros. Busque un proveedor para saber si varios documentos presentan el mismo problema. Cuando hay una propuesta de cambio, la vista de detalle muestra el problema y una vista previa. La aplicación de una selección editada sigue en pruebas.

[Usar el panel](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-dashboard.md) · [Touchless Intelligence: Propuestas de cambio e informes](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-change-proposals.md)

### Flujos de trabajo, consultas y exportaciones

* **Localizar un flujo.** Busque el registro por ID de documento y ábralo en otra ventana para mantener visible el panel. Las notas de las tarjetas aportan contexto en el paso correspondiente. Falta verificar que se conserven al guardar y volver a abrir. [Registros de flujos de trabajo](../../administration-and-setup/workflow/workflow-logs.md)
* **Reiniciar flujos.** Seleccione uno o varios documentos y elija los flujos en curso que desea reiniciar. Se verificó el diálogo de selección. Quedan pendientes la ejecución, los permisos y el registro resultante.
* **Pedir información.** Con *Pending Input*, el destinatario contesta mientras el documento permanece en modo de solo lectura. Después vuelve al equipo. Este recorrido se probó en sandbox. Quedan por verificar los correos, los recordatorios y el vencimiento. [Pending Input](../../end-user-and-partner-section/end-user-section/pending-input.md)
* **Reintentar un destino.** Si el archivo acepta un documento y el ERP lo rechaza, el reintento debe enviarlo solo al ERP. Las versiones candidatas incluyen el cambio. Falta una prueba completa con un fallo parcial.

### Pedidos de compra y facturas electrónicas

* **Revisar líneas de pedido.** El PDF y los datos del pedido se desplazan por separado. En pantallas estrechas el PDF aparece encima de los datos. Un ajuste por tipo de documento limita la selección a líneas conciliables, con opción de verlas todas. Se probó la selección predeterminada. Queda pendiente el recorrido completo con el filtro activado. [Panel de órdenes de compra](../../end-user-and-partner-section/end-user-section/purchase-order-dashboard.md)
* **Rastrear un valor.** El historial de un campo de cabecera puede mostrar si un valor procede de la extracción, una regla, un script o los datos maestros. Algunas secuencias siguen en revisión. Los scripts pueden leer el contenido electrónico original, incluso datos ausentes de la representación visual. La selección de este campo en los editores de reglas sigue en revisión.

## Socios y consultoría

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/partner/v1/es.mp4" %}

**¿Cuánto tiempo puedes dedicar a tus clientes?** Pregunta a Company Brain para encontrar la fuente en la guía del cliente cargada. El chat de DocBits ayuda a revisar ajustes. MCP permite comparar campos de destino y preparar las preguntas pendientes. El cliente verifica la recepción en el ERP y aprueba los cambios.

> Estimación para configuraciones recurrentes con conexión Infor existente, perfil de campos validado y plantilla preparada. Aún no hay un estudio de tiempos.

| Manual | Con chat | Con MCP |
| ---: | ---: | ---: |
| 240 min | 175 min | 159 min |

En este ejemplo, comparar los campos llevaría 32 minutos en lugar de 60. El total ya incluye este ahorro.

Diez configuraciones completas con MCP podrían liberar 13,5 horas mensuales antes de descontar preparación y correcciones.

[**Módulo de pruebas**](../../administration-and-setup/setup/testing/testing-module/start-a-test.md) · Repite y revisa una prueba guardada en DocBits o con un agente MCP conectado. El cálculo excluye el tiempo adicional que podrías ahorrar al reutilizar los pasos. Los consultores júnior pueden preguntar sin memorizar menús ni campos.

El ejemplo de Infor requiere las funciones y los permisos correspondientes. Para lanzar pruebas con MCP, un administrador de la organización habilita el inicio externo en **Configuración → Testing → Entradas** y deja abierta la pestaña.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md) · [Asistente de configuración](../../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../../advanced-functions-and-tools/docbits-mcp/README.md)

## Mejoras

El editor de diseños permite deshacer, rehacer y previsualizar cambios. Las exportaciones del panel guardan los importes como números y las fechas como fechas de Excel para facilitar los cálculos y la ordenación.

* **Diseños y ajustes.** La lista de diseños permite abrir uno existente sin crear otro. El asistente indica quién desactivó un ajuste y cuándo, si el historial contiene esos datos.
* **eDocs y correo.** Los formatos electrónicos se agrupan por país, con vista previa de XML, JSON y PDF. La pantalla de edición de una cuenta OAuth permite sustituir el secreto de cliente. Se verificó la pantalla. Falta probar una importación tras la rotación.
* **Live Testing.** Importe una plantilla de prueba JSON en el navegador con sesión iniciada o inicie una ejecución mediante MCP. Al borrar, deshacer o reordenar pasos grabados, sus números coinciden con el registro. [Plantillas](../../administration-and-setup/setup/testing/testing-module/templates.md)

## Rendimiento

La aplicación solicita los datos de suscripción una vez por sesión y carga los saldos cuando se necesitan. Al guardar, DocBits elimina solo las entradas de caché afectadas y evita procesar dos veces los valores extraídos.

En una prueba con un documento sintético de 10,02 MB, la preparación de los datos tardó **un 54,8 % menos**. El ahorro total depende del tamaño, las reglas y la carga del sistema.

* **Inicio de la aplicación.** Dos sesiones nuevas en sandbox hicieron una petición de suscripción cada una. Ocho peticiones tardaron entre 50 y 118 ms, con una media de 77,9 ms. El saldo se carga al abrir la vista de consumo.
* **Guardado de documentos.** En la prueba anterior, la preparación pasó de 84,6–93,7 ms a 36,9–41,0 ms. En 762 guardados observados no hubo errores de limpieza de datos. Se verificó la invalidación selectiva de la caché en cuatro instancias de API.
* **Procesamiento paralelo.** La API agrupa consultas de alias de datos maestros y reglas de validación. El escalado considera las tareas pendientes de prioridad normal. La reparación del índice continúa después del primer lote y omite organizaciones con búsqueda vectorial desactivada. El efecto en producción se podrá medir tras el despliegue.

## Correcciones de errores

* En las facturas CII, los recargos sobre el precio se incluyen en los recargos de cada línea y en el total de recargos de la cabecera.
* La opción de división por código de barras o QR se conserva al recargar la página. La lista del filtro de responsables ya no vuelve al principio al desplazarse.
* Al volver a importar un pedido grande se conservan sus líneas. Si un flujo alcanza el límite de anidamiento, se indica el motivo de la interrupción.

* **Extracción y conciliación.** Si caduca temporalmente una consulta de la estructura de extracción, se reintenta. Una tolerancia de cantidad recibida como texto ya no bloquea la exportación. En preproducción se importó dos veces un pedido de 7.000 líneas sin perder ninguna.
* **Panel y proveedores.** Un enlace directo abre el registro del flujo aunque el documento no aparezca en los resultados visibles. El diálogo de alta de proveedores se abre aunque se haya eliminado un campo personalizado antiguo. Las tareas respetan el orden local del día y del mes.
* **Informes y exportación.** La tasa de diagnóstico Touchless usa los totales completos del servidor. Un mensaje explica el bloqueo de la exportación duplicada en el caso probado. La exportación por lotes libera el bloqueo antes del límite de tiempo. En una versión anterior de sandbox se observaron 472 ejecuciones en ocho horas sin agotar el tiempo.

## La versión en cifras

* **1.804 pull requests vinculadas a la versión**, del 17 de noviembre al 11 de diciembre a las 18:05 CET. De ellas, 1.751 corresponden a los 16 servicios y 53 al nuevo paquete Company Brain. Los 17 repositorios registraron 4.679 fusiones, incluidas las ajenas a estas versiones.
* **15.392 definiciones de prueba añadidas y 2.528 retiradas**, con un aumento neto de 12.864 en los 16 repositorios. En 594 informes distintos se identificaron 1.855 nuevos ID de casos de prueba documentados y 9.097 pasos con resultado.
* **Al menos 486.712 ejecuciones automatizadas** dieron resultado en los entornos sandbox de Europa y EE. UU. Se registraron 480.502 éxitos y 6.210 fallos. Otras 7.701 se omitieron. La cifra incluye repeticiones entre versiones. En 49.561 ejecuciones con resultado, la revisión o el árbol de archivos coincidía con el de una versión candidata.

Las comprobaciones finales incluyen los permisos de la segunda aprobación, el reintento de exportaciones parciales, el procesamiento OCR y la activación de Company Brain con acceso a fuentes separado por organización.

## Versiones en producción y sandbox a 11 de diciembre

Ambos entornos indicaron 15/15 servicios cargados. Ideas muestra además una versión sin indicador de estado. En Auth Bridge solo difieren los identificadores de versión y despliegue. Las 53 PR de Company Brain se suman a las filas de la tabla.

| Componente | Producción | Candidata en sandbox | PR de la versión |
|---|---|---|---:|
| API Service | 12.83.695.6 | 14.0.70 | 699 |
| Auth Bridge | 0.5.16.1 | 0.5.16 | 1 |
| Auth Service | 1.78.137 | 1.94.34 | 104 |
| Autoaccounting Service | 1.21.33 | 1.27.11 | 37 |
| Barcode Service | 1.18.42 | 1.23.16 | 29 |
| Docflow Service | 2.10.94 | 2.22.34 | 85 |
| Docnet Service | 1.56.43 | 1.62.19 | 32 |
| Email Service | 1.41.61 | 1.49.20 | 42 |
| Extraction Service | 1.55.133.3 | 1.71.32 | 63 |
| FTP Service | 1.32.65 | 1.41.9 | 34 |
| Fulltext Service | 1.42.88 | 1.52.33 | 90 |
| Ideas Service | 0.3.18 | 0.3.21 | 3 |
| OCR Service | 1.10.46 | 1.16.17 | 61 |
| Operator Service | 1.42.38 | 1.48.11 | 43 |
| Pomatch Service | 1.59.104 | 1.73.19 | 75 |
| Web App | 11.35.2.3 | 11.55.6 | 353 |

[Notas de la versión](README.md) · [VESTA · Versión de noviembre V2611](vesta-hotfix-18-november-2026.md)
