# Probando el modelo

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-05-modelltest-en-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-05-modelltest-en-light-20261029.png" alt="Diagrama de la prueba: subir un documento de prueba independiente y leer el resultado"></picture><figcaption><p>Evalúe con documentos de prueba independientes</p></figcaption></figure>

**Clasificación de prueba** comprueba qué tipo de documento y qué origen asigna DocBits a un documento. Utilícela después de cada entrenamiento para ver si el modelo reconoce correctamente sus documentos.

Pruebe con documentos que **no** se hayan utilizado para el entrenamiento; de lo contrario, el resultado dice poco sobre los documentos nuevos.

## Ejecutar una prueba

1. Abra **Configuración → Procesamiento de Documentos → Tipos de Documento** y seleccione **Entrenamiento modelo** en la tarjeta del tipo de documento que quiere probar.
2. Haga clic en **Clasificación de prueba**.
3. Arrastre un PDF al cuadro de diálogo o selecciónelo con el campo de carga.
4. Espere el resultado.

<figure><img src="../../../../../.gitbook/assets/model-training-test-success-20261207-es.png" alt="El cuadro de diálogo Clasificación de prueba con el archivo invoice-demo.pdf y el resultado Status Success, Doc Type INVOICE y Doc Locale de_DE, cada uno con su puntuación"><figcaption><p>Una prueba correcta muestra el estado, el tipo de documento y el origen con sus puntuaciones (el cuadro de diálogo muestra estas etiquetas en inglés).</p></figcaption></figure>
<figure><img src="../../../../../.gitbook/assets/model-training-test-failed-20261207-es.png" alt="El cuadro de diálogo Clasificación de prueba con el archivo recipe-demo.pdf y solo la insignia roja Failed junto a Status, sin tipo de documento ni puntuaciones"><figcaption><p>Una prueba fallida muestra solo la insignia <strong>Failed</strong>.</p></figcaption></figure>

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
