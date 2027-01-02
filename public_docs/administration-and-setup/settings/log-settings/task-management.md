# Gestión de Tareas

**Gestión de Tareas** enumera las tareas programadas en segundo plano que DocBits ejecuta automáticamente, por ejemplo importaciones recurrentes, limpiezas y sincronizaciones. Para cada tarea ve cuándo se ejecutó por última vez, con qué frecuencia se ejecuta y cuándo se ejecutará de nuevo. También puede iniciar una tarea de inmediato. Use la página cuando necesite comprobar que un trabajo recurrente se ejecuta según lo programado, o para ejecutarlo de nuevo fuera de su programación habitual.

La página está disponible para los administradores en `/settings/log-settings`. No aparece en el menú de Ajustes, así que ábrala con esa dirección o desde un enlace proporcionado por el soporte de DocBits.

<figure><img src="../../../.gitbook/assets/admin-task-list-0102-es.png" alt="Campo de búsqueda y cinco columnas de la lista de tareas con flechas de ordenación"><figcaption><p>Compare la hora de la última ejecución con la de la próxima. El intervalo indica con qué frecuencia se ejecuta la tarea.</p></figcaption></figure>

## La lista de tareas

| Columna | Significado |
| --- | --- |
| **Tarea** | El nombre de la tarea en segundo plano. |
| **Última hora de ejecución** | Fecha y hora de la última ejecución, en el formato de fecha configurado. |
| **Intervalo** | Con qué frecuencia se ejecuta la tarea, por ejemplo cada día a una hora fija. |
| **Próxima hora de ejecución** | Cuándo está programada la siguiente ejecución de la tarea. |
| **Ejecutar** | El botón de actualizar ejecuta la tarea de nuevo de inmediato. |

* **Filtrar por nombre**. Escriba el nombre de la tarea en el campo **Buscar**.
* **Ordenar**: use las pequeñas flechas junto al encabezado de una columna para ordenar la lista.
* **Reorganizar**: arrastre el encabezado de una columna para moverla.
* **Paginación**: elija **Tareas por página** (10, 15, 20 o 25) en la parte inferior y use los controles de página para recorrer la lista.

## Iniciar una tarea manualmente

Seleccione el botón de actualizar de la columna **Ejecutar**. DocBits confirma con el mensaje de que la tarea se ha vuelto a activar, o con un mensaje de error si no se pudo iniciar. La programación habitual no cambia.

{% hint style="warning" %}
Una tarea iniciada manualmente se ejecuta para toda su organización, además de su programación normal. Inicie una tarea solo si sabe lo que hace y no inicie la misma tarea repetidamente mientras sigue en ejecución. Si no está seguro de qué tarea ejecutar, consulte primero al soporte de DocBits.
{% endhint %}

**Guías relacionadas** · [Configuración de Registros](README.md)
