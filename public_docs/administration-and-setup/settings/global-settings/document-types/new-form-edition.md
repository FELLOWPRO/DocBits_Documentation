# Configurar una nueva versión de un formulario

Si un formulario que DocBits ya procesa cambia de un año a otro, puede que aparezcan campos nuevos o que algunos cambien de posición. Para procesar ambas versiones, copie el subtipo anterior y configure la copia como otro subtipo del mismo tipo de documento. Conserve el anterior mientras sigan llegando formularios antiguos. La configuración se realiza en cada organización y no requiere programación.

## Procedimiento

Realice los pasos 2 a 9 en la **organización de pruebas**. Modifique la **organización de producción** en el paso 10, una vez superadas las pruebas.

1. **Compare las dos versiones.** Revise los campos, sus posiciones y el número de páginas. Anote cada diferencia para poder configurarla y guarde un ejemplo de cada versión para el paso 9.
2. **Copie el subtipo anterior.** En **Subtipos de documento**, abra **Acciones** en el subtipo anterior y seleccione **Copiar**. Incluya el año de la nueva versión en el nombre, ya que después no podrá cambiarlo. Abra **Editar** y defina el título. Consulte [Uso de las acciones](using-actions.md).
3. **Revise los campos y el diseño.** La copia incluye los diseños y los campos de los grupos propios del subtipo. Vuelva a añadir los campos que se agregaron a un grupo del tipo de documento. Algunos ajustes, como la lista de valores o la etiqueta del campo, también pueden faltar. Compare cada campo con el del subtipo anterior. Además de revisar la lista de ajustes, compruebe un documento de prueba procesado con el subtipo nuevo. Añada, quite o mueva los campos según corresponda. Para el paso 8, anote todos los campos añadidos, renombrados o eliminados. Consulte [Configurar subtipos](configure-subtypes.md).
4. **Vuelva a vincular los scripts.** Los scripts exclusivos del subtipo anterior no se copian. En el [apartado de scripts](configure-subtypes.md#guiones), vincule y active los que necesite la nueva versión.
5. **Defina cómo se asigna el nuevo subtipo.** La copia no modifica las reglas existentes. Las que especifican el subtipo anterior seguirán asignándolo incluso a los formularios nuevos.
   * Revise todas las [reglas de clasificación](../../document-processing/classification-and-extraction/README.md#classification-rules) que indiquen el subtipo anterior. Cree una regla para el nuevo subtipo con un patrón exclusivo de la nueva versión, por ejemplo, su código de barras. El cuadro de diálogo no acepta patrones que ya utiliza otra regla. Si modifica la regla anterior, los formularios antiguos que coincidan también recibirán el nuevo subtipo.
   * Si utiliza [modelos de IA](../../document-processing/classification-and-extraction/README.md#ai-models), compruebe el subtipo de documento de cada etiqueta. El editor de etiquetas no ofrece esta opción. Pida a su consultor de DocBits que cambie la asignación.
6. **Revise las demás referencias al subtipo anterior.** Estas configuraciones no se amplían automáticamente a la copia. Añada el nuevo subtipo donde necesite el mismo comportamiento y mantenga el anterior mientras lleguen formularios antiguos.
   * Compruebe las [condiciones](rule-conditions-applies-when.md) sobre el subtipo de documento en las reglas de validación, transformación y selección de diseño.
   * Revise las [reglas de selección de diseño](layout-manager/layout-selection-rules.md) que apuntan a un diseño anterior. La copia tiene diseños propios.
   * Revise los [flujos de trabajo](../../../workflow/README.md) con condiciones sobre el subtipo.
   * Compruebe los scripts de todo el tipo de documento cuyo código evalúa el subtipo.
7. **Importe ejemplos y entrene el modelo.** [Importe archivos PDF de ejemplo](model-training/import-data-model-training.md) de la nueva versión e inicie el entrenamiento. Afecta a toda la organización y solo se aplica a documentos nuevos. [Pruebe la clasificación](model-training/testing-the-model.md) antes de utilizar el resultado. El entrenamiento guarda el tipo de documento y el origen del ejemplo, pero no el subtipo. Por eso sigue siendo necesario el paso 5.
8. **Actualice la exportación.** DocBits selecciona la configuración de exportación por tipo de documento, por lo que ambas versiones comparten la misma configuración.
   * Añada al archivo de asignación o de exportación, por ejemplo, al XML de salida, cada campo nuevo del paso 3 que requiera el sistema de destino. Revise las entradas de los campos renombrados o eliminados y conserve las que aún necesita la versión anterior. Consulte [Exportación](../../document-processing/export/README.md).
   * El ajuste para exportar líneas de pedido de compra sin correspondencia se guarda por subtipo y no se copia. La página de configuración de pedidos no permite elegir el subtipo. Si el anterior tiene un valor propio, pida a su consultor de DocBits que lo configure para el nuevo.
9. **Pruebe con documentos reales.** En la organización de pruebas, procese varios formularios nuevos y al menos uno antiguo. Compruebe el subtipo, los valores de los campos, el diseño, el flujo de trabajo y el resultado de la exportación. Si el subtipo es incorrecto, vuelva al paso 5.
10. **Repita la configuración en producción.** Repita los pasos 2 a 8 y compruebe los primeros documentos procesados. La clave interna del subtipo incluye la organización. Vuelva a elegir o introducir el subtipo en las reglas en lugar de copiar el valor de pruebas. Elimine el anterior solo cuando ya no lleguen formularios antiguos ni queden documentos de esa versión.

Solo tendrá que desplegar software si un script, una exportación o una integración necesita código nuevo.

## Responsabilidades y comprobaciones

| Paso | Requisito | Responsable | Evidencia |
| --- | --- | --- | --- |
| 1. Comparar formularios | Formulario nuevo y subtipo anterior | Consultor | Notas y archivos de ejemplo |
| 2. Copiar el subtipo | Paso 1 | Administrador | Nuevo subtipo en la lista con nombre y título |
| 3. Revisar campos y diseño | Pasos 1 y 2 | Administrador | Comparación de ajustes, vista previa del diseño y lista de cambios |
| 4. Vincular scripts | Pasos 2 y 3 | Administrador | Lista de scripts activos |
| 5. Definir la asignación | Paso 2 | Administrador | Regla de clasificación con el nuevo subtipo |
| 6. Revisar referencias | Pasos 2 y 3 | Administrador | Lista de reglas y flujos revisados |
| 7. Importar y entrenar | Paso 1 y ejemplos | Administrador | Lista de entrenamiento y resultado de la prueba de clasificación |
| 8. Actualizar la exportación | Lista de campos del paso 3 | Responsable del ERP | Archivo de asignación con los nuevos campos |
| 9. Probar documentos | Pasos 3 a 8 | Consultor | Documentos procesados de ambas versiones |
| 10. Configurar en producción | Prueba del paso 9 superada | Administrador | Subtipo en producción y primeros documentos procesados |

## Páginas relacionadas

* [Subtipos de documento](document-sub-types.md)
* [Configurar subtipos](configure-subtypes.md)
* [Uso de las acciones](using-actions.md)
* [Entrenamiento del modelo](model-training/README.md)
* [Clasificación y extracción](../../document-processing/classification-and-extraction/README.md)
* [Condiciones de la regla (se aplica cuando)](rule-conditions-applies-when.md)
* [Exportar](../../document-processing/export/README.md)
