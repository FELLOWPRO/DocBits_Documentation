# Appearance

**Appearance** permite a un administrador dar a la copia de DocBits de la organización un aspecto propio: el color primario de la aplicación, un tema de colores para el modo claro y oscuro, el radio de esquina, la densidad, las sombras y la fuente. Todos los miembros de la organización ven el resultado tras la siguiente carga de página. Nunca cambia el diseño ni lo que hace una función, solo cómo se dibuja.

> **Acceso:** Appearance es una página solo para administradores. Abra **Settings → Organization & Access → Appearance**.

## Quién puede cambiarlo

Solo los administradores de la organización pueden abrir la página y guardar o restablecer un tema. El resto de la organización solo ve el resultado.

## Diseño de la página

La barra de cabecera de la parte superior derecha contiene cuatro botones que se aplican a toda la página:

| Botón | Qué hace |
|---|---|
| **Import JSON** | Carga un archivo de tema (`.json`) en el editor. No se guarda nada hasta que haga clic en **Save**. |
| **Export** | Descarga como archivo `.json` el tema que se muestra actualmente en el editor. Está desactivado mientras el tema tenga un error (por ejemplo, una línea de anulación no válida). |
| **Reset theme** | Elimina el tema guardado de la organización tras una confirmación. Está desactivado mientras no haya ningún tema guardado para la organización. |
| **Save** | Guarda la página: el App-Color y el tema en un solo paso. Está desactivado hasta que algo haya cambiado. |

Debajo de la cabecera, la página muestra estas tarjetas, de arriba abajo. En pantallas anchas (1280 px o más) forman una columna a la izquierda y la **Preview** permanece visible a la derecha; en pantallas más estrechas, la vista previa pasa debajo de las tarjetas.

| Tarjeta | Qué contiene |
|---|---|
| **Templates** | Tres temas iniciales listos para usar (DocBits Default, Christmas, Purple Glossy). **Apply** carga uno en el editor (aún sin guardar); **Download** guarda su archivo `.json`. |
| **App-Color** | El color primario de la interfaz, que sirve, por ejemplo, para distinguir los entornos de prueba, sandbox y producción. Consulte [Definir el App-Color](global-settings/company-information/defining-app-color-in-company-settings.md). |
| **General** | Nombre del tema (hasta 64 caracteres), **Font**, **Corner radius**, **Density** y **Shadow**. |
| **Colours** | Pestañas **Light** y **Dark** con un campo de color por color, agrupados en Surfaces, Brand, Neutrals, Status, Charts y, si existe, Other. Una lista de solo lectura **Derived colours**, plegada, muestra los colores que DocBits calcula a partir de los anteriores (estados hover, anillos de foco y similares). |
| **Advanced overrides** | Una línea `--token: value` por entrada, para el caso excepcional de que los controles anteriores no cubran algo. |

Un único **Save** cubre todas las tarjetas. No hay un guardado independiente para el App-Color.

{% hint style="warning" %}
**Organisation themes are not available for this organisation.** Si la página muestra este aviso, el servicio de temas no responde para su organización, lo que ocurre cuando la organización no está en el [canal de publicación](global-settings/company-information/README.md) Nova. Entonces quedan desactivados aplicar plantillas, guardar y restablecer el tema, y sigue activo el tema predeterminado de DocBits. La tarjeta App-Color sigue funcionando y se puede guardar.
{% endhint %}

### Cambiar colores

Cada color tiene una muestra (haga clic en ella para abrir el selector de color del navegador) y un campo hexadecimal junto a ella en el que puede escribir o pegar. Deje un color vacío para mantener el valor predeterminado de DocBits para ese color: el campo muestra el valor predeterminado como texto de marcador y la muestra tiene un borde discontinuo mientras está vacía. El botón de borrar situado junto a un campo lo vacía de nuevo. Cambie entre las pestañas **Light** / **Dark** para ajustar el otro modo; un color que no establezca para el modo oscuro conserva su propio valor predeterminado de DocBits para oscuro y no copia el valor claro.

{% hint style="info" %}
Los colores se introducen en hexadecimal: `#rrggbb` o `#rrggbbaa` (con alfa). No se aceptan nombres ni valores `rgb()`, aunque el mensaje de error del campo mencione `rgb()`.
{% endhint %}

### Radio de esquina, densidad, sombra y fuente

* **Corner radius**: `None`, `Small`, `Medium` (predeterminado), `Large` o `Extra large`. Controla el redondeo de tarjetas, botones, campos de entrada y diálogos en toda la aplicación.
* **Density**: `Compact`, `Comfortable` (predeterminado) o `Spacious`. Controla la altura de botones, campos de entrada y filas de tabla, y el tamaño base del texto.
* **Shadow**: `None`, `Subtle`, `Default` o `Strong`. Controla lo marcadas que son las sombras de los elementos elevados.
* **Font**: una lista corta de fuentes incluidas (Geist es la predeterminada de DocBits; también Inter, Roboto, IBM Plex Sans, Source Sans 3, Nunito Sans, Manrope, Kanit o **System**, la fuente del sistema del visitante). Todas las fuentes ya están incluidas, no hay nada que subir.

