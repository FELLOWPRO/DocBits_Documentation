# Paramètres avancés

Un article occupe trois lignes sur le bon de commande, le suivant une seule. Comment indiquer à DocBits quelles lignes vont ensemble ? En mode de formation, vous pouvez délimiter l’en-tête du tableau, regrouper les lignes de chaque article et séparer le texte à la limite entre deux colonnes.

Ouvrez l’extraction de tableaux et activez le **Mode de formation**. Si aucun tableau n’apparaît, lancez la détection automatique. Au-dessus du tableau détecté, cliquez sur la roue dentée **Paramètres de la table**. Dépliez **Paramètres avancés** pour accéder aux options de regroupement.

<figure><img src="../../../../.gitbook/assets/training-advanced-gear-20270101-fr.png" alt="Mode de formation activé et roue dentée des paramètres de la table" width="551"><figcaption></figcaption></figure>

## Nombre de lignes d'en-tête

Comptez les lignes qui contiennent les noms des colonnes et les unités. Si « Prix » figure sur la première ligne et « en EUR » juste en dessous, les deux lignes font partie de l’en-tête.

<figure><img src="../../../../.gitbook/assets/training-example-header-two-lines-20270101-fr.png" alt="Noms des colonnes sur la première ligne de l’en-tête et devises sur la seconde" width="700"><figcaption><p>Noms des colonnes sur la première ligne de l’en-tête et devises sur la seconde</p></figcaption></figure>

Dans cet exemple, saisissez **2** dans **Nombre de lignes d'en-tête**.

<figure><img src="../../../../.gitbook/assets/training-advanced-header-20270101-fr.png" alt="Nombre de lignes d’en-tête réglé sur 2" width="700"><figcaption></figcaption></figure>

### Pourquoi est-ce important ?

Si vous ne comptez qu’une ligne, la seconde risque d’être interprétée comme un article. Comparez le premier article extrait avec celui du document original.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-before-en-20261014.png" alt="Avant la correction, la seconde ligne de l’en-tête apparaît parmi les données."><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261014.png" alt="Après la correction, le tableau commence par le premier article."><figcaption></figcaption></figure>

## Déplacer les lignes supplémentaires vers la corbeille

Une description peut s’étendre sur plusieurs lignes. Avant d’écarter les lignes suivantes, vérifiez si elles contiennent des informations utiles, comme une référence d’article.

<figure><img src="../../../../.gitbook/assets/training-example-overflow-doc-20270101-fr.png" alt="Document comportant des descriptions d’articles sur plusieurs lignes" width="700"><figcaption><p>Document comportant des descriptions d’articles sur plusieurs lignes</p></figcaption></figure>

Pour ne conserver que la première ligne de chaque article, sélectionnez **Corbeille** dans **Déplacer les lignes supplémentaires vers**.

<figure><img src="../../../../.gitbook/assets/training-advanced-trash-20270101-fr.png" alt="Corbeille sélectionnée comme destination des lignes supplémentaires" width="700"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-trash-result-en-20261014.png" alt="Tableau extrait avec une seule ligne par article"><figcaption></figcaption></figure>

## Nombre minimum de lignes regroupées

Si chaque article occupe deux lignes, six lignes représentent trois articles. Saisissez **2** dans **Nombre minimal de lignes groupées**. Cette valeur indique combien de lignes sont nécessaires pour former un groupe.

<figure><img src="../../../../.gitbook/assets/training-advanced-min-20270101-fr.png" alt="Minimum de deux lignes par groupe" width="700"><figcaption></figcaption></figure>

Si vous voulez aussi écarter les lignes supplémentaires, choisissez **Corbeille**.

<figure><img src="../../../../.gitbook/assets/training-advanced-mintrash-20270101-fr.png" alt="Deux lignes d’en-tête, deux lignes au minimum par groupe et envoi des lignes supplémentaires à la corbeille" width="700"><figcaption></figcaption></figure>

Ouvrez le menu de la colonne qui identifie chaque article, par exemple *Position*, puis sélectionnez **Regrouper les lignes**. Vérifiez que chaque article apparaît une seule fois.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-group-key-en-20261014.png" alt="Menu de la colonne avec l’option de regroupement des lignes"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-grouped-result-en-20261014.png" alt="Résultat du regroupement par numéro de position"><figcaption></figcaption></figure>

## Nombre maximal de lignes groupées

Si un article occupe généralement deux ou trois lignes, saisissez **3** dans **Nombre maximal de lignes groupées**. Un bloc de quatre lignes reste alors séparé pour que vous puissiez le vérifier. Laissez ce champ vide si vous ne souhaitez pas fixer de limite.

<figure><img src="../../../../.gitbook/assets/training-advanced-max-20270101-fr.png" alt="Deux lignes au minimum et trois au maximum par groupe" width="700"><figcaption></figcaption></figure>

## Colonnes de groupe distinctes

Si le même identifiant revient plusieurs fois, cochez **Colonnes de groupe distinctes**. DocBits affiche l’identifiant à sa première occurrence. Dans les groupes suivants portant le même identifiant, la cellule correspondante reste vide. Les autres colonnes conservent leurs valeurs.

<figure><img src="../../../../.gitbook/assets/training-advanced-unique-20270101-fr.png" alt="Option Colonnes de groupe distinctes cochée" width="700"><figcaption></figcaption></figure>

## Regroupement inversé

Si le numéro de position se trouve sous la description, les lignes qui précèdent ce numéro appartiennent à cette position.

<figure><img src="../../../../.gitbook/assets/training-example-reverse-doc-20270101-fr.png" alt="Description au-dessus de la ligne qui indique le numéro de position et le montant" width="700"><figcaption><p>Description au-dessus de la ligne qui indique le numéro de position et le montant</p></figcaption></figure>

Cochez **Groupement inversé**, puis regroupez les lignes par la colonne contenant l’identifiant. Vérifiez en particulier le premier et le dernier article.

<figure><img src="../../../../.gitbook/assets/training-advanced-reverse-20270101-fr.png" alt="Groupement inversé activé et corbeille sélectionnée pour les lignes supplémentaires" width="700"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-result-en-20261014.png" alt="Descriptions associées aux positions qui figurent en dessous"><figcaption></figcaption></figure>

## Texte divisé

Si la description et la quantité figurent dans la même cellule, vérifiez d’abord l’emplacement de la ligne qui sépare les colonnes. Cochez **Texte divisé**. Lors de la nouvelle extraction, DocBits coupe le texte à cet endroit.

<figure><img src="../../../../.gitbook/assets/training-advanced-split-20270101-fr.png" alt="Option Texte divisé cochée en bas des paramètres avancés" width="700"><figcaption></figcaption></figure>

Une fenêtre de confirmation s’ouvre. Cliquez sur **Continuer** pour extraire à nouveau le tableau ou sur **Annuler** pour revenir aux paramètres. Après l’extraction, vérifiez les valeurs des deux côtés de la ligne.

<figure><img src="../../../../.gitbook/assets/training-advanced-confirm-20270101-fr.png" alt="Demande de confirmation de la nouvelle extraction avec les boutons Annuler et Continuer" width="354"><figcaption></figcaption></figure>

## Résumé

Avant d’enregistrer les règles, comparez le nombre d’articles, la première et la dernière ligne, les quantités et les montants avec l’original. Vérifiez aussi un article dont la description occupe plusieurs lignes. Les règles enregistrées peuvent s’appliquer à d’autres documents du même type et de même mise en page.

**Guides associés** · [Entraînement des champs de ligne et des tableaux](README.md) · [Entraînement des documents](../README.md)
