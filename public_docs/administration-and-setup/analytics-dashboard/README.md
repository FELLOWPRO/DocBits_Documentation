# Panel de Análisis

## Descripción general

El Analytics Dashboard muestra cuánto tiempo pasan los documentos en cada etapa, desde la importación hasta la exportación. Puede identificar cuellos de botella, comparar organizaciones, tipos de documento y proveedores, y comparar sus resultados con el DocBits Global Average.

Cada documento atraviesa distintas etapas:

**New** (importado) → **Running** (procesando) → **Ready for Validation** (pendiente de revisión por el usuario) → **Pending Approval** (pendiente de aprobación) → **Export** (completado y exportado)

El tiempo transcurre en cada etapa — el Analytics Dashboard le indica exactamente **cuánto** y **dónde** centrar sus mejoras.

### Dos tipos de cuellos de botella

El panel le ayuda a distinguir entre:

* **Cuellos de botella del sistema** — Cuánto tiempo está DocBits ocupado con el procesamiento automático (OCR y extracción de texto, clasificación de documentos, extracción de campos, validación automática). Optimizables mediante la configuración y los recursos del sistema.
* **Cuellos de botella del usuario** — Tiempo de espera para la validación y aprobación manual (tiempo de espera en cola, corrección manual de datos, revisión y validación, flujos de aprobación). Optimizables mediante el flujo de trabajo y la asignación de recursos.

## Cómo activarlo

El Analytics Dashboard se controla mediante un ajuste del módulo. Una vez activado, aparece una entrada **Analytics Dashboard** en la barra lateral izquierda.

1. Vaya a **Settings → Document Processing → Module → Dashboard and Analytics**.
2. Active la opción **Analytics Dashboard**.

<mark style="color:red;">**Note**</mark>: El Analytics Dashboard requiere una **AI Dashboard Subscription**.

<mark style="color:red;">**Note**</mark>: El acceso al Analytics Dashboard está limitado a usuarios con derechos de **administrator**.

## Tipos de flujo

Elija la perspectiva adecuada para su análisis. Cada tipo de flujo le ofrece una perspectiva diferente sobre los mismos datos.

| Flow Type            | Propósito                                      | Pregunta clave                                                      |
| -------------------- | ---------------------------------------------- | ------------------------------------------------------------------- |
| **Status**           | Realizar el seguimiento del ciclo de vida del documento, desde la importación hasta la exportación | _"¿Cuál es el tiempo total de mis documentos, desde la importación hasta la exportación?"_ |
| **Processing**       | Análisis técnico del rendimiento del módulo    | _"¿Qué pasos de procesamiento son cuellos de botella?"_             |
| **User Interaction** | Puntos de contacto humanos y tiempos de espera | _"¿Cuánto tiempo esperan los documentos a los usuarios?"_           |

Utilice el conmutador **Flow Type** en la parte superior del panel para alternar entre perspectivas.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_types-es.png" alt="Vistas de procesamiento, interacción del usuario y estado del análisis."><figcaption><p>Vistas de procesamiento, interacción del usuario y estado del análisis.</p></figcaption></figure>

### Flujo de Status

Realiza el seguimiento del recorrido del documento desde **New** hasta **Exported** — útil para el análisis del ciclo de vida de extremo a extremo.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_status_flow-es.png" alt="Vista de Status del análisis."><figcaption><p>Vista de Status del análisis.</p></figcaption></figure>

### Flujo de Processing

Analiza el rendimiento en todos los **módulos técnicos de procesamiento** (OCR, clasificación, extracción, validación) — útil para identificar cuellos de botella del lado del sistema.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_types-es.png" alt="Vista de Processing con pasos de flujo agregados."><figcaption><p>Vista de Processing con pasos de flujo agregados.</p></figcaption></figure>

### Flujo de User Interaction

Se centra en los **puntos de contacto humanos** — tiempo de espera en cola, validación manual, revisión y aprobación — útil para identificar cuellos de botella del flujo de trabajo y de personal.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_user_interaction_flow-es.png" alt="Vista de User Interaction sin datos para los filtros seleccionados."><figcaption><p>Vista de User Interaction sin datos para los filtros seleccionados.</p></figcaption></figure>

