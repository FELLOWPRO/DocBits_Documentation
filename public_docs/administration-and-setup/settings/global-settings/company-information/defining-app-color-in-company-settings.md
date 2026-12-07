# Definir el color de la aplicación

## Descripción general

El ajuste **Color de la aplicación** permite a un administrador definir el color principal de la interfaz de DocBits para la organización. Su uso principal es distinguir entornos, por ejemplo un entorno de pruebas, sandbox y producción: cuando cada uno tiene un aspecto distinto, los usuarios advierten de inmediato en qué entorno trabajan y es menos probable que realicen una acción crítica en el entorno equivocado.

El color de la aplicación es una tarjeta de la página **Appearance**. Appearance también controla el tema de color completo, el radio de esquina, la densidad, la sombra y la fuente; consulte [Appearance](../../appearance.md). Esta página describe únicamente la tarjeta del color de la aplicación, que ya no forma parte de la página Información de la empresa.

## Dónde encontrarlo

Abra **Ajustes → Organización y Acceso → Appearance** (solo para administradores de la organización) y busque la tarjeta **Color de la aplicación** (*Personalice los colores y la marca de la aplicación para diferentes entornos*). La tarjeta está debajo de **Templates** y encima de **General**.

## Establecer el color de la aplicación

1. Haga clic en el icono del cuentagotas situado a la derecha del campo **Color**. Se abre un selector de color. Como alternativa, escriba un valor hexadecimal en el campo: tres o seis dígitos, con o sin el `#` inicial (por ejemplo `#2388AE` o `2388ae`); se admiten mayúsculas y minúsculas.
2. Elija el color. El campo **Color** muestra el valor hexadecimal del color seleccionado. Mientras escribe o elige, DocBits aplica el color en directo a la aplicación en su propia sesión del navegador, de modo que puede valorarlo enseguida. Los demás usuarios todavía no ven nada. Si abandona la página sin guardar, se restablece el color anterior.
3. Haga clic en el botón **Guardar** de la barra de encabezado de la página Appearance. No hay un guardado independiente para el color de la aplicación: el mismo botón guarda también los cambios de tema que haya realizado. Tras guardar, la interfaz utiliza el nuevo color.

Para volver al color predeterminado **#2388AE**, haga clic en **Restablecer** en la tarjeta del color de la aplicación. Esto solo introduce el valor predeterminado en el campo (el botón está desactivado mientras ya esté establecido el valor predeterminado); el cambio surte efecto cuando haga clic en **Guardar**. El botón **Reset theme** del encabezado de la página no modifica el color de la aplicación; consulte [Appearance](../../appearance.md#guardar-y-restablecer).

<figure><img src="../../../../.gitbook/assets/appearance-app-color-20261207-es.png" alt="Tarjeta Color de la aplicación de la página Apariencia con el selector de color abierto"><figcaption><p>La tarjeta Color de la aplicación con el selector de color abierto mediante el icono del cuentagotas.</p></figcaption></figure>

Si en la página Appearance aparece el aviso «Organisation themes are not available for this organisation», solo está bloqueada la parte del tema. El color de la aplicación se puede seguir cambiando y guardando.

## Elegir colores que distingan los entornos

* Asigne a cada entorno un color claramente distinto, por ejemplo un color cálido como amarillo o naranja para un entorno de pruebas, azul para un sandbox y el color predeterminado para producción.
* Elija colores con suficiente contraste con el texto blanco y los fondos blancos. Un color muy claro (blanco o gris claro) puede dificultar la lectura de botones y texto.
* Acuerde el esquema de colores con su equipo y documéntelo, para que cada nuevo entorno lo siga.

## Páginas relacionadas

* [Appearance](../../appearance.md)
* [Información de la empresa](README.md)
