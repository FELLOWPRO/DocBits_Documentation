# M3

[Exportar a M3 con un mapeo TOML](toml-mapping.md)

## Paso 1: Crear un punto de conexión

1. Navegue a **OS > ION > Conectar > Puntos de Conexión**
2. Haga clic en **Add** y seleccione **IMS via API Gateway** como tipo de conexión.
3. Configure los siguientes ajustes:
   * **Name**: Establezca en `DocBits_Export`.
   * **Description**: Establezca en `DocBits_Export`.
   * **Desmarque**: _La aplicación tiene IMS Punto final_.
   * **ION API Client ID**:
     * Abra el archivo ION API.
     * Busque `"ci"` dentro del archivo.
     * Copie el valor dentro de las comillas (sin las comillas).

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_1.png)

4. En **Documents**, agregue `Sync.CaptureDocument`.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_2.png)

5. Haga clic en **Save** para finalizar la configuración.

## Paso 2: Cargar Mappings

{% file src="../../../.gitbook/assets/CaptureDocument_to_ProcessSupplierInvoice.xml" %}

1. Descargue el archivo M3 Mapping.
2. Navegue a **Infor** > **OS** > **ION** > **Connect** > **Mappings**.
3. Haga clic en **Import** y seleccione el archivo de mapping apropiado para **M3**.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_3.png)

4. Una vez importados los archivos, apruebe los mappings para activarlos.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_4.png)

## Paso 3: Crear el Data Flow

1. Navegue a **OS** -> **ION** -> **Connect** -> **Data Flows**.
2. Haga clic en **Add** y seleccione **Document Flow**.
3. Complete los detalles:
   * **Name**: `DocBits_Export_to_M3`
4. Agregue nodos al flujo:

#### Nodo de aplicación

1. Agregue un **Application Node** al flujo.
   * **Name**: `DocBits` o `DocBits-Export`.
2. Haga clic en **Add** y seleccione el **Connection Point** creado en el Paso 1.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_5.png)

3. Haga clic en el **Document Icon** junto al Application Node.
   * Haga clic en **Add** y seleccione `Sync.CaptureDocument`.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_6.png)

#### Nodo de asignación

1. Agregue un **Mapping Node** a la derecha del Application Node.
   * **Name**: `Capt2process`.
   * **Mapping**: `CaptureDocument_to_ProcessSupplierInvoice`.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_7.png)

#### Nodo de aplicación

1. Agregue un **Application Node** a la derecha del Mapping Node anterior.
   * **Name**: `M3`.
2. Haga clic en **Add** y seleccione la **M3 Application** del cliente.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_8.png)

3. Haga clic en el **Document Icon** junto al Application Node.
   * Haga clic en **Add** y seleccione `Acknowledge.SupplierInvoice`.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_9.png)

#### Nodo de API

1. Agregue un **API Node** a la derecha del Application Node.
   * **Name**: `DocBits-Error`.
   * **ION API Connector**: `DocBits_Import`.
   * Si `DocBits_Import` no existe, consulte el **Paso 1** y el **Paso 2** de la documentación Import from M3 para crear el Connection Point.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_10.png)

#### Guardar y activar el Flow

* Una vez que todos los nodos estén agregados y configurados, haga clic en **Save**.
* Active el flujo para completar la configuración.

<figure><img src="../../../.gitbook/assets/m3-historical-ion-activation-example.png" alt="Ejemplo histórico de Infor ION en inglés: la flecha señala el icono de activación de un flujo de demostración. La imagen no acredita una exportación realizada."><figcaption><p>Ejemplo histórico de Infor ION en inglés: la flecha señala el icono de activación de un flujo de demostración. La imagen no acredita una exportación realizada.</p></figcaption></figure>

## Paso 4: Configurar Export en DocBits

### Instalación local:

1. Abra **DocBits**.
2.  Navegue a **Configuración > Procesamiento de documentos > Exportar**.

    Compare la configuración de exportación con la guía · [Exportar](../../../administration-and-setup/settings/document-processing/export/README.md)
3. Cree una nueva exportación:
   * **Seleccionar**: **Infor IDM + ION BOD**.
   * **Título**: Elija un título significativo.
   * **Tipo de documento**: Establezca en **Factura**.
   * **Suborganización**: Puede dejarse vacío o establecerse en una suborganización específica si es necesario.
4. **Cargue los archivos requeridos**:
   * **ION Mapping File**: Puede encontrarlo en **Infor OS → API Gateway → Authorized Apps**. Busque la aplicación **DocBits**, ábrala y descargue las credenciales.
   * **IDM Mapping File**: (Proporcione la ruta del archivo relevante o ubicación).
   * **BOD Mapping File**: (Proporcione la ruta del archivo relevante o ubicación).

### Nube:

1. Abra **DocBits**.
2.  Navegue a **Configuración > Procesamiento de documentos > Exportar**.

    Compare la configuración de exportación con la guía · [Exportar](../../../administration-and-setup/settings/document-processing/export/README.md)
3. Cree una nueva exportación:
   * **Seleccionar**: **Infor IDM + M3 (API)**.
   * **Título**: Elija un título significativo.
   * **Tipo de documento**: Establezca en **Factura**.
   * **Suborganización**: Puede dejarse vacío o establecerse en una suborganización específica si es necesario.
4. **Cargue los archivos requeridos**:
   * **ION Mapping File**: Puede encontrarlo en **Infor OS → API Gateway → Authorized Apps**. Busque la aplicación **DocBits**, ábrala y descargue las credenciales.
   * **IDM Mapping File**: (Proporcione la ruta del archivo relevante o ubicación).
   * **M3 Mapping File**: (Proporcione la ruta del archivo relevante o ubicación).

### Cloud con toml:

1. Abra **DocBits**.
2.  Navegue a **Configuración > Procesamiento de documentos > Exportar**.

    Compare la configuración de exportación con la guía · [Exportar](../../../administration-and-setup/settings/document-processing/export/README.md)
3. Cree una nueva exportación:
   * **Seleccionar**: **Infor IDM + M3 (API)**.
   * **Título**: Elija un título significativo.
   * **Tipo de documento**: Establezca en **Factura**.
   * **Suborganización**: Puede dejarse vacío o establecerse en una suborganización específica si es necesario.
4. **Cargue los archivos requeridos**:
   * **ION Mapping File**: Puede encontrarlo en **Infor OS → API Gateway → Authorized Apps**. Busque la aplicación **DocBits**, ábrala y descargue las credenciales.
   * **IDM Mapping File**: (Proporcione la ruta del archivo relevante o ubicación).
   * **M3 toml Mapping File**: (Proporcione la ruta del archivo relevante o ubicación).
