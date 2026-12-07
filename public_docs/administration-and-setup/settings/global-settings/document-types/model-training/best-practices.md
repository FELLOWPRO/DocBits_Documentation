# Mejores prácticas

* **Utilice muestras representativas.** Importe varios documentos por cada diseño y proveedor que procese, no muchas copias del mismo. Asegúrese de que cada muestra pertenezca realmente al tipo de documento que entrena.
* **Importe solo archivos PDF** y seleccione el **Formato de cantidad y fecha** correspondiente en el cargador. Consulte [Importar documentos de muestra](import-data-model-training.md).
* **Mantenga separados los documentos de prueba.** No pruebe nunca con documentos que haya utilizado para entrenar. Consulte [Probar el modelo](testing-the-model.md).
* **Compruebe después de cada entrenamiento.** Ejecute **Clasificación de prueba** con documentos de sus tipos de documento principales, no solo del que ha entrenado.
* **Depure la lista.** Elimine las muestras erróneas o que ya no sean representativas (Delete no se puede deshacer) y entrene de nuevo. Consulte [Gestionar datos de entrenamiento](manage-training-data.md).
* **Entrene primero en una organización de prueba** cuando trabaje para un entorno de cliente, y entrene en producción solo cuando los resultados sean buenos.
