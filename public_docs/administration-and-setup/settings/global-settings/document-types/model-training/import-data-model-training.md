# Importer des exemples de documents pour l’entraînement du modèle

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-04-trainingsimport-fr-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-04-trainingsimport-fr-light-20261029.png" alt="Schéma des étapes d’import : préparer les documents PDF, choisir le format, les importer dans la liste d’entraînement"></picture><figcaption><p>Préparer, importer et contrôler les documents d’exemple</p></figcaption></figure>

L’import ajoute des exemples de documents à la liste d’entraînement d’un type de document. Les exemples importés sont utilisés par **Train model** avec les exemples d’entraînement que DocBits collecte automatiquement à partir de vos documents traités.

## Préparer les documents

* Utilisez des fichiers PDF. Les autres types de fichiers sont rejetés avec le message indiquant que seuls les fichiers PDF peuvent être importés.
* Choisissez des documents représentatifs des mises en page, des langues et des fournisseurs que vous traitez. Plusieurs exemples différents valent mieux que de nombreuses copies de la même mise en page.
* Supprimez les doublons. Un document déjà présent dans la liste est rejeté avec « already uploaded ».
* Gardez les documents de test séparés des documents d’entraînement. Voir [Tester le modèle](testing-the-model.md).

## Importer les documents

1. Ouvrez **Paramètres → Traitement des documents → Types de documents** et sélectionnez **Model Training** sur la carte du type de document.
2. Cliquez sur **Import**. La boîte de dialogue **Document Uploader** s’ouvre.
3. Choisissez le **Amount & Date Format** qui correspond aux fichiers. Il est enregistré comme origine de l’exemple, ce que DocBits apprend pour l’origine de vos documents. Par exemple, `1.234,56` et `1,234.56` utilisent des séparateurs différents, et `05/06/2026` est lu selon le format sélectionné.
4. Faites glisser les fichiers PDF dans la boîte de dialogue ou sélectionnez-les avec le champ d’import.

<figure><img src="../../../../../.gitbook/assets/model-training-import-dialog-fr.png" alt="Boîte de dialogue Document Uploader ouverte depuis Train Model avec le sélecteur Amount & Date Format, la zone Drag and Drop file(s) here et le champ Upload ; aucun fichier sélectionné"><figcaption><p>La boîte de dialogue <strong>Document Uploader</strong> : choisissez le format des montants et des dates, puis sélectionnez les fichiers.</p></figcaption></figure>

Après l’import, les documents apparaissent dans la liste d’entraînement. Si l’import est rejeté, le message indique la raison (mauvais type de fichier ou déjà importé).

## Étape suivante

Lorsque la liste contient suffisamment de documents variés, cliquez sur **Train model** sur la page [Entraînement du modèle](README.md). Il n’y a pas de nombre minimal fixe de documents. L’entraînement s’applique à toute votre organisation, et pas seulement à ce type de document.
