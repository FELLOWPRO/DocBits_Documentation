# Métricas de rendimiento

¿Cuánto tarda una factura en recibir la aprobación tras la validación? ¿Ha aumentado el volumen de documentos que procesa el reconocimiento de texto? Las métricas de rendimiento permiten comparar el tiempo entre etapas con el tiempo que dedica cada servicio a procesar documentos.

<figure><img src="../.gitbook/assets/performance-metrics-business-es-20261231.png" alt="Visión de negocios con el periodo Últimos 30 días y los botones Filtrar y Borrar"><figcaption><p>En la pestaña Visión de negocios, elija el periodo para comparar las etapas del proceso.</p></figcaption></figure>

## Cómo abrir el informe

Se requieren permisos de administrador. El informe no tiene una entrada propia en la barra lateral de configuración. Puede abrirlo de tres formas.

1. Pulse la lupa al pie de la barra lateral izquierda. En el [mapa del sitio](../end-user-and-partner-section/end-user-section/sitemap.md), busque las métricas de rendimiento en la sección de configuración avanzada.
2. Abra la [búsqueda rápida global](../end-user-and-partner-section/end-user-section/global-quick-search.md) con **Ctrl+K** o **Cmd+K** en un Mac. Busque el informe, selecciónelo y pulse **Intro**.
3. En su entorno de DocBits, abra `/settings/performance-metrics`. La dirección anterior `/performance_report` también lleva al informe.

## Cómo aplicar los filtros

| Control | Uso |
| --- | --- |
| **Unidad de tiempo** | Elija **Últimos 7 días**, **Últimos 30 días** o **Seleccionar intervalo de tiempo**. Para definir un intervalo, pulse el icono del calendario, seleccione las fechas de inicio y fin y confirme con **Ok**. |
| **Microservicio** | Solo en **Vista de TI**. Seleccione un servicio, por ejemplo el reconocimiento óptico de caracteres (OCR), o deje el campo vacío para comparar todos los servicios. |
| **Grupos de tiempo (solo para frecuencia)** | Solo en **Vista de TI**. Agrupe la frecuencia de procesamiento por hora, día, semana o mes. Esta opción no cambia la duración calculada por servicio. |
| **Filtrar** | Aplica la selección a los gráficos. Pulse este botón después de cada cambio. |
| **Borrar** | Restablece los filtros y conserva los documentos. |

## Visión de negocios

En **Visión de negocios**, compare cuánto tiempo transcurre entre dos etapas. Las duraciones se expresan en horas, minutos y segundos.

| Gráfico | Interpretación |
| --- | --- |
| Duración media | Compare el tiempo que transcurre desde la validación hasta el estado listo, de listo a validado, de validado a aprobado, de la segunda aprobación al estado aprobado y de aprobado a finalizado. |
| Duración media de otras organizaciones | Compare las mismas etapas con las de otras organizaciones. Tenga en cuenta las diferencias entre los circuitos de aprobación. |
| Resumen | El mínimo y el máximo indican la menor y la mayor duración de cada etapa. Una media baja con un máximo elevado puede revelar demoras puntuales. |

## Vista de TI

<figure><img src="../.gitbook/assets/performance-metrics-it-es-20261231.png" alt="Pestaña Vista de TI con los campos Microservicio y Grupos de tiempo (solo para frecuencia)"><figcaption><p>En Vista de TI puede elegir un servicio y el intervalo para agrupar los documentos procesados.</p></figcaption></figure>

En **Vista de TI**, consulte por separado el rendimiento del OCR, la extracción de datos y la exportación.

| Gráfico | Interpretación |
| --- | --- |
| Duración media | Indica cuánto tarda cada servicio en procesar un documento por término medio. |
| Frecuencia de procesamiento | Muestra cuántos documentos procesa cada servicio en cada intervalo. Elija **1 día** para comparar los días de un mismo mes. |
| Resumen | Compare la duración mínima y máxima de cada servicio para detectar procesamientos inusualmente largos. |

En el menú superior derecho de cada gráfico puede descargar la imagen en SVG o PNG y los datos en CSV.

## Cómo investigar una demora

* Empiece en **Visión de negocios**. Si transcurre mucho tiempo entre la validación y la aprobación, compruebe si hay documentos pendientes de revisión manual.
* Seleccione el mismo periodo en **Vista de TI**. Compare la duración del OCR y de la extracción con el volumen procesado. Un aumento del volumen por sí solo no demuestra que haya una avería.
* Si no hay datos, amplíe el periodo en **Unidad de tiempo** y pulse **Filtrar**, o restablezca los filtros con **Borrar**. Si aparece «Not Found», la consulta ha fallado. No interprete la ausencia de datos como una duración de cero. Anote el identificador del error, el periodo y la pestaña para el equipo de soporte.

## Páginas relacionadas

* [Panel de análisis](analytics-dashboard/README.md) para consultar tiempos por documento, proveedor y tipo de documento.
* [Configuración de registros](settings/log-settings/README.md) para filtrar y exportar eventos.
* [Página de informes](report-page.md) para consultar el número de documentos, los campos modificados y las estadísticas de exportación.
