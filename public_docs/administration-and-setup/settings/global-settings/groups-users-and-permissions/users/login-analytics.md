# Inicios de sesión (Actividad y auditoría)

La pestaña **Iniciar sesión** muestra a los administradores cuándo iniciaron sesión las personas en DocBits, cómo lo hicieron y qué intentos fallaron. Sustituye a la antigua página Análisis de inicios de sesión; la dirección anterior `/settings/login-analytics` abre esta pestaña.

> **Acceso:** Abra **Ajustes → Sistema y administración → Actividad y auditoría** con una cuenta de administrador y elija la pestaña **Iniciar sesión**. Para el último inicio de sesión de un solo usuario basta con la página [Usuarios](README.md).

<figure><img src="../../../../../.gitbook/assets/users-signins-20261207-es.png" alt="Página Actividad y auditoría con la pestaña Iniciar sesión abierta, con el gráfico Inicios de sesión por día y la tabla de inicios de sesión; los nombres de usuario son marcadores de posición"><figcaption><p>La pestaña <strong>Iniciar sesión</strong> con el gráfico y la tabla. Los nombres de usuario son marcadores de posición.</p></figcaption></figure>

## Buscar inicios de sesión

| Control | Qué hace |
|---|---|
| **Buscar usuario** | Encuentra los inicios de sesión de una persona. Introduzca al menos dos caracteres. |
| **7D / 30D / 90D** | Limita la lista a los últimos 7, 30 o 90 días (por defecto: 30). Los periodos más largos solo se ofrecen si el entorno conserva tanto historial. |
| **Resultado** | Muestra solo los inicios de sesión **Exitoso** o solo los **Falló**; sin selección se muestran ambos. |
| **Actualizar** | Vuelve a cargar la lista. |

## Gráfico y resumen

Sobre la tabla, un gráfico muestra los inicios de sesión correctos y fallidos durante el periodo seleccionado, con una frase que resume el periodo (número de inicios de sesión y de personas distintas). Si existen intentos fallidos, la frase enlaza a ellos para que pueda filtrar la lista con un clic.

## Tabla

| Columna | Significado |
|---|---|
| **Usuario** | La persona que inició sesión. |
| **Cuando** | Fecha y hora del intento. |
| **Método** | Cómo inició sesión la persona: contraseña, SAML, Microsoft, Google u otro. |
| **Resultado** | **Exitoso** o **Falló**. Los intentos fallidos repetidos seguidos se muestran como una sola entrada con su número. |
| **Razón** | En los intentos fallidos, el motivo, por ejemplo una contraseña incorrecta. |
| **Navegador · Dispositivo** | El navegador y el tipo de dispositivo (ordenador, tableta o móvil). |

Usuario, Cuando, Método y Resultado se pueden ordenar haciendo clic en el encabezado. La tabla muestra 10, 25 o 50 entradas por página.

Las cuentas y sus derechos se cambian en la página [Usuarios](README.md). Para saber quién creó, cambió o eliminó recursos, consulte [Access Audit](../../../log-settings/access-audit.md).
