# Probando el modelo

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-05-modelltest-en-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-05-modelltest-en-light-20261029.png" alt="Diagrama de la prueba: subir un documento de prueba independiente y leer el resultado"></picture><figcaption><p>Evalúe con documentos de prueba independientes</p></figcaption></figure>

**Clasificación de prueba** comprueba qué tipo de documento y qué origen asigna DocBits a un documento. Utilícela después de cada entrenamiento para ver si el modelo reconoce correctamente sus documentos.

Pruebe con documentos que **no** se hayan utilizado para el entrenamiento; de lo contrario, el resultado dice poco sobre los documentos nuevos.

## Ejecutar una prueba

1. Abra **Configuración → Procesamiento de Documentos → Tipos de Documento** y seleccione **Entrenamiento modelo** en la tarjeta del tipo de documento que quiere probar.
2. Haga clic en **Clasificación de prueba**.
3. Arrastre un PDF al cuadro de diálogo o selecciónelo con el campo de carga.
4. Espere el resultado.

<figure><img src="../../../../../.gitbook/assets/site-extra-model-training-overview-en.png" alt="Página Train Model con los botones Import, Train model y Test classification sobre la lista de documentos de entrenamiento"><figcaption><p>El botón Clasificación de prueba está junto a Modelo de tren.</p></figcaption></figure>

## Leer el resultado

| Resultado | Significado |
| --- | --- |
| **Status** | **Success** si el tipo de documento encontrado es igual al tipo de documento que se prueba; en caso contrario, **Failed**. |
| **Doc Type** y **Doc Type Score** | El tipo de documento que encontró DocBits y su grado de confianza, en porcentaje. Solo se muestra con **Success**. |
| **Doc Locale** y **Doc Locale Score** | El origen (país o idioma) que encontró DocBits y su grado de confianza, en porcentaje. Solo se muestra con **Success**. |

Con **Failed**, DocBits solo muestra la insignia. No muestra qué tipo de documento se encontró ni ninguna puntuación. La prueba utiliza la clasificación actual de su organización, incluidas sus reglas de clasificación, y no solo el modelo entrenado.

Una única prueba correcta no garantiza el mismo resultado para todos los documentos futuros. Pruebe varios documentos, incluidos distintos proveedores y diseños, y anote cuáles fallan.

## Si las pruebas fallan

Importe más muestras, y más variadas, del tipo de documento que falla, entrene de nuevo y repita la prueba con los mismos documentos. Consulte [Mejores prácticas](best-practices.md).
