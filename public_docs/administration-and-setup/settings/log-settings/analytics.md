# Analítica

> **This page describes a screen that DocBits no longer shows.** DocBits sustituyó la página **Analytics** por **Activity & Audit**, y `/settings/analytics` abre ahora el tab **Sign-ins** en ella. Consulte [Análisis de inicios de sesión](../global-settings/groups-users-and-permissions/users/login-analytics.md). Las secciones siguientes describen la pantalla anterior.

Abra **Settings → Activity Logging → Analytics** con una cuenta de administrador de la organización. Esta página reúne la actividad de los registros, los eventos de autenticación, el uso de la API y una vista ejecutiva. Empiece por **Logs Analytics**. Seleccione **View Event Logs** para abrir la lista de eventos e investigar una entrada concreta.

<figure><img src="../../../.gitbook/assets/dbdc-13-analytics-overview-es-20261030-final.png" alt="Vista actual de Analítica en Dev en español con cuatro pestañas, filtros de tiempo, gravedad y servicio, y cuatro tarjetas de resumen"><figcaption><p>Vista actual de Dev en español. Los contadores pertenecen al entorno de pruebas y serán distintos en su organización.</p></figcaption></figure>

## Pestañas

| Pestaña | Descripción |
|---------|-------------|
| **Logs Analytics** | Distribución de la gravedad de los registros, evolución temporal y desglose por servicio. |
| **Auth Security** | Eventos de autenticación, intentos de inicio de sesión y métricas de seguridad. |
| **API Metrics** | Volumen de solicitudes a la API, tiempos de respuesta y tasas de error. |
| **Executive Dashboard** | Vista general para administradores de la organización; su disponibilidad depende del rol. |

Cada pestaña tiene sus propios controles de periodo. Compruebe de nuevo el periodo seleccionado al cambiar de pestaña.

## Filtros de registros

| Filtro | Descripción |
|--------|-------------|
| **Time Range** | Elija **Last Hour**, **Today**, **Last 7 Days**, **Last 30 Days** o **Custom**. La opción personalizada muestra campos de fecha y hora de inicio y fin. |
| **Severity** | Pulse **Debug** (Debug), **Info**, **Warning** o **Error** para incluir o excluir ese nivel. El número de cada filtro muestra su recuento actual. |
| **Service** | Seleccione uno o varios servicios cuyos eventos quiera consultar. |

## Tarjetas de resumen

Debajo de los filtros aparecen cuatro tarjetas:

| Tarjeta | Descripción |
|---------|-------------|
| **Peak Activity** | Momento con mayor volumen de registros y su recuento. |
| **Errors** | Número de errores del periodo seleccionado. |
| **Warnings** | Número de advertencias del periodo seleccionado. |
| **Top Source** | Servicio que genera más registros, con su recuento. |

## Supervisión de usuarios reales (RUM)

Cuando hay telemetría del navegador, la sección RUM muestra métricas de rendimiento del frontend. Los datos disponibles dependen del entorno y del periodo. Un gráfico vacío, un mensaje de falta de datos o un indicador de carga no constituye un resultado medido.

## Gráficos de registros y descargas

En **Logs Analytics**, elija una de estas vistas:

| Vista | Descripción |
|-------|-------------|
| **Severity** | Gráfico circular con la distribución de los niveles de registro. |
| **Timeline** | Gráfico de líneas con el volumen de registros a lo largo del tiempo. |
| **Service** | Gráfico de barras con el desglose por servicio. |

En el gráfico **Timeline**, abra el menú de la esquina superior derecha y elija **Download SVG**, **Download PNG** o **Download CSV**. Estas opciones corresponden al gráfico mostrado; otros gráficos pueden no ofrecer la misma barra de herramientas.

Si no hay datos disponibles, pruebe un **Time Range** más amplio o menos filtros de **Severity**.

## Errores de JavaScript con rastreos de pila

Cuando esta tarjeta está disponible, su etiqueta de entorno indica el ámbito de los errores, por ejemplo **dev only**. La tarjeta enumera excepciones recientes del navegador, con un límite de 24 horas. **Copy all JSON** copia las entradas cargadas actualmente en esta tarjeta, en lugar del registro completo de eventos. El botón está desactivado cuando no hay entradas.

Si hay una entrada, pulse su mensaje para desplegar la traza de pila. Las acciones de la fila copian esa entrada como JSON o copian su traza de pila. El enlace a una traza solo aparece si la entrada tiene un identificador de traza.

**Guías relacionadas** · [Configuración de Registros](README.md)
