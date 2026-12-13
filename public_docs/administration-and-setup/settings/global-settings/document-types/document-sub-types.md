# Subtipos de documento

Los subtipos de documento son versiones especializadas de un tipo de documento. Bajo el tipo de documento principal **Factura**, por ejemplo, puede haber subtipos como *Factura estándar*, *Factura proforma* y *Factura de abono*, cada uno con requisitos de datos o reglas de procesamiento ligeramente distintos.

## Por qué son útiles los subtipos

* **Requisitos de procesamiento específicos**: las distintas variantes de un mismo tipo de documento suelen necesitar campos, flujos de aprobación o reglas de validación diferentes.
* **Personalización de la organización**: los subtipos permiten adaptar el procesamiento de documentos a sus propios procesos en lugar de depender de una configuración genérica.
* **Estructura clara**: los usuarios pueden moverse entre las variantes de un tipo de documento y ver solo la información que pertenece a aquella con la que trabajan.
* **Coherencia y precisión**: los subtipos estandarizados capturan la misma información con la misma estructura en todos los documentos de esa variante.
* **Procesamiento eficiente**: las plantillas y los flujos de trabajo preconfigurados de un subtipo reducen el esfuerzo manual y los errores.

## Abrir los subtipos de un tipo de documento

1. Vaya a **Ajustes → Procesamiento de documentos → Tipos de documentos**.
2. En la tarjeta del tipo de documento, seleccione **Subtipos de documentos**.

<figure><img src="../../../../.gitbook/assets/document-types-list-en.png" alt="Página de ajustes Tipos de documentos con la tarjeta Factura y su fila de acciones con Diseños, Campos, Tablas, Reglas de validación, Reglas de transformación, Scripts, Entrenamiento del modelo, E-Doc, Subtipos de documentos y Registros"><figcaption><em>Imagen · inglés</em> — Subtipos de documentos es una de las acciones de cada tarjeta de tipo de documento.</figcaption></figure>

La página enumera los subtipos de ese tipo de documento con su **Nombre** y las **Acciones** disponibles para cada uno.

<figure><img src="../../../../.gitbook/assets/subtypes-list-20261207-es.png" alt="Página Subtubos de documentos de un tipo de documento personalizado con el botón Nuevo y las columnas Nombre y Acciones"><figcaption>Los subtipos del tipo de documento seleccionado; un tipo de documento sin subtipos muestra una lista vacía.</figcaption></figure>

## Acciones de un subtipo

Cada fila ofrece las siguientes acciones:

* **Campos**: configure qué campos de datos pertenecen al subtipo y cómo se gestionan.
* **Creador de diseño**: abra el diseño de este subtipo y cambie cómo se organizan los campos.
* **Guiones** (scripts): asocie o edite los scripts que se ejecutan al procesar un documento de este subtipo.
* **Copiar**: duplique el subtipo como punto de partida para uno nuevo.
* **Editar**: cambie el **Título** del subtipo. El **Nombre** se muestra, pero no se puede cambiar.
* **Borrar**: elimine el subtipo cuando ya no sea necesario.

## Agregar un subtipo

Cree un subtipo solo cuando la variante necesite sus propios campos, diseño o scripts. Si las diferencias son pequeñas, un único tipo de documento es más sencillo de mantener. Utilice nombres claros y coherentes para que otros administradores distingan los subtipos.

1. Seleccione **Nuevo** encima de la tabla.
2. Introduzca un **Nombre**. Puede contener letras, dígitos, guiones y guiones bajos, y DocBits lo almacena en mayúsculas. Debe ser único dentro del tipo de documento y no se puede cambiar después.
3. Introduzca un **Título** para el subtipo. Ambos campos son obligatorios.
4. Seleccione **Guardar** para crear el subtipo, o **Cancelar** para salir sin crearlo.

<figure><img src="../../../../.gitbook/assets/subtypes-create-dialog-20261207-es.png" alt="Cuadro de diálogo Crear un nuevo tipo de documento de la página Subtubos de documentos con los campos Nombre y Título y los botones Cancelar y Guardar"><figcaption>Un subtipo nuevo se crea en el cuadro de diálogo Crear un nuevo tipo de documento.</figcaption></figure>

Tras guardar, el nuevo subtipo aparece en la lista. Sus campos, diseño y scripts no se definen en el cuadro de diálogo **Nuevo**; abra el menú **Acciones** de la fila y siga [Configurar subtipos](configure-subtypes.md). Para copiar o eliminar un subtipo, consulte [Usar acciones](using-actions.md).
