# Et

Utilisez une carte **And** pour décider si un Workflow doit continuer après son déclencheur **When**. Ajoutez les vérifications dont vous avez besoin avant l'action **Then**. Chaque carte affiche des champs à remplir, tels que **Operator**, **Field Name** ou **Value** ; les captures d'écran montrent les modèles de cartes disponibles, pas les règles complétées.

Dans le **Workflow Builder**, sélectionnez **Add Card** sous **And...**. Choisissez une catégorie sur la gauche ou saisissez un nom de carte dans **Search Card**. Sélectionnez un aperçu de carte pour l'ajouter au Workflow. Vous pouvez faire défiler la liste d'aperçu pour voir plus de cartes. Utilisez **×** pour fermer le sélecteur sans choisir une autre carte. Après avoir configuré les cartes, enregistrez le Workflow. Voir [Workflow](../../) pour les étapes environnantes **When**, **And** et **Then**.

## Comparer avec le bon de commande

Utilisez ces cartes pour comparer les données de commande ou de facture avec un bon de commande, telles que le prix unitaire, la date de livraison promise, les frais ou la quantité. Choisissez les champs, l'opérateur et toute tolérance demandée par la carte sélectionnée. Voir [Comparer avec le bon de commande](../../and/compare-with-purchase-order/README.md) pour les cartes individuelles.

<figure><img src="../../../../.gitbook/assets/prior-u035-fr.png" alt="Conditions de comparaison avec les commandes."><figcaption><p>Conditions de comparaison avec les commandes.</p></figcaption></figure>

## Champ de document

Choisissez cette catégorie pour vérifier une case à cocher ou l'état d'un champ, comparer un champ avec une valeur ou comparer deux champs. Remplissez les espaces réservés **Field Name** et **Operator** sur la carte choisie. Certaines comparaisons demandent également une tolérance. Voir [Champ de document](../../and/document-field/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u036-fr.png" alt="Conditions sur les champs du document."><figcaption><p>Conditions sur les champs du document.</p></figcaption></figure>

## Date et heure

Utilisez **Date & Time** pour comparer une date ou une heure avec une plage, ou comparez **Today** avec une date choisie. Sélectionnez l'**Operator** et les valeurs de date dans la carte. Voir [Date et heure](../../and/date-and-time/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u037-fr.png" alt="Conditions de date et d’heure."><figcaption><p>Conditions de date et d’heure.</p></figcaption></figure>

## Document

Utilisez ces cartes lorsqu'un Workflow doit dépendre du **document type** ou de la **sub-organization**. Choisissez le type ou l'organisation nommée dans la carte. Voir [Document](../../and/document/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u038-fr.png" alt="Conditions sur les documents."><figcaption><p>Conditions sur les documents.</p></figcaption></figure>

## Logique

Cette catégorie comprend les vérifications utilisant une table de décision, une réponse HTTPS, la disponibilité du module, le prix d'un article proposé, une valeur aléatoire ou deux valeurs. Ouvrez la carte spécifique et remplissez ses espaces réservés nommés ; par exemple, la carte HTTPS demande une URL, une méthode et un code de statut accepté. Voir [Logique](../../and/logic/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u039-fr.png" alt="Conditions logiques."><figcaption><p>Conditions logiques.</p></figcaption></figure>

## Statut

Utilisez **Status** pour vérifier si un document a un statut choisi ou si son statut est dans un ensemble sélectionné. Choisissez **Operator** et **Status** dans la carte. Voir [Statut](../../and/status/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u040-fr.png" alt="Conditions de statut."><figcaption><p>Conditions de statut.</p></figcaption></figure>

## Tableau

Ces cartes examinent les lignes du tableau des documents. Les options visibles incluent les vérifications de date, les modèles de texte, la durée de conservation et les comparaisons entre les colonnes. Sélectionnez le nom du tableau et le nom de la colonne avant de choisir un opérateur ou un modèle. Voir [Tableau](../../and/table/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u041-fr.png" alt="Conditions sur les tableaux de données."><figcaption><p>Conditions sur les tableaux de données.</p></figcaption></figure>

## Comparer avec le prix du devis

Utilisez ces cartes pour comparer un article avec les données de prix indiquées. Les choix visibles couvrent l'ID d'article, le type de fournisseur, l'ID d'article du fournisseur, le prix unitaire et l'unité de mesure. L'**Operator** et les espaces réservés aux données dépendent de la carte que vous sélectionnez.

<figure><img src="../../../../.gitbook/assets/prior-u042-fr.png" alt="Conditions sur les prix des devis."><figcaption><p>Conditions sur les prix des devis.</p></figcaption></figure>

## Responsable

Utilisez **Assignee** lorsque la condition dépend de l'utilisateur ou du groupe affecté. Choisissez si vous souhaitez comparer avec un utilisateur ou un groupe ou avec un ensemble sélectionné. Voir [Responsable](../../and/assignee/README.md).

<figure><img src="../../../../.gitbook/assets/prior-u043-fr.png" alt="Conditions sur les affectations."><figcaption><p>Conditions sur les affectations.</p></figcaption></figure>

[Cartes de comparaison de devis détaillées et comportement Any/All](../quote-comparison-guide.md).
