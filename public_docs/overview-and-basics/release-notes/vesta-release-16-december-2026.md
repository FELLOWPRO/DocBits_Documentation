# VESTA · Versión de diciembre V2612 (Prevista)

> **Disponible en el entorno de pruebas desde el 8 de diciembre de 2026. El paso a producción está previsto para el miércoles 16 de diciembre de 2026.**

Este avance refleja el entorno de pruebas del 11 de diciembre. La disponibilidad depende de la versión final, los módulos activos y los permisos.

## Nuevas funciones

### Company Brain

Haga preguntas sobre los documentos de su organización y abra los fragmentos citados para comprobar las respuestas. Por ejemplo, compare una ficha de producto con los certificados del proveedor para saber cuál vence primero y cuál carece de fecha de caducidad.

Los administradores pueden activar Company Brain en **Configuración → Módulos → Integración de documentos**. Los equipos pueden organizar documentos en bases de conocimiento, compartir fuentes y utilizar agentes para consultas recurrentes.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md)

* **Touchless Intelligence.** Averigüe por qué un documento requirió intervención manual. Filtre por proveedor, periodo o tipo de documento y abra los documentos afectados en un panel lateral.
* **Flujos de trabajo.** Busque registros por ID de documento, ábralos en otra ventana y adjunte notas a las tarjetas del flujo.
* **Pedidos y facturas electrónicas.** Compare el PDF con los datos del pedido en paralelo. Las reglas y los scripts también pueden comprobar el contenido original de la factura electrónica.

## Mejoras

El editor de diseños permite deshacer, rehacer y previsualizar cambios. Las exportaciones del panel guardan los importes como números y las fechas como fechas de Excel para facilitar los cálculos y la ordenación.

## Rendimiento

La aplicación solicita los datos de suscripción una vez por sesión y carga los saldos cuando se necesitan. Al guardar, DocBits elimina solo las entradas de caché afectadas y evita procesar dos veces los valores extraídos.

En una prueba con un documento sintético de 10,02 MB, la preparación de los datos tardó **un 54,8 % menos**. El ahorro total depende del tamaño, las reglas y la carga del sistema.

## Correcciones de errores

* En las facturas CII, los recargos sobre el precio se incluyen en los recargos de cada línea y en el total de recargos de la cabecera.
* La opción de división por código de barras o QR se conserva al recargar la página. La lista del filtro de responsables ya no vuelve al principio al desplazarse.
* Al volver a importar un pedido grande se conservan sus líneas. Si un flujo alcanza el límite de anidamiento, se indica el motivo de la interrupción.

## La versión en cifras

Del 17 de noviembre al 11 de diciembre, los historiales de versiones incluyeron 1.804 solicitudes de incorporación de cambios, 53 de ellas del paquete de Company Brain. Los 16 repositorios de servicios sumaron 12.864 definiciones de pruebas netas. Se registraron 1.855 nuevos identificadores de casos de prueba y al menos 486.712 ejecuciones automatizadas en el entorno de pruebas, incluidas las repeticiones en distintas versiones.

[Notas de la versión](README.md) · [VESTA · Versión de noviembre V2611](vesta-hotfix-18-november-2026.md)
