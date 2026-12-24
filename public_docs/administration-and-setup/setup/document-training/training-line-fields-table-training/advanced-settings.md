# Paramètres avancés

Dans certains documents, les structures de table peuvent être complexes, s'étendant sur plusieurs lignes, contenant des informations regroupées ou incluant des lignes supplémentaires inutiles. Les _Paramètres avancés_ en mode d'entraînement vous permettent d'affiner l'extraction de table pour de tels cas, améliorant ainsi la précision et la cohérence.

Pour accéder à ces paramètres, activez le **Mode d'entraînement** et cliquez sur l'icône d'engrenage **Paramètres** dans la barre d'actions supérieure :

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-gear-en-20261014.png)

## Nombre de lignes d'en-tête

**Utilisez ce paramètre pour définir le nombre de lignes constituant l'en-tête de la table.**

Certaines tables ont des en-têtes sur plusieurs lignes. Par exemple, l'en-tête de cette table s'étend sur deux lignes :

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-two-lines-en-20261014.png)

Définissez le **Nombre de lignes d'en-tête** pour correspondre :

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-row-count-en-20261014.png)

### Pourquoi est-ce important ?

Si vous ne définissez pas cela, DocBits peut traiter la deuxième ligne comme des données au lieu de faire partie de l'en-tête, ce qui entraîne des erreurs d'extraction :

**Avant :**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-before-en-20261014.png)

Après :

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261014.png)

## Déplacer les lignes supplémentaires vers la corbeille

**Utilisez ceci pour supprimer les entrées sur plusieurs lignes non désirées, telles que les descriptions débordantes.**

Dans cet exemple, la description déborde sur plusieurs lignes, mais seule la première ligne est pertinente :

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-overflow-doc-en-20261014.png)

Activez **Déplacer les lignes supplémentaires vers la corbeille** pour supprimer le débordement :

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-move-extra-rows-en-20261014.png)

**Résultat après le mapping :**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-trash-result-en-20261014.png)

## Nombre minimum de lignes regroupées

**Utilisez ceci lorsque des lignes doivent être regroupées sous une ligne principale (par exemple, des éléments de ligne avec plusieurs sous-lignes).**

Ici, seules trois lignes sur six sont pertinentes. Deux colonnes clés sont associées (par exemple, Position, Description), tandis que d'autres sont traitées comme des champs personnalisés.

Commencez par définir le **Nombre de lignes d'en-tête** et le **Nombre minimum de lignes regroupées** :

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-min-grouped-en-20261014.png)

Activez également **Déplacer les lignes supplémentaires vers la corbeille** pour nettoyer les données non pertinentes :

<figure><img src="../../../../.gitbook/assets/docbits_approval_2.png" alt="DocBits Approbation 2" width="522"><figcaption></figcaption></figure>

Ensuite, définissez la colonne clé de regroupement, par exemple _Position_ :

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-group-key-en-20261014.png)

**Résultat :**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-grouped-result-en-20261014.png)

## Regroupement inversé

**Utilisez ceci lorsque la ligne de regroupement apparaît** _**après**_ **les lignes qu'elle devrait regrouper.**

Si la ligne qui devrait être regroupée avec d'autres données apparaît _au-dessus_ de la clé de regroupement, activez cette option :

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-doc-en-20261014.png)

Activez le **Regroupement inversé**, regroupez par une colonne principale (par exemple, Montant net), et utilisez **Déplacer les lignes supplémentaires vers la corbeille** si nécessaire :

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-dialog-en-20261014.png)

**Résultat final :**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-result-en-20261014.png)

## Résumé

Utilisez les _Paramètres avancés_ pour apprendre à DocBits comment gérer avec précision des structures de table plus complexes ou incohérentes. Ces paramètres améliorent la précision de l'extraction en tenant compte de :

* En-têtes sur plusieurs lignes
* Descriptions sur plusieurs lignes
* Éléments de ligne regroupés
* Ordre inverse des données regroupées

Activer ces options pendant l'entraînement garantit que DocBits se souvienne de la structure de tableau correcte pour les futurs documents ayant la même mise en page.

**Guides associés** · [Entraînement des champs de ligne et des tableaux](README.md) · [Entraînement des documents](../README.md)
