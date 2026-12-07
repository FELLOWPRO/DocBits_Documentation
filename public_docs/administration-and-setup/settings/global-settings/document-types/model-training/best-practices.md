# Bonnes pratiques

* **Utilisez des exemples représentatifs.** Importez plusieurs documents par mise en page et par fournisseur que vous traitez, et non de nombreuses copies du même. Assurez-vous que chaque exemple appartient réellement au type de document que vous entraînez.
* **Importez uniquement des fichiers PDF** et sélectionnez le **Amount & Date Format** correspondant dans l’outil d’import. Voir [Importer des exemples de documents](import-data-model-training.md).
* **Gardez les documents de test séparés.** Ne testez jamais avec des documents utilisés pour l’entraînement. Voir [Tester le modèle](testing-the-model.md).
* **Vérifiez après chaque entraînement.** Lancez **Test de classification** avec des documents de vos principaux types de documents, et pas seulement de celui pour lequel vous avez entraîné.
* **Nettoyez la liste.** Supprimez les exemples erronés ou qui ne sont plus représentatifs (Delete ne peut pas être annulé), puis entraînez de nouveau. Voir [Gérer les données d’entraînement](manage-training-data.md).
* **Entraînez d’abord dans une organisation de test** lorsque vous travaillez pour un environnement client, et n’entraînez en production que lorsque les résultats sont bons.
