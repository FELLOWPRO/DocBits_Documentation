# Uso de las acciones

El menú **Acciones** de un subtipo también ofrece **Copiar** y **Eliminar**. Ábralo desde **Ajustes → Procesamiento de documentos → Tipos de documento → Subtipos de documento**, en la fila del subtipo. Las demás entradas (**Campos**, **Layout Builder**, **Scripts**) se describen en [Configurar subtipos](configure-subtypes.md).

## Copiar un subtipo

Use **Copiar** cuando un subtipo nuevo deba partir de uno existente, por ejemplo una segunda variante de proveedor con pequeñas diferencias.

1. En la fila del subtipo, abra **Acciones** y seleccione **Copiar**.
2. En el diálogo **Clone Sub Document Type**, mantenga el nombre sugerido (termina en `_copy`) o introduzca uno más claro.
3. Seleccione **Guardar** para crear la copia, o **Cancelar** para salir sin crearla.

<figure><img src="../../../../.gitbook/assets/image (78).png" alt="Diálogo Clone Sub Document Type que duplica un subtipo como copia con los botones Cancelar y Guardar"><figcaption></figcaption></figure>

La copia parte de los campos, los ajustes de campo y los diseños del original. Los scripts **no** se copian; vuelva a asignarlos a la copia en **Scripts**. El título de la copia es inicialmente igual a su nombre, así que cámbielo en **Editar** si desea otro nombre visible. Los cambios en la copia no modifican el original.

## Eliminar un subtipo

1. En la fila del subtipo, abra **Acciones** y seleccione **Eliminar**.
2. Confirme el mensaje **Are you sure?** con **Delete**.

{% hint style="warning" %}
Al eliminar solo se quita el propio subtipo; el tipo de documento superior y sus documentos no se eliminan. Elimine un subtipo únicamente cuando ya no se necesite y compruebe antes si todavía lo utilizan documentos o proveedores. La interfaz no ofrece deshacer; si solo desea probar algo, use **Copiar** y trabaje sobre la copia.
{% endhint %}
