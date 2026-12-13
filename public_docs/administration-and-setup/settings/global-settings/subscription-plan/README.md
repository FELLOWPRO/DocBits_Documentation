# Plan de suscripción

<figure><img src="../../../../.gitbook/assets/subscriptions_overview.png" alt="Plan de suscripción"><figcaption><p>Página Plan de suscripción</p></figcaption></figure>

La página **Plan de suscripción** ofrece a los administradores una visión general completa de la suscripción de DocBits en un solo lugar: el plan en sí, las suscripciones de aplicaciones y funciones habilitadas para su organización y el uso de tokens. Ábrala desde **Ajustes → Organización y acceso → Plan de suscripción**.

> **Acceso:** La página solo está disponible para administradores.

La página tiene cuatro secciones desplegables. **Suscripciones con funciones** y **Análisis de uso** están abiertas al entrar; **Plan de suscripción** y **Uso de suscripción** empiezan contraídas. Dos secciones muestran el consumo: **Análisis de uso** compara su consumo con la asignación incluida y le avisa antes de que se agote, y **Uso de suscripción** enumera con detalle el consumo por periodo.

## Plan de suscripción

Esta sección empieza contraída. Muestra una tarjeta por suscripción principal. El encabezado de la tarjeta es el nombre del plan de la suscripción (por ejemplo **DocBits**) con los días restantes y las fechas de inicio y fin. Sin suscripción, la tarjeta indica **Sin suscripción**. Debajo hay tres tarjetas con cifras en tiempo real de su organización, cada una con una fila **Número**:

| Tarjeta | Descripción |
| --- | --- |
| **Usuarios** | Número de usuarios de su organización. |
| **Suborganización** | Número de suborganizaciones. |
| **Proveedores** | Número de proveedores (organizaciones de proveedores que se han liberado para usted). |

## Suscripciones de funciones

<figure><img src="../../../../.gitbook/assets/subscriptions_feature_subscriptions.png" alt="Suscripciones de funciones"><figcaption></figcaption></figure>

Esta sección está abierta por defecto. Enumera un conjunto fijo de 11 aplicaciones y funciones de DocBits e indica si cada una está suscrita para su organización: AI Workforce, Operator, DocFlow, DocFlow Advanced, AI Search, AI Warehouse, BOD Ingestion, Integration 3rd Party, Supplier Portal, SQL BI Connector y DocScan.

| Columna | Descripción |
| --- | --- |
| **Aplicación** | La aplicación o función de DocBits. |
| **Suscripción** | El plan suscrito para esa aplicación, o **No suscrito**. |
| **Estado** | Consulte la tabla de estados de abajo. |
| **Inicio / Fin** | El período de la suscripción (dos columnas). |
| **Días restantes** | Días hasta la fecha de fin. |
| **Acciones** | Menú de fila (tres puntos). Las entradas dependen del estado de la aplicación, véase abajo. |

| Estado | Significado |
| --- | --- |
| **Activo** | La suscripción está en curso y se renueva automáticamente. |
| **Cancelando** | La suscripción sigue activa pero la renovación automática está desactivada, por lo que termina en la fecha de fin. |
| **Caducado** | La suscripción ya no está activa. |
| **Ninguno** | La aplicación nunca se ha suscrito. |

### Acciones por aplicación

| Acción | Se muestra cuando | Qué hace |
|---|---|---|
| **Suscribir** | El estado es **Ninguno** o **Caducado** | Abre el diálogo **Elige tu plan**. |
| **Administrar** | El estado es **Activo** | Abre el mismo diálogo para cambiar el plan de esta aplicación. |
| **Reanudar suscripción** | El estado es **Cancelando** | Reactiva la suscripción de inmediato, de modo que continúa en lugar de terminar. |
| **Cambiar inicio de contrato** | La aplicación tiene una suscripción, y solo para los administradores globales de DocBits | Cambia la fecha a partir de la cual se cuentan los tokens restantes por año de contrato. |

El diálogo **Elige tu plan** muestra una tarjeta por cada plan disponible con su nombre y su duración en días. Una insignia marca el plan que está **Activo** actualmente y el plan **Recomendado**. Use **Cancelar** para salir sin cambios.

> **Advertencia:** **Confirmar** en este diálogo crea o modifica una suscripción real de su organización. No lo utilice para explorar la página.

