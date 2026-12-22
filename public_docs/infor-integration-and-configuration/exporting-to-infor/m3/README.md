# M3

[Exporter vers M3 avec un mapping TOML](toml-mapping.md)

## Étape 1 : Créer un Connection Point

1. Naviguez vers **OS > ION > Connect > Connection Points**
2. Cliquez sur **Add** et sélectionnez **IMS via API Gateway** comme type de connexion.
3. Configurez les paramètres suivants :
   * **Name** : Définissez sur `DocBits_Export`.
   * **Description** : Définissez sur `DocBits_Export`.
   * **Décocher** : _L'application a IMS End Point_.
   * **ION API Client ID** :
     * Ouvrez le fichier ION API.
     * Recherchez `"ci"` dans le fichier.
     * Copiez la valeur entre guillemets (sans les guillemets).

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_1.png)

4. Sous **Documents**, ajoutez `Sync.CaptureDocument`.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_2.png)

5. Cliquez sur **Save** pour finaliser la configuration.

## Étape 2 : Télécharger les Mappings

{% file src="../../../.gitbook/assets/CaptureDocument_to_ProcessSupplierInvoice.xml" %}

1. Téléchargez le fichier M3 Mapping.
2. Naviguez vers **Infor** > **OS** > **ION** > **Connect** > **Mappings**.
3. Cliquez sur **Import** et sélectionnez le fichier de mapping approprié pour **M3**.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_3.png)

4. Une fois les fichiers importés, approuvez les mappings pour les activer.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_4.png)

## Étape 3 : Créer le Data Flow

1. Naviguez vers **OS** -> **ION** -> **Connect** -> **Data Flows**.
2. Cliquez sur **Add** et sélectionnez **Document Flow**.
3. Remplissez les détails :
   * **Name** : `DocBits_Export_to_M3`
4. Ajoutez des nœuds au flux :

#### Nœud d’application

1. Ajoutez un **Application Node** au flux.
   * **Name** : `DocBits` ou `DocBits-Export`.
2. Cliquez sur **Add** et sélectionnez le **Connection Point** créé à l'Étape 1.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_5.png)

3. Cliquez sur l'**Document Icon** à côté de l'Application Node.
   * Cliquez sur **Add** et sélectionnez `Sync.CaptureDocument`.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_6.png)

#### Nœud de mappage

1. Ajoutez un **Mapping Node** à droite de l'Application Node.
   * **Name** : `Capt2process`.
   * **Mapping** : `CaptureDocument_to_ProcessSupplierInvoice`.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_7.png)

#### Nœud d’application

1. Ajoutez un **Application Node** à droite du Mapping Node précédent.
   * **Name** : `M3`.
2. Cliquez sur **Add** et sélectionnez l'**M3 Application** du client.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_8.png)

3. Cliquez sur l'**Document Icon** à côté de l'Application Node.
   * Cliquez sur **Add** et sélectionnez `Acknowledge.SupplierInvoice`.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_9.png)

#### Nœud API

1. Ajoutez un **API Node** à droite de l'Application Node.
   * **Name** : `DocBits-Error`.
   * **ION API Connector** : `DocBits_Import`.
   * Si `DocBits_Import` n'existe pas, consultez l'**Étape 1** et l'**Étape 2** de la documentation Import from M3 pour créer le Connection Point.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_10.png)

#### Enregistrer et activer le Flow

* Une fois tous les nœuds ajoutés et configurés, cliquez sur **Save**.
* Activez le flux pour terminer la configuration.

<figure><img src="../../../.gitbook/assets/m3-historical-ion-activation-example.png" alt="Exemple historique externe d’Infor ION en anglais, conservé avec ses couleurs d’origine. La flèche montre la commande d’activation du flux ; cette image ne prouve ni une activation actuelle ni une exportation réussie de DocBits vers M3."><figcaption><p>Exemple historique externe d’Infor ION en anglais, conservé avec ses couleurs d’origine. La flèche montre la commande d’activation du flux ; cette image ne prouve ni une activation actuelle ni une exportation réussie de DocBits vers M3.</p></figcaption></figure>

## Étape 4 : Configurer l'Export dans DocBits

### On-Premise :

1. Ouvrez **DocBits**.
2.  Naviguez vers **Paramètres > Traitement des documents > Exporter**.

    Vérifiez la configuration de l’export dans le guide · [Exportation](../../../administration-and-setup/settings/document-processing/export/README.md)
3. Créez une nouvelle exportation :
   * **Sélectionner** : **Infor IDM + ION BOD**.
   * **Titre** : Choisissez un titre significatif.
   * **Type de document** : Définissez sur **Facture**.
   * **Sous-organisation** : Peut être laissé vide ou défini sur une sous-organisation spécifique si nécessaire.
4. **Téléchargez les fichiers requis** :
   * **ION Mapping File** : Vous pouvez le trouver dans **Infor OS → API Gateway → Authorized Apps**. Recherchez l'application **DocBits**, ouvrez-la et téléchargez les identifiants.
   * **IDM Mapping File** : (Indiquez le chemin du fichier ou l'emplacement pertinent).
   * **BOD Mapping File** : (Indiquez le chemin du fichier ou l'emplacement pertinent).

### Cloud :

1. Ouvrez **DocBits**.
2.  Naviguez vers **Paramètres > Traitement des documents > Exporter**.

    Vérifiez la configuration de l’export dans le guide · [Exportation](../../../administration-and-setup/settings/document-processing/export/README.md)
3. Créez une nouvelle exportation :
   * **Sélectionner** : **Infor IDM + M3 (API)**.
   * **Titre** : Choisissez un titre significatif.
   * **Type de document** : Définissez sur **Facture**.
   * **Sous-organisation** : Peut être laissé vide ou défini sur une sous-organisation spécifique si nécessaire.
4. **Téléchargez les fichiers requis** :
   * **ION Mapping File** : Vous pouvez le trouver dans **Infor OS → API Gateway → Authorized Apps**. Recherchez l'application **DocBits**, ouvrez-la et téléchargez les identifiants.
   * **IDM Mapping File** : (Indiquez le chemin du fichier ou l'emplacement pertinent).
   * **M3 Mapping File** : (Indiquez le chemin du fichier ou l'emplacement pertinent).

### Cloud avec toml :

1. Ouvrez **DocBits**.
2.  Naviguez vers **Paramètres > Traitement des documents > Exporter**.

    Vérifiez la configuration de l’export dans le guide · [Exportation](../../../administration-and-setup/settings/document-processing/export/README.md)
3. Créez une nouvelle exportation :
   * **Sélectionner** : **Infor IDM + M3 (API)**.
   * **Titre** : Choisissez un titre significatif.
   * **Type de document** : Définissez sur **Facture**.
   * **Sous-organisation** : Peut être laissé vide ou défini sur une sous-organisation spécifique si nécessaire.
4. **Téléchargez les fichiers requis** :
   * **ION Mapping File** : Vous pouvez le trouver dans **Infor OS → API Gateway → Authorized Apps**. Recherchez l'application **DocBits**, ouvrez-la et téléchargez les identifiants.
   * **IDM Mapping File** : (Indiquez le chemin du fichier ou l'emplacement pertinent).
   * **M3 toml Mapping File** : (Indiquez le chemin du fichier ou l'emplacement pertinent).
