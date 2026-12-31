# Certificados de análisis en el panel COA

¿Necesita comprobar un certificado de análisis (COA) concreto? El panel COA reúne los certificados de su organización a los que tiene acceso. Busque el identificador del documento para abrir el certificado y revisar sus datos.

## Comprobar el acceso

La opción `COA_DASHBOARD` debe estar activa en su organización. Si no ve la entrada o aparece un mensaje en lugar de la lista, pida al administrador que compruebe la activación y sus permisos. Si necesita ayuda, consulte el [soporte técnico](technical-support-in-docbits/README.md).

<figure><img src="../../.gitbook/assets/diagnostic-coa-es-20261231.png" alt="Aviso de acción no permitida al abrir el panel COA"><figcaption><p>Este aviso aparece cuando el acceso está bloqueado. Pulse «Panel» para volver a la vista general.</p></figcaption></figure>

## Buscar un certificado

1. Escriba el identificador del documento. Los resultados cambian mientras escribe y cada búsqueda nueva comienza en la primera página.
2. Use el icono de controles deslizantes junto a la búsqueda para filtrar por estado. Borre las restricciones en el menú de filtros o pulse el contador total situado encima de la lista para volver a ver todos los certificados.
3. El botón de actualización junto a los ajustes de columnas recarga la lista con los filtros actuales. Debajo de la tabla puede cambiar de página y elegir 10, 20, 25 o 50 documentos por página.

## Interpretar las columnas

La tabla describe un **ejemplo ficticio**. Los nombres de los campos permiten identificar las columnas.

| Campo | Significado | Ejemplo |
| --- | --- | --- |
| `Document_id` | Identificador único del certificado | COA-001 |
| `Status` | Estado del documento en una etiqueta de color | En revisión |
| `Filename` | Nombre del archivo cargado | Muestra-001.pdf |
| `Created_on` | Fecha y hora de creación | 12/10/2026 a las 09:30 |
| `Sub_org_name` | Suborganización a la que pertenece | Laboratorio Norte |

Ordene los resultados con las flechas de los encabezados. Arrastre las columnas para reorganizarlas. DocBits guarda la distribución para cada usuario. El icono de columnas junto a la búsqueda permite [mostrar u ocultar columnas](dashboard/change-document-columns.md).

## Revisar el documento

Pulse la fila correspondiente. En la [pantalla de validación](validation-screen/README.md), en `/certificate-of-analysis/:id`, puede comprobar los valores extraídos, asignar códigos de barras a los campos y guardar o exportar el documento.

Consulte también la [guía del panel](dashboard/README.md) y cómo [filtrar documentos](dashboard/filtering-documents.md).
