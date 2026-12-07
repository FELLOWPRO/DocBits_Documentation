# Gestionar datos de entrenamiento

La lista de entrenamiento de la página de [Entrenamiento del modelo](README.md) muestra por nombre de archivo los documentos de muestra que se importaron para el tipo de documento. Los ejemplos de entrenamiento que DocBits recopila automáticamente de los documentos procesados no aparecen aquí; solo se cuentan en **Exported** y **Company Σ**. Puede añadir documentos y volver a eliminarlos.

## Añadir documentos

Utilice **Importar** para añadir documentos PDF, consulte [Importar documentos de muestra para el entrenamiento del modelo](import-data-model-training.md). Un documento que ya está en la lista no se puede añadir dos veces.

## Eliminar documentos

1. Abra **Configuración → Procesamiento de Documentos → Tipos de Documento** y seleccione **Entrenamiento modelo** en la tarjeta del tipo de documento.
2. En la fila del documento, abra el menú de tres puntos de **Acciones** y elija **Delete**.

Elimine los documentos que no sean representativos, que pertenezcan a otro tipo de documento o que se hayan importado por error. **Delete** surte efecto de inmediato, no pide confirmación y no se puede deshacer.

No es posible editar un documento de entrenamiento, sus etiquetas ni sus metadatos. Para corregir una muestra, elimínela e importe el archivo corregido.

## Después de los cambios

Haga clic de nuevo en **Modelo de tren** para que el modelo utilice la lista modificada y compruebe después el resultado con [Clasificación de prueba](testing-the-model.md).