### Advanced overrides

Para un token de diseño que los controles anteriores no ofrecen directamente (por ejemplo, una altura concreta de fila de tabla), añada una línea en **Advanced overrides**:

```
--table-row-h: 30px
```

Una anulación por línea, `--token: value`, como máximo 100 líneas y con valores de hasta 64 caracteres. Una línea no válida (sintaxis incorrecta, token duplicado, token desconocido, token que no se puede personalizar, valor prohibido o demasiado largo, o un valor que no encaja con lo que el token espera) se muestra como error bajo la caja. **Mientras alguna línea no sea válida, el tema no se puede guardar ni exportar**: corrija o elimine primero la línea. Entretanto, un App-Color modificado sí se puede guardar.

## Vista previa

Los cambios del tema actualizan inmediatamente el panel **Preview**, sin afectar a lo que ven los demás. La vista previa tiene sus propias pestañas (Overview, Buttons, Forms, Surfaces, Indicators) para que pueda comprobar el contraste y la legibilidad en las partes de la interfaz más sensibles al color. Si un cambio deja el tema no válido, la vista previa sigue mostrando la última versión válida.

La única excepción es el **App-Color**: mientras escribe o elige un color, DocBits lo aplica en vivo a la aplicación real en su propia sesión del navegador (cabecera, botones, pestañas), no solo a la vista previa. Los demás usuarios no ven nada hasta que haga clic en **Save**. Si sale de la página sin guardar, se restaura el color anterior.

## Guardar y restablecer

* **Save** escribe el App-Color y el tema para toda la organización. Está desactivado hasta que algo ha cambiado. La parte del tema solo se guarda cuando es válida y los temas de organización están disponibles. Tras un guardado correcto, todos ven el cambio después de su siguiente carga de página.
* **Reset theme** pide confirmación («Remove the organisation theme and return to the default look?») y después elimina el tema guardado de la organización y devuelve a todos al tema predeterminado de DocBits. **No** cambia el App-Color; para ello use el botón **Reset** de la tarjeta App-Color. Un restablecimiento no se puede deshacer desde la página: los colores tienen que volver a introducirse o reimportarse.
* Un guardado o restablecimiento que falla muestra el problema encima del editor y deja la página como estaba.

No hay comprobaciones de contraste antes de guardar; véase [Consejos](#consejos).

## Exportar e importar

* **Export** descarga el tema que se muestra actualmente en el editor (guardado o no) como archivo `.json` con el nombre del tema. El archivo contiene solo los colores que haya establecido, además de radio, densidad, fuente y, si se han cambiado, sombra y anulaciones. **No** es una paleta completa. Para obtener un archivo o un estado del editor con la paleta completa, aplique primero la plantilla **DocBits Default**.
* **Import JSON** lee un archivo de tema `.json` y lo carga en el editor. Aún hay que revisarlo y guardarlo para que surta efecto. Un archivo no válido, o de más de 32 KB, se rechaza con un error y no cambia nada. El App-Color no forma parte del archivo de tema.

Exportar es una forma cómoda de respaldar un tema antes de experimentar, o de copiar el aspecto de una organización a otra.

## Qué ven los usuarios

Una vez guardado, el tema se aplica a toda la aplicación, todas las páginas en modo claro y oscuro, para todos los miembros de la organización tras su siguiente carga de página (no de inmediato para las sesiones que ya están abiertas). Las suborganizaciones y las cuentas de proveedor heredan el tema de su organización principal. Restablecer devuelve a todos al aspecto predeterminado de DocBits en su siguiente carga de página, como si nunca se hubiera definido un tema de organización.

## Consejos

* **Compruebe el contraste en ambos modos.** El editor no advierte de combinaciones de bajo contraste (por ejemplo, un color de marca claro con texto claro). Use las pestañas Light y Dark de la vista previa para comprobar que el texto sigue siendo legible antes de guardar.
* **No toque los colores de estado salvo que tenga un motivo para cambiarlos.** Los colores de error, éxito, advertencia e información mantienen su significado en toda la aplicación; cambiarlos puede hacer que un error parezca un éxito a primera vista.
* **Empiece con una paleta completa.** Aplique la plantilla **DocBits Default** para obtener un valor para cada color base desde el que editar, en lugar de adivinar qué colores existen.
* **Un cambio de tema afecta a todos los usuarios de la organización en su siguiente carga de página.** No hay una vista previa para un subconjunto de usuarios; pruebe el resultado en modo claro y oscuro antes de decir al equipo que está listo.
