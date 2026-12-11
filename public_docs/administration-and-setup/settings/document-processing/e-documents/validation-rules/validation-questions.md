# Las doce preguntas del asistente de validación

En **Configuración de validación**, elija **Editar respuestas** y **Personalizado**. El asistente parte del perfil B2B nacional. Estas preguntas resumen las opciones.

[Configuración de validación y versiones aceptadas](validation-setup.md)

## Formatos aceptados

| Pregunta | Efecto de la respuesta |
| --- | --- |
| 1. ¿Qué versiones de XRechnung acepta? | Seleccione las versiones de sus proveedores. Una versión excluida detiene la validación antes de comprobar el esquema. |
| 2. ¿Qué perfiles admite? | MINIMUM y BASIC WL no incluyen líneas. Si necesita posiciones para su ERP, compruebe el perfil antes de aceptarlo. |
| 3. ¿Admite PDF/A-1 y PDF/A-2? | DocBits espera PDF/A-3. Si admite versiones anteriores, `PDFA-NOT-A3` pasa a ser un aviso y se comprueba el XML adjunto. |

## Datos bancarios

| Pregunta | Efecto de la respuesta |
| --- | --- |
| 4. ¿Acepta facturas sin IBAN? | Algunos datos de pago ausentes (`BR-50`) generan un aviso. Si hay un IBAN, se comprueban sus dígitos de control. |
| 5. ¿Solo admite IBAN alemanes? | Con esta restricción, un prefijo distinto de DE genera un error. |
| 6. ¿Exige BIC para transferencias? | Si es obligatorio, un BIC ausente o incorrecto genera un error. Si es opcional, un formato incorrecto genera un aviso. |

## Impuestos y redondeo

| Pregunta | Efecto de la respuesta |
| --- | --- |
| 7. ¿Acepta la inversión del sujeto pasivo? | Si responde que no, la categoría fiscal `AE` genera un error. |
| 8. ¿Acepta entregas intracomunitarias? | Si responde que no, la categoría `K` genera un error. El código del ERP se asigna al exportar. |
| 9. ¿Qué diferencia admite? | Con 0,00 € se aplican las reglas habituales. Con 0,01 € o 0,05 € se comparan los totales de IVA, importe bruto y saldo a pagar que se puedan calcular. |

Si el total calculado es 119,00 € y la tolerancia es 0,01 €, se admite 119,01 €. Con 119,02 € aparece `VAL-AMOUNT-SUM-MISMATCH`. Las reglas `BR-CO-14`, `BR-CO-15` y `BR-CO-16` solo pasan a avisos cuando DocBits puede calcular la suma correspondiente.

[Asignar categorías de IVA de facturas electrónicas a códigos ERP](../tax-code-mapping.md)

## Referencia y tratamiento de errores

| Pregunta | Efecto de la respuesta |
| --- | --- |
| 10. ¿Cuándo exige la referencia del comprador (BT-10)? | Si es opcional, `BR-DE-15` genera un aviso. Por defecto es obligatoria en XRechnung. Puede exigirla en todos los formatos validados. Los organismos alemanes suelen indicar aquí la Leitweg-ID. |
| 11. ¿Qué ocurre si hay errores? | Rechazar activa el bloqueo. Continuar conserva los errores en el informe. El modo de solo registro los convierte en avisos salvo si se interrumpió la comprobación. En ese modo no se bloquea ni se avisa al proveedor. |
| 12. ¿Se avisa al proveedor? | Revise esta opción incluso sin bloqueo. En **Acciones** elija el agente que gestionará cada incidencia. |

El asistente conserva los niveles de gravedad ajustados manualmente. Antes de guardar, revise las versiones, los perfiles, el bloqueo y las notificaciones. Los informes anteriores no cambian.

[Gravedad de las reglas](validation-rule-severities.md) · [Enrutamiento de notificaciones](../notification-routing.md)
