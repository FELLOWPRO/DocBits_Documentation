# Guide du fichier des chemins d'extraction EDI

La configuration **Chemins d’extraction** indique à DocBits où trouver les valeurs du document dans un document EDI/XML structuré. Elle associe les champs du document et les colonnes de tableau à des expressions XPath. Ne modifiez cette configuration que si vous gérez les formats de documents électroniques de votre organisation.

## Ouvrir les chemins d’extraction

1. Allez dans **Paramètres → Traitement des documents → Types de documents**.
2. Ouvrez **E-Doc** pour le type de document que vous souhaitez configurer. Les captures d’écran ci-dessous montrent un **Bon de commande** ; les étapes sont identiques pour les autres types de documents.
3. Développez le format **EDI** et sélectionnez la carte **Chemins d’extraction** (type JSON).

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-fr.png" alt="Le format EDI déplié dans l'administration E-Doc avec les cartes Transformation, Chemins d'extraction et Aperçu reliées par des flèches et le descripteur de structure en dessous, chacun avec Par défaut et son type"><figcaption><p>Les trois étapes du format EDI et le descripteur de structure.</p></figcaption></figure>

Si vous devez modifier un autre composant EDI, utilisez le guide correspondant : [Transformation](edi-transformation-file-guide.md) ou [Aperçu](edi-preview-file-guide.md).

## Lire le mappage

L’en-tête de la page de détail affiche le format et une liste déroulante des versions ; le badge **Actif** identifie la version actuellement utilisée. Le mappage JSON se trouve dans l’éditeur. **Format** met en forme le JSON pour la lecture ; il n’active pas de version.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-extraction-code-20261207-fr.png" alt="Étape Chemins d'extraction du format EDI dans l'onglet Code avec la liste des versions (v3 Actif), le bouton Éditer, le champ Document d'exemple et le mappage JSON"><figcaption><p>Le mappage EDI actif d’un bon de commande.</p></figcaption></figure>

Le JSON comporte deux parties principales :

* `fields` associe un champ DocBits tel que `invoice_id` au XPath de la valeur dans le XML.
* `tables` identifie une ligne répétitive avec `row_path` et associe chaque colonne de tableau avec son `name` et son `path`.

Par exemple, le mappage du bon de commande présenté contient `"order_number": "//PURCHASE_ORDER/PURCHASE_ORDER_NUMBER/text()"`. Son tableau `order_table` utilise `"row_path": "//PURCHASE_ORDER/ORDER_LINES/ORDER_LINE"`, et le chemin de chaque colonne (par exemple `ITEM_NUMBER/text()`) est relatif à une ligne. Votre structure XML et vos noms de champs DocBits peuvent différer ; copiez les chemins à partir de votre propre document d’exemple plutôt qu’à partir de cet exemple.

## Créer et vérifier une modification

**Modifier** (ou le crayon dans la liste déroulante des versions) crée un **brouillon**. Effectuez vos modifications JSON dans ce brouillon. **Enregistrer** est désactivé tant que le JSON est invalide. Vérifiez les noms de champs et les chemins par rapport à votre XML avant de l’activer. La coche du brouillon dans la liste déroulante active cette version ; l’activation d’une nouvelle version remplace la version précédemment active. N’utilisez l’icône de corbeille que pour supprimer un brouillon indésirable.

Sélectionnez un **Document d’exemple** et cliquez sur **Exécuter toutes les étapes**. Comparez les valeurs renvoyées avec le document source.

Votre propre document ne figure pas dans la liste d’exemples ? Collez son ID ou son URL dans **Document d’exemple** ; ouvrez le document téléversé dans DocBits pour copier son ID. Pour le contexte de ces fichiers, voir les [paramètres EDI](README.md) et le [guide vidéo EDI](edi-videos.md).

## Règles effectives et activation

Si un avoir électronique apparaît comme Invoice, suivez le [guide de dépannage de la classification](../credit-note-recognized-as-invoice.md). Il couvre la source personnalisée ou par défaut effectivement utilisée, les codes de type, les chemins d’extraction et l’activation en toute sécurité.
