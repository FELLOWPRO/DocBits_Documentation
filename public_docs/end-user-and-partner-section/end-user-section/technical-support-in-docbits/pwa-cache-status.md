# Comprobar la caché de la PWA

Si DocBits muestra una pantalla en blanco o sigue cargando archivos antiguos, un administrador puede consultar la versión de la aplicación, las cachés y los registros de Service Worker en el navegador afectado. Una sola lectura no basta para determinar la causa.

## Abrir el diagnóstico

Abra `/debug/pwa-cache-status` en el entorno afectado. En producción, la dirección es `https://app.docbits.com/debug/pwa-cache-status`. La página no figura en la barra lateral. Desde el panel también puede abrir la [búsqueda rápida global](../global-quick-search.md) con **Ctrl + K** (**Cmd + K** en macOS), buscar **PWA Cache Status** y pulsar **Intro** sobre el resultado.

<figure><img src="../../../.gitbook/assets/diagnostic-pwa-es-20261231.png" alt="Diagnóstico con Service Worker, versiones, cachés y cuatro acciones de mantenimiento"><figcaption><p>Los controles aparecen en inglés incluso con el perfil en español. Se han ocultado los nombres de las cachés. Las versiones y los recuentos dependen del entorno y del navegador.</p></figcaption></figure>

## Interpretar los datos

- **Service Worker** indica en **Available** si el navegador admite esta función. **Registrations** cuenta los registros del origen actual. Un **Yes** por sí solo no confirma que la PWA esté instalada, que un Service Worker controle la página ni que todo funcione correctamente.
- **Version** compara **Current**, la versión cargada, con **Stored**, el valor de referencia que el navegador guarda para ese paquete de la aplicación. **Mismatch** muestra **Yes** solo si ambos valores se conocen y son distintos. Si falta **Current** o **Stored** indica **Not set**, puede aparecer **No** aunque haya archivos antiguos.
- **Cached Items** enumera y cuenta los nombres de las cachés de CacheStorage del origen. **No caches found** solo se refiere a esta lista. No incluye los archivos individuales, la caché HTTP normal ni otros tipos de almacenamiento.

Si una función del navegador no está disponible o falla la lectura, también pueden aparecer valores vacíos o ceros.

## Elegir una acción

**Precaución** — El origen comprende el protocolo, el servidor y el puerto. La limpieza afecta a todas las rutas del mismo origen y puede borrar recursos sin conexión de otras aplicaciones. La carga siguiente podría tardar más y requerir acceso a la red.

| Acción | Efecto |
| --- | --- |
| **Reload Page** | Vuelve a cargar la página de forma normal. El navegador aún puede usar cachés y Service Workers. |
| **Clear All Caches** | Intenta eliminar todas las cachés de CacheStorage del origen y actualiza el diagnóstico. |
| **Unregister Service Workers** | Intenta anular todos los registros de Service Worker del origen y actualiza la vista. Compruebe el recuento después. |
| **Emergency Cleanup** | Intenta ambas operaciones y programa una recarga normal. Solo si ambas tienen éxito y se conoce la versión actual, DocBits intenta guardar el nuevo valor de referencia. La escritura también puede fallar. Si falla la limpieza, se conserva el valor anterior. |

## Si la pantalla sigue en blanco

1. Anote **Current**, **Stored**, **Mismatch**, los registros y los nombres de las cachés.
2. Pruebe primero **Reload Page**.
3. Si el problema continúa, confirme el origen y valore la posible pérdida de datos. Si procede, pulse **Clear All Caches**, vuelva a cargar y compare los valores.
4. Reserve **Emergency Cleanup** para una pantalla que siga en blanco. Compruebe el resultado aunque haya recibido un aviso de éxito o se haya recargado la página.
5. Si la limpieza falla, conserve el valor anterior como pista. Abra el [recopilador de depuración](../debug-collector.md) con **Ctrl + Mayús + P** y revise los datos confidenciales antes de compartir el informe con soporte.
