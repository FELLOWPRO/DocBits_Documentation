# Sous-types de document

Les sous-types de document sont des versions spécialisées d’un type de document. Sous le type de document principal **Facture**, par exemple, il peut exister des sous-types tels que *Facture standard*, *Facture pro forma* et *Facture rectificative*, chacun avec des exigences de données ou des règles de traitement légèrement différentes.

## Pourquoi les sous-types sont utiles

* **Exigences de traitement spécifiques** — différentes variantes d’un même type de document nécessitent souvent des champs, des circuits d’approbation ou des règles de validation différents.
* **Personnalisation organisationnelle** — les sous-types permettent d’adapter le traitement des documents à vos propres processus au lieu de vous appuyer sur une configuration générique.
* **Structuration claire** — les utilisateurs peuvent passer d’une variante d’un type de document à une autre et ne voient que les informations qui appartiennent à celle sur laquelle ils travaillent.
* **Cohérence et exactitude** — des sous-types standardisés saisissent les mêmes informations dans la même structure pour chaque document de cette variante.
* **Traitement efficace** — des modèles et workflows préconfigurés pour un sous-type réduisent le travail manuel et les erreurs.

## Ouvrir les sous-types d’un type de document

1. Allez dans **Paramètres → Traitement des documents → Types de documents**.
2. Sur la carte du type de document, sélectionnez **Sous-types de documents**.

La page liste les sous-types de ce type de document avec leur **Nom** et les **Actions** disponibles pour chacun.

<figure><img src="../../../../.gitbook/assets/subtypes-list-20261207-fr.png" alt="Page Sous-types de documents du type Facture avec le bouton Nouveau et les colonnes Nom et Actions ; la liste est vide et affiche Aucun enregistrement trouvé !"><figcaption><p>Les sous-types du type de document sélectionné ; un type de document sans sous-types affiche une liste vide.</p></figcaption></figure>

Un type de document sans sous-types affiche une liste vide.

## Actions sur un sous-type

Chaque ligne propose les actions suivantes :

* **Champs** — configurer les champs de données qui appartiennent au sous-type et la manière dont ils sont gérés.
* **Module de création de mise en page** — ouvrir la mise en page de ce sous-type et modifier l’agencement des champs.
* **Scénarios** — associer ou modifier les scripts qui s’exécutent lorsqu’un document de ce sous-type est traité.
* **Copier** — dupliquer le sous-type comme point de départ d’un nouveau.
* **Éditer** — modifier le **Titre** du sous-type. Le **Nom** est affiché mais ne peut pas être modifié.
* **Supprimer** — retirer le sous-type lorsqu’il n’est plus nécessaire.

## Ajouter un sous-type

Ne créez un sous-type que si la variante nécessite ses propres champs, sa propre mise en page ou ses propres scripts. Si les différences sont minimes, un seul type de document est plus simple à maintenir. Utilisez des noms clairs et cohérents afin que les autres administrateurs puissent distinguer les sous-types.

1. Sélectionnez **Nouveau** au-dessus du tableau.
2. Saisissez un **Nom**. Il peut contenir des lettres, des chiffres, des traits d’union et des traits de soulignement, et DocBits l’enregistre en majuscules. Il doit être unique au sein du type de document et ne peut pas être modifié par la suite.
3. Saisissez un **Titre** pour le sous-type. Les deux champs sont obligatoires.
4. Sélectionnez **Enregistrer** pour créer le sous-type, ou **Annuler** pour quitter sans le créer.

<figure><img src="../../../../.gitbook/assets/subtypes-create-dialog-20261207-fr.png" alt="La boîte de dialogue Créer un nouveau sous-type de document avec les champs Nom et Titre, une indication que le nom ne peut contenir que des caractères et des traits de soulignement, et les boutons Annuler et Enregistrer"><figcaption><p>La boîte de dialogue Créer un nouveau sous-type de document.</p></figcaption></figure>

Après l’enregistrement, le nouveau sous-type apparaît dans la liste. Ses champs, sa mise en page et ses scripts ne sont pas définis dans la boîte de dialogue **Nouveau** ; ouvrez le menu **Actions** de la ligne et suivez [Configurer les sous-types](configure-subtypes.md). Pour copier ou supprimer un sous-type, voir [Utiliser les actions](using-actions.md).
