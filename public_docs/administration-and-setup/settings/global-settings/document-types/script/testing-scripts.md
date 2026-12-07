# Prueba de scripts

Un script cambia automáticamente los datos del documento. Un script defectuoso puede escribir valores erróneos en todos los documentos de un tipo de documento, así que pruebe cada script antes de que se ejecute con documentos reales. Esto es especialmente importante en entornos de cliente como sandbox, demo y producción.

El editor de scripts no tiene un botón **Test**. Un script se prueba procesando documentos reales o de prueba, como se describe a continuación.

## Cómo probar un script

1. **Trabaje primero en una organización de prueba o en un entorno de desarrollo.** No pruebe un script nuevo en producción.
2. **Mantenga el script inactivo mientras lo prueba.** Cree el script o un borrador de la versión modificada y déjelo inactivo, o desactívelo. Consulte [Activación y administración de scripts](script-activation-and-management.md): una versión publicada es de solo lectura, así que los cambios se hacen en un borrador y solo se activan cuando están listos.
3. **Elija documentos representativos.** Incluya un documento normal, documentos con valores ausentes y un documento con valores inusuales, como otras monedas o fechas.
4. **Active el script y procese los documentos.** Cárguelos o reinicie documentos de prueba existentes para que el script se ejecute en su disparador.
5. **Compruebe el resultado.** Compare los valores de los campos con lo que espera. En la pantalla de validación de un documento, el registro de scripts enumera los scripts que se ejecutaron (nombre, disparador, estado, última ejecución y tiempo empleado), de modo que puede ver si su script se ejecutó y si falló.
6. **Corrija y repita.** Edite el borrador, guárdelo y ejecute de nuevo los mismos documentos hasta que el resultado sea correcto.
7. **Despliegue.** Active la versión probada en el entorno de destino y compruebe los primeros documentos reales.

## Errores típicos

* Un **Trigger On** o un **Execution order** incorrectos: el script se ejecuta demasiado pronto o demasiado tarde, o después de otro script que sobrescribe su resultado. El orden de ejecución solo ordena los scripts con el mismo disparador.
* Un nombre de campo mal escrito: `get_field_value` devuelve entonces el valor predeterminado y `set_field_value` crea un campo nuevo en lugar de rellenar el existente. Compruebe los nombres técnicos de los campos en la página [Campos](../fields/README.md).
* Un script que funciona con un documento pero falla con documentos que tienen un valor vacío: pruebe siempre con valores vacíos.

Si el script falla o no tiene efecto, compruebe primero el estado en el registro de scripts y después el código. El [asistente de IA](script-ai-assistant.md) puede ayudar a explicar un error.