<figure><img src="../../../../.gitbook/assets/subscriptions-actions-menu-20261207-es.png" alt="Suscripciones con funciones con el menú Acciones de una aplicación abierto"><figcaption><p>El menú Acciones de una aplicación. No use Confirmar en el diálogo del plan solo para explorar.</p></figcaption></figure>

Una suscripción en cancelación sigue activa hasta su fecha de fin. Compruebe la fecha de fin antes de cancelar una aplicación de la que dependen sus procesos.

## Usage analytics

Esta sección está abierta por defecto. Muestra qué parte de la asignación de tokens incluida han usado sus aplicaciones suscritas en el periodo de facturación actual. La línea de encabezado nombra ese periodo, por ejemplo `Current billing period: Jan 1, 2026 – Dec 31, 2026`. El periodo es su año de contrato: va de un aniversario del inicio de la suscripción al siguiente, por lo que solo es un año natural si el contrato empieza el 1 de enero. Solo se incluyen las suscripciones propias de su organización que no han caducado.

Cada aplicación con asignación de tokens tiene una fila:

| Elemento | Descripción |
| --- | --- |
| **Aplicación** y plan | La aplicación y la suscripción a la que pertenece la asignación (por ejemplo AI Workforce, DocNet). |
| Barra de progreso | Proporción de los tokens incluidos ya utilizados. |
| Texto de uso | Tokens usados del importe incluido, con el porcentaje, por ejemplo `5,040,000 of 12,000,000 tokens used (42%)`. |
| Estado | **Within limit**, **Approaching limit** a partir del 80 % del importe incluido u **Over limit** a partir del 100 %. |

Cuando una fila supera el límite, añade la línea **Over the included amount by N tokens**. Si todavía no se ha calculado el uso de una suscripción, la fila indica **Usage is not available yet for this subscription**, y si la carga falla la tarjeta muestra **Usage data could not be loaded. Please try again later.** La nota al pie de la tarjeta indica los umbrales: aviso a partir del 80 % del importe incluido, límite superado a partir del 100 %.

La página solo informa del estado. Esta documentación no afirma qué ocurre con el procesamiento cuando se supera un límite; pregunte a su contacto de DocBits si el contrato define consecuencias.

### Uso en los últimos seis meses

El gráfico situado debajo de las filas muestra el consumo mensual de tokens de una sola aplicación, para el mes actual y los cinco meses anteriores. Elija la aplicación en la lista **Aplicación** situada sobre el gráfico.

Si ninguna suscripción lleva una asignación de tokens, la tarjeta muestra **No active subscription with a token allowance** y el gráfico muestra **No usage recorded in the last six months**.

## Uso de la suscripción

La sección **Uso de suscripción** (subtítulo: Supervise el uso de sus tokens y flujo de trabajo) empieza contraída. Ábrala para ver qué consumió su organización en un periodo.

<figure><img src="../../../../.gitbook/assets/subscriptions-usage-20261207-es.png" alt="Sección Uso de suscripción abierta con la tabla de uso por tipo, período y tokens"><figcaption><p>La sección Uso de suscripción abierta.</p></figcaption></figure>

| Columna | Descripción |
| --- | --- |
| **Tipo** | La categoría de uso. **Documento** siempre aparece. **Flujo de trabajo**, **Flujo de trabajo avanzado** y **DocNet** solo aparecen cuando la función correspondiente está activada para su organización. |
| **De / A** | El período del que se informa el uso. |
| **Tokens usado** | Tokens consumidos en el período. |
| **Fichas restantes** | El crédito restante de su suscripción activa. Este valor no depende del periodo seleccionado y puede ser negativo cuando se han usado más tokens de los incluidos. |

Por defecto, la tabla abarca el mes natural actual. Use **Seleccionar** para abrir un calendario y elegir otro rango, y confirme con **OK** (o salga con **Cerrar**). Al seleccionar un solo día, se informa únicamente de ese día. Para ordenar, haga clic en la pequeña flecha hacia arriba o hacia abajo situada junto a la etiqueta de **Tipo**, **Desde**, **Hasta** o **Tokens restantes**; hacer clic en la propia etiqueta no ordena.

<figure><img src="../../../../.gitbook/assets/subscriptions-usage-calendar-20261207-es.png" alt="Tabla Uso de suscripción con el calendario de selección abierto"><figcaption><p>El calendario de selección para elegir otro período.</p></figcaption></figure>

**Guías relacionadas** · [Configuración global](../README.md)
