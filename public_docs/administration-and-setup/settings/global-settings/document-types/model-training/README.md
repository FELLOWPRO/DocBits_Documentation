# Entrenamiento del modelo

La propia página se titula **Modelo de tren**. Solo los administradores pueden abrirla.

<figure><img src="../../../../../.gitbook/assets/model-training-page-en-20261010.png" alt="Página Train Model del tipo de documento Invoice con las métricas de muestra, Import, Train model, Test classification y la lista de documentos de entrenamiento"><figcaption><p><em>Imagen · inglés</em> — La página muestra las métricas de muestra, las acciones Importar, Modelo de tren y Clasificación de prueba, y la lista de documentos de entrenamiento.</p></figcaption></figure>

## Descripción general

El entrenamiento del modelo enseña a DocBits a reconocer sus documentos. Los administradores importan documentos PDF de muestra, inician el entrenamiento y comprueban después con documentos nuevos si DocBits asigna el tipo de documento y el origen correctos. Consulte [Propósito y uso](purpose-and-use-model-training.md) para saber cuándo merece la pena entrenar.

La página es una sola página: no tiene pestañas, ni historial de entrenamientos, ni panel de estado.

Abra la página en **Configuración → Procesamiento de Documentos → Tipos de Documento** y seleccione **Entrenamiento modelo** en la tarjeta del tipo de documento.

## Funciones y opciones principales

1. **Resumen de métricas** (sobre la lista):
   * **Sample**: número de documentos de muestra importados que aparecen en la lista inferior.
   * **Exported**: número de documentos procesados por su organización que DocBits ha recopilado automáticamente como ejemplos de entrenamiento (por ejemplo, documentos exportados o corregidos manualmente de este tipo). Solo se muestra si el valor es superior a cero.
   * **Company Σ**: todos los ejemplos de entrenamiento de este tipo de documento en su organización: las muestras importadas más las recopiladas automáticamente. Solo se muestra si el valor es superior a cero.
   * **Overall Σ**: el mismo recuento para este tipo de documento en todas las organizaciones de la plataforma. Es un contador de toda la plataforma, no un recuento de sus propios documentos. Solo se muestra si el valor es superior a cero.
2. **Opciones de entrenamiento y prueba**:
   * **Importar**: añade documentos de muestra a la lista de entrenamiento. Solo se aceptan archivos PDF. Consulte [Importar documentos de muestra para el entrenamiento del modelo](import-data-model-training.md).
   * **Modelo de tren**: inicia el entrenamiento del modelo de clasificación de toda su organización, no solo de este tipo de documento. Utiliza sus muestras importadas y los ejemplos de entrenamiento que DocBits ha recopilado automáticamente. El entrenamiento se ejecuta en segundo plano y puede tardar varios minutos. DocBits muestra un mensaje cuando ha comenzado y comprueba el progreso aproximadamente cada 10 segundos; pasados 30 minutos, la página indica que el entrenamiento sigue en curso, pero continúa en el servidor. Si el entrenamiento falla, aparece un mensaje de error.
   * **Clasificación de prueba**: comprueba qué tipo de documento y qué origen asigna DocBits a un documento PDF que usted sube. Consulte [Probar el modelo](testing-the-model.md).
3. **Lista de documentos de entrenamiento**:
   * **Nombre**: nombre de archivo de cada documento de entrenamiento importado.
   * **Acciones** (el menú de tres puntos de cada fila): **Delete** elimina ese documento de la lista de inmediato, sin confirmación, y no se puede deshacer. Consulte [Gestionar datos de entrenamiento](manage-training-data.md).

## Requisitos y límites

* Solo los administradores pueden abrir la página.
* **Modelo de tren** y **Clasificación de prueba** están siempre disponibles; no hay un número mínimo de documentos importados. Los resultados solo son significativos con suficientes muestras variadas.
* Un documento que ya está en la lista no se puede importar de nuevo.
* El entrenamiento afecta a toda la organización y se aplica solo a los documentos **nuevos**. Los documentos ya clasificados no se vuelven a clasificar.
* No hay reversión: un entrenamiento nuevo sustituye al modelo anterior y no hay versiones del modelo a las que volver. Si los resultados empeoran, corrija la lista de entrenamiento y entrene de nuevo.
* DocBits también vuelve a entrenar automáticamente cada hora, incluso a partir de documentos exportados y corregidos manualmente, de modo que el modelo cambia aunque usted no haga clic en **Modelo de tren**. El botón solo hace que el cambio surta efecto antes.
* Importar y entrenar cambian la forma en que DocBits reconoce los documentos nuevos. Después de cada entrenamiento, compruebe el efecto con **Clasificación de prueba** y algunos documentos reales.

## Problemas frecuentes

| Problema | Qué hacer |
| --- | --- |
| La importación se rechaza como «invalid file type» | Solo se pueden importar archivos PDF. Convierta antes los demás formatos. |
| La importación se rechaza como «already uploaded» | El documento ya está en la lista de entrenamiento. Elija otros documentos. |
| El mensaje indica que el entrenamiento sigue en curso | El entrenamiento continúa en segundo plano. Espere unos minutos y ejecute **Clasificación de prueba**. |
| Clasificación de prueba muestra **Failed** | El tipo de documento encontrado no coincide con este tipo de documento. El resultado solo muestra la insignia **Failed**, sin el tipo encontrado ni las puntuaciones. Importe más muestras, y más variadas, de este tipo, entrene de nuevo y repita la prueba. Consulte [Mejores prácticas](best-practices.md). |
