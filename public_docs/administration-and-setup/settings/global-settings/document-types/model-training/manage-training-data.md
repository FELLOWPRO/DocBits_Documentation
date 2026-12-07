# Gérer les données d’entraînement

La liste d’entraînement de la page [Entraînement du modèle](README.md) affiche, par nom de fichier, les exemples de documents importés pour le type de document. Les exemples d’entraînement que DocBits collecte automatiquement à partir des documents traités n’y figurent pas ; ils sont seulement comptés dans **Exported** et **Company Σ**. Vous pouvez ajouter des documents et les retirer de nouveau.

## Ajouter des documents

Utilisez **Import** pour ajouter des documents PDF, voir [Importer des exemples de documents pour l’entraînement du modèle](import-data-model-training.md). Un document déjà présent dans la liste ne peut pas être ajouté deux fois.

## Retirer des documents

1. Ouvrez **Paramètres → Traitement des documents → Types de documents** et sélectionnez **Model Training** sur la carte du type de document.
2. Dans la ligne du document, ouvrez le menu à trois points sous **Actions** et choisissez **Delete**.

Retirez les documents qui ne sont pas représentatifs, qui appartiennent à un autre type de document ou qui ont été importés par erreur. **Delete** prend effet immédiatement, ne demande aucune confirmation et ne peut pas être annulé.

Il n’est pas possible de modifier un document d’entraînement, ses étiquettes ou ses métadonnées. Pour corriger un exemple, supprimez-le et importez le fichier corrigé.

## Après les modifications

Cliquez de nouveau sur **Train model** pour que le modèle utilise la liste modifiée, puis vérifiez le résultat avec le [Test de classification](testing-the-model.md).
