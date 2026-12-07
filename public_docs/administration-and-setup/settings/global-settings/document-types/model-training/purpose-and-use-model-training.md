# Propósito y Uso: Entrenamiento del Modelo

El entrenamiento del modelo mejora la forma en que DocBits reconoce sus documentos. Usted proporciona documentos PDF de muestra de un tipo de documento, inicia el entrenamiento y DocBits los utiliza para decidir, en los documentos nuevos, a qué tipo de documento y a qué origen pertenecen.

## Cuándo entrenar

* Los proveedores o diseños nuevos se clasifican con un tipo de documento incorrecto.
* Ha añadido un tipo de documento y quiere que DocBits lo reconozca automáticamente.
* En muchos documentos de un tipo de documento hay que corregir manualmente el tipo.

No hace falta entrenar con cada cambio. Los valores de campo que faltan o son incorrectos se resuelven con la [configuración de campos](../fields/README.md), los [scripts](../script/README.md) o la configuración de tablas y extracción, no con el entrenamiento del modelo.

## Qué cambia y qué hay que vigilar

* DocBits también vuelve a entrenar automáticamente cada hora, incluso a partir de documentos exportados y corregidos manualmente. Hacer clic en **Modelo de tren** solo hace que un cambio surta efecto antes.
* El entrenamiento cambia el modelo de toda su organización, no solo de un tipo de documento, y se aplica solo a los documentos nuevos. Los documentos ya clasificados no cambian. No hay reversión ni historial de versiones del modelo.
* Tras el entrenamiento, los documentos nuevos se clasifican con el modelo actualizado. Después, compruebe algunos documentos de sus tipos de documento principales, porque un modelo modificado también puede cambiar la forma en que se reconocen otros documentos.
* En un entorno de cliente, haga y pruebe los cambios en una organización de prueba antes de entrenar en producción.

Siguientes pasos: [Importar documentos de muestra](import-data-model-training.md), [Gestionar datos de entrenamiento](manage-training-data.md), [Probar el modelo](testing-the-model.md).