## Opciones de filtro

Puede combinar varios filtros. Los gráficos, las tarjetas y las tablas se actualizan en tiempo real según los filtros activos.

### Búsqueda

Localice cualquier documento al instante por **nombre** o **ID único**.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_search-es.png" alt="Análisis filtrado por el término Validation."><figcaption><p>Análisis filtrado por el término Validation.</p></figcaption></figure>

### Flow Steps

Seleccione pasos específicos para centrar su análisis. Activar o desactivar pasos también recalcula las métricas de tiempo de los demás componentes del panel.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_flow_steps-es.png" alt="Filtro de pasos de flujo encima del panel de análisis."><figcaption><p>Filtro de pasos de flujo encima del panel de análisis.</p></figcaption></figure>

### Sub-Organization, Document Type, Supplier, Group

Compare el rendimiento entre:

* **Sub-Organizations** — distintas unidades de negocio o inquilinos
* **Document Types** — facturas, órdenes de compra, albaranes de entrega, etc.
* **Suppliers** — para identificar qué proveedores provocan los tiempos de procesamiento más largos
* **Groups** — para comparar el rendimiento entre los grupos de usuarios asignados (disponible para los tipos de flujo **Status** y **User Interaction**)

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_dimensions-es.png" alt="Filtros de análisis para pasos de flujo, suborganización, tipo de documento y proveedor."><figcaption><p>Filtros de análisis para pasos de flujo, suborganización, tipo de documento y proveedor.</p></figcaption></figure>

<mark style="color:red;">**Note**</mark>: El filtro **Group** solo se aplica a los documentos que están **asignados directamente a un grupo**. Los documentos asignados a un usuario individual — incluso si ese usuario es miembro de un grupo — **no** se incluyen en los resultados del filtro de grupo.

### Solo documentos exportados

Activado de forma predeterminada — solo los documentos que han completado la exportación se tienen en cuenta en las métricas del panel.

<mark style="color:red;">**Note**</mark>: Desactivar esta opción puede dar lugar a valores promedio inexactos, ya que también se incluyen en los cálculos los documentos que aún no se han completado.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_only_exported_toggle-es.png" alt="Conmutador de solo documentos exportados en el análisis."><figcaption><p>Conmutador de solo documentos exportados en el análisis.</p></figcaption></figure>

### Intervalo de tiempo

Analice cualquier período desde **7 días** hasta un **año completo**, o establezca un **intervalo personalizado** mediante el selector de fechas.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_time_range-es.png" alt="Intervalo de tiempo personalizado en la barra de filtros del análisis en inglés."><figcaption><p>Intervalo de tiempo personalizado en la barra de filtros del análisis en inglés.</p></figcaption></figure>

## Tarjetas de Flow Steps

Cada tarjeta representa un paso de flujo basado en el **Flow Type** seleccionado. Las tarjetas se adaptan a su selección — mostrando las etapas del ciclo de vida para _Status_, los módulos de procesamiento para _Processing_ o los puntos de contacto del usuario para _User Interaction_.

Cada tarjeta muestra:

* Tiempos **Min, Avg, Max** del paso
* Una comparación entre **su Avg Time** y el **DocBits Global Average** (cuando el conmutador de comparación está activado)
* Un círculo de selección para **incluir o excluir** el paso de los cálculos de tiempo agregado que utilizan el Average Time Chart, el Time Trend Chart y el Data Table

Un conmutador **Select All** en el encabezado le permite incluir o excluir todos los pasos a la vez.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_steps_card-es.png" alt="Tarjetas de pasos de flujo con tiempos de procesamiento agregados."><figcaption><p>Tarjetas de pasos de flujo con tiempos de procesamiento agregados.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_step_toggle.png" alt="Activar o desactivar pasos"><figcaption></figcaption></figure>

### Compare with Global Average

El conmutador **Compare with Global Average** controla si el DocBits Global Average se muestra en las tarjetas y en el gráfico. Cuando está activado, el tiempo promedio de cada tarjeta se codifica por color:

