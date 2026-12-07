# Inicios de sesión (Activity & Audit)

La pestaña **Sign-ins** muestra a los administradores cuándo iniciaron sesión las personas en DocBits, cómo lo hicieron y qué intentos fallaron. Sustituye a la antigua página Análisis de inicios de sesión; la dirección anterior `/settings/login-analytics` abre esta pestaña.

> **Acceso:** Abra **Ajustes → Sistema y administración → Activity & Audit** con una cuenta de administrador y elija la pestaña **Sign-ins**. Para el último inicio de sesión de un solo usuario basta con la página [Usuarios](README.md).

## Buscar inicios de sesión

| Control | Qué hace |
|---|---|
| **Search** | Encuentra los inicios de sesión de una persona. Introduzca al menos dos caracteres. |
| **Period** | Limita la lista a los últimos 7, 30 o 90 días (por defecto: 30). Los periodos más largos solo se ofrecen si el entorno conserva tanto historial. |
| **Result** | Muestra solo los inicios de sesión **Successful** o solo los **Failed**; sin selección se muestran ambos. |
| **Refresh** | Vuelve a cargar la lista. |

## Gráfico y resumen

Sobre la tabla, un gráfico muestra los inicios de sesión correctos y fallidos durante el periodo seleccionado, con una frase que resume el periodo (número de inicios de sesión y de personas distintas). Si existen intentos fallidos, la frase enlaza a ellos para que pueda filtrar la lista con un clic.

## Tabla

| Columna | Significado |
|---|---|
| **User** | La persona que inició sesión. |
| **When** | Fecha y hora del intento. |
| **Method** | Cómo inició sesión la persona: contraseña, SAML, Microsoft, Google u otro. |
| **Result** | **Successful** o **Failed**. Los intentos fallidos repetidos seguidos se muestran como una sola entrada con su número. |
| **Reason** | En los intentos fallidos, el motivo, por ejemplo una contraseña incorrecta. |
| **Browser · Device** | El navegador y el tipo de dispositivo (ordenador, tableta o móvil). |

User, When, Method y Result se pueden ordenar haciendo clic en el encabezado. La tabla muestra 10, 25 o 50 entradas por página.

Las cuentas y sus derechos se cambian en la página [Usuarios](README.md). Para saber quién creó, cambió o eliminó recursos, consulte [Access Audit](../../../log-settings/access-audit.md).
