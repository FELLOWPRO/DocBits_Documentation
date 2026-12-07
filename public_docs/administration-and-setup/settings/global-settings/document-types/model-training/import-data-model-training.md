# Importar documentos de muestra para el entrenamiento del modelo

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-04-trainingsimport-en-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-04-trainingsimport-en-light-20261029.png" alt="Diagrama de los pasos de importación: preparar documentos PDF, elegir el formato, importarlos a la lista de entrenamiento"></picture><figcaption><p>Preparar, importar y comprobar documentos de muestra</p></figcaption></figure>

Importar añade documentos de muestra a la lista de entrenamiento de un tipo de documento. **Modelo de tren** utiliza las muestras importadas junto con los ejemplos de entrenamiento que DocBits recopila automáticamente de sus documentos procesados.

## Preparar los documentos

* Utilice archivos PDF. Los demás tipos de archivo se rechazan con el mensaje de que solo se pueden subir archivos PDF.
* Elija documentos que representen los diseños, idiomas y proveedores que procesa. Varios ejemplos distintos son mejores que muchas copias del mismo diseño.
* Elimine los duplicados. Un documento que ya está en la lista se rechaza como «already uploaded».
* Mantenga separados los documentos de prueba y los de entrenamiento. Consulte [Probar el modelo](testing-the-model.md).

## Importar los documentos

1. Abra **Configuración → Procesamiento de Documentos → Tipos de Documento** y seleccione **Entrenamiento modelo** en la tarjeta del tipo de documento.
2. Haga clic en **Importar**. Se abre el cuadro de diálogo **Document Uploader**.
3. Elija el **Formato de cantidad y fecha** que coincida con los archivos. Se almacena como origen de la muestra, que es lo que DocBits aprende como origen de sus documentos. Por ejemplo, `1.234,56` y `1,234.56` utilizan separadores distintos, y `05/06/2026` se lee según el formato seleccionado.
4. Arrastre los archivos PDF al cuadro de diálogo o selecciónelos con el campo de carga.

<figure><img src="../../../../../.gitbook/assets/model-training-import-dialog-format-20261207-es.png" alt="El cuadro de diálogo Cargador de documentos abierto desde Entrenar modelo con United States elegido en el campo Formato de cantidad y fecha, el área Arrastrar y soltar archivos aquí y el campo Subir; sin archivos seleccionados"><figcaption><p>El cuadro de diálogo <strong>Cargador de documentos</strong> con un formato elegido: seleccione primero el formato de cantidad y fecha y después los archivos.</p></figcaption></figure>

Tras la carga, los documentos aparecen en la lista de entrenamiento. Si se rechaza la carga, el mensaje indica el motivo (tipo de archivo incorrecto o ya subido).

## Siguiente paso

Cuando la lista contenga suficientes documentos variados, haga clic en **Modelo de tren** en la página de [Entrenamiento del modelo](README.md). No hay un número mínimo fijo de documentos. El entrenamiento se aplica a toda su organización, no solo a este tipo de documento.