* **Green** — su Avg Time está en o por debajo del Global Average
* **Orange** — su Avg Time está hasta un **+25%** por encima del Global Average
* **Red** — su Avg Time está un **+25%** o más por encima del Global Average

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_global_average_comparison-es.png" alt="Tiempo de procesamiento promedio comparado con el promedio global."><figcaption><p>Tiempo de procesamiento promedio comparado con el promedio global.</p></figcaption></figure>

## Average Time Chart

El Average Time Chart visualiza cómo se distribuye el tiempo de procesamiento de los pasos de flujo seleccionados. Utilice el selector **Group By** para comparar entre distintas dimensiones:

* **Flow Steps** — ver qué pasos consumen más tiempo
* **Sub-Organization** — identificar variaciones entre unidades de negocio
* **Document Type** — comparar los tiempos de procesamiento entre tipos de documento
* **Supplier** — descubrir qué proveedores tienen los tiempos de procesamiento más largos
* **Group** — comparar entre los grupos de usuarios asignados (solo para los tipos de flujo Status y User Interaction)

Cuando **Compare with Global Average** está activado, el gráfico también muestra el DocBits Global Average como referencia.

<figure><img src="../../.gitbook/assets/analytics_dashboard_average_time_chart.png" alt="Average Time Chart"><figcaption></figcaption></figure>

## Top Documents

La tarjeta **Top Documents** enumera los documentos individuales que coinciden con el conjunto de filtros activo, clasificados por tiempo total empleado.

* Conmutador **Sort order** — alterna entre **descendente** (más lento primero) y **ascendente** (más rápido primero).
* Menú desplegable **Page size** y paginación — recorra el conjunto de resultados.
* **Ocultar / mostrar** un documento mediante el icono del ojo junto a él — los documentos ocultos se excluyen de todos los cálculos de tiempo del panel.
* **Ocultar / mostrar todos** los documentos del filtro mediante el icono del ojo del encabezado.
* **Haga clic en un documento** (nombre de archivo o barra de progreso) para copiar su Document ID al portapapeles.

<figure><img src="../../.gitbook/assets/analytics_dashboard_top_documents.png" alt="Top Documents"><figcaption></figcaption></figure>

## Time Trend Chart

Realice un seguimiento de las tendencias de rendimiento a lo largo del tiempo y detecte anomalías. El Time Trend Chart muestra el **Avg Time** de los pasos de flujo seleccionados actualmente y se puede agrupar por:

* **Flow Steps** — una línea por cada paso seleccionado
* **Sub-Organization**
* **Document Type**
* **Supplier**
* **Group** (disponible para los tipos de flujo **Status** y **User Interaction**)

Esto facilita la detección de un aumento repentino para un proveedor específico, o un incremento gradual para un tipo de documento específico, antes de que se convierta en un problema crítico.

<figure><img src="../../.gitbook/assets/analytics_dashboard_time_trend.png" alt="Time Trend Chart"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_time_trend_grouped.png" alt="Time Trend Chart Grouped"><figcaption></figcaption></figure>

## Data Table

El Data Table proporciona acceso completo a todos los datos de fila subyacentes del conjunto de filtros activo.

* **Arrastre columnas al panel Hidden Columns** (a la izquierda de la tabla) para quitarlas de la vista. Las columnas ocultas se utilizan para la agregación — los tiempos **Min / Max / Avg** se recalculan dinámicamente en función de las columnas visibles. Arrastre un chip de vuelta a la tabla (o haga clic en el icono **+**) para restaurar la columna.
* **Ordene** haciendo clic en los encabezados de columna y **reordene** las columnas arrastrando y soltando.
* **Download CSV** mediante el botón del encabezado de la tarjeta — solo se exportan las columnas visibles actualmente.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_data_table-es.png" alt="Tabla de datos del análisis con encabezados de columna en inglés; los valores de los documentos están ocultos."><figcaption><p>Tabla de datos del análisis con encabezados de columna en inglés; los valores de los documentos están ocultos.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_data_table_hide_columns.png" alt="Ocultar columnas para recalcular las agregaciones"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_data_table_export.png" alt="Exportar la tabla de datos como CSV"><figcaption></figcaption></figure>

## Touchless Intelligence

La pestaña **Touchless Intelligence** muestra cuántos documentos pasan por DocBits sin que nadie los toque y por qué se detienen los demás. Véase [Touchless Intelligence](touchless-intelligence/).
