# Registro de actividad

<figure><img src="../../../.gitbook/assets/dbdc-815-activity-logs-service-es-20261031.png" alt="Registro de actividad en la interfaz española: las columnas son Marca de tiempo, Gravedad, Servicio y Mensaje. Servicio identifica el servicio que genera el registro y coincide con el filtro Servicio. Las entradas y los metadatos de exportación quedan fuera de esta vista."><figcaption><p>Registro de actividad en la interfaz española: las columnas son Marca de tiempo, Gravedad, Servicio y Mensaje. Servicio identifica el servicio que genera el registro y coincide con el filtro Servicio. Las entradas y los metadatos de exportación quedan fuera de esta vista.</p></figcaption></figure>

El registro de actividad ofrece una vista en tiempo real de los eventos del sistema en todos los servicios de DocBits. Utilícelo para supervisar la actividad de procesamiento, solucionar errores y auditar el comportamiento del sistema.
Preguntas típicas a las que responde: ¿por qué falló la importación o exportación de un documento? ¿Qué servicio informó de un error y cuándo?

Ábralo desde **Ajustes → Sistema y administración → Registro de actividad**. La página está disponible para los administradores.

## Páginas relacionadas

| Página | Qué muestra |
|------|---------------|
| [Analytics](analytics.md) | Gráficos y métricas del sistema, a los que se llega desde el banner de esta página. |
| [Access Audit](access-audit.md) | Quién accedió a qué y cuándo. |
| [Gestión de Tareas](task-management.md) | Tareas programadas en segundo plano y sus horas de ejecución. |
| [Sincronización de datos](data-synchronization.md) | Cuándo se sincronizaron por última vez los datos maestros. |
| [Fulltext Search Settings](fulltext-search-settings.md) | Qué indexa DocBits para la búsqueda. |

## Banner de análisis

En la parte superior de la página, un banner enlaza con el **Panel de análisis** para ver gráficos, métricas y supervisión en tiempo real.

## Filtros

| Filtro | Descripción |
|--------|-------------|
| **Intervalo de tiempo** | Seleccione un intervalo de tiempo (por ejemplo, Hoy, Últimos 7 días, Últimos 30 días). |
| **Gravedad** | Active o desactive los niveles de gravedad que desea incluir o excluir: **Debug**, **Info**, **Warning**, **Error**. Estos cuatro nombres aparecen también en inglés en la interfaz española. Cada chip muestra el recuento actual. |
| **Servicio** | Filtre los registros por servicio (por ejemplo, api, auth, ocr, export). |
| **Buscar registros** | Campo de búsqueda de texto libre en los mensajes de registro. La interfaz muestra el texto «Buscar registros...» dentro del campo. |

## Tabla de registros

| Columna | Descripción |
|--------|-------------|
| **Marca de tiempo** | Fecha y hora en que ocurrió el evento. Se puede ordenar. |
| **Gravedad** | Insignia de color: Info (azul), Warning (amarillo), Error (rojo), Debug (gris). |
| **Servicio** | El servicio que generó el registro (por ejemplo, api, auth, ocr, export). |
| **Mensaje** | El mensaje de registro completo con los detalles del evento. |

Los resultados están paginados: utilice los controles de la parte inferior para navegar por las páginas.

## Detalles del registro

Seleccione una fila de registro para abrir su vista de detalle. El resumen muestra la gravedad, la marca de tiempo, el servicio y el ID del registro, con el mensaje del evento debajo.

La sección **Detalles del registro** contiene el evento completo en formato JSON. Según el evento, esto puede incluir metadatos como el origen, el entorno, el usuario, el recurso, la acción y la información de red o del cliente. Los campos sin valor pueden aparecer como `null`.

Seleccione el icono de copiar en la esquina inferior derecha de **Detalles del registro** para copiar el registro JSON completo al portapapeles. Utilice la flecha de retroceso junto a **Registro de actividad** para volver a la lista.

## Acciones del pie de página

| Acción | Descripción |
|--------|-------------|
| **Auto-refresh** | Actívelo para actualizar automáticamente la vista de registros a intervalos regulares. |
| **Refresh Now** | Actualiza manualmente los datos de registro. |
| **Export JSON** | Exporta los registros filtrados actuales como archivo JSON. Establezca primero los filtros para exportar solo lo que necesita. |
| **Download Logs** | Descarga los datos de registro completos, independientemente de los filtros. |
