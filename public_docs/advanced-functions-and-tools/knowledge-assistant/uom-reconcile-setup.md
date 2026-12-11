# Configurer le rapprochement des unités de mesure

Avec **Unit of measure reconcile**, Company Brain peut expliquer, pour une seule facture, pourquoi la quantité, l'unité ou le prix ne concordent pas avec la commande, la réception de marchandises ou le connaissement. Il compare les quatre documents ligne par ligne, les convertit dans une unité de base et indique le facteur de conversion avec sa source. Cette page s'adresse aux **administrateurs**. Vos utilisateurs trouvent des exemples de questions sous [Faire expliquer les écarts d'unité de mesure dans le chat](uom-reconcile.md).

La fonction est un commutateur **par organisation** et **désactivée par défaut**. Elle ne fait que lire ; elle ne modifie ni documents, ni unités, ni facteurs.

{% hint style="info" %}
Le comportement de la fonction avec vos documents et dans votre environnement n'est pas couvert par cette page. Les exemples de la page destinée aux utilisateurs sont des documents de démonstration inventés dont les valeurs ont été recalculées dans les tests automatisés de la fonction.
{% endhint %}

## L'activer

1. Ouvrez **Company Brain** → **Settings** et choisissez l'onglet **Organisation**. Seuls les administrateurs voient cet onglet.
2. Faites défiler jusqu'à **Functions**.
3. Activez **Unit of measure reconcile**.

Le paramètre s'applique à toute l'organisation. Dans l'interface allemande, le commutateur s'appelle **Mengeneinheiten-Abgleich**.

## Prérequis

L'assistant ne peut comparer que ce qui existe dans DocBits.

* **Facture.** La facture est dans DocBits avec son tableau de lignes extrait (numéro d'article, quantité, unité, prix unitaire, montant net).
* **Commande.** La commande est disponible dans DocBits, par exemple par la synchronisation ERP ou un import. La facture doit indiquer le numéro de commande, ou la facture ERP doit le porter.
* **Réception de marchandises et connaissement.** Les réceptions de marchandises et les données de connaissement sont disponibles dans DocBits, par exemple par la synchronisation ERP ou un import. Sans réception de marchandises, l'assistant signale une lacune et travaille avec l'unité de base de la fiche article, s'il y en a une.
* **Fiche article avec unité de base et facteur.** La ligne de commande porte l'unité de base et le facteur de conversion de l'article. C'est la source de facteur la plus fiable. Sans elle, l'assistant déduit un facteur de la livraison ou utilise le tableau standard pour le poids et le volume.
* **Tolérances dans le type de document INVOICE.** Si vous souhaitez vos propres tolérances pour la quantité et le prix unitaire, configurez-les dans les paramètres de rapprochement avec la commande (PO match) du type de document **INVOICE** et activez-y la tolérance. Sans tolérance configurée, la valeur standard s'applique.

## Que vérifier avant et après l'activation

1. **Qualité des données de base.** Un facteur manquant donne **« factor not determinable »**, et un facteur uniquement déduit de la réception de marchandises donne **« not verifiable »**. Vérifiez l'unité de base et le facteur des articles sur lesquels vos utilisateurs posent des questions. Un facteur qui contredit le tableau standard (par exemple 1 gal = 4,54609 l) est signalé comme **conflit de facteur**, et rien n'est comparé avec lui.
2. **Tolérances.** Vérifiez quelles tolérances s'appliquent dans votre organisation. L'assistant les lit comme le rapprochement avec la commande : tolérance de l'article, puis paramètre du type de document INVOICE (uniquement si la tolérance y est activée), et pour le total la tolérance sur le total du type de document ou les paramètres d'arrondi. Si aucun de ces éléments n'est configuré, la **valeur standard** de 0,1 pour cent pour la quantité et le prix unitaire et de 2,00 pour le total s'applique. La réponse la marque comme **« Standard »**.
3. **Tester avec une facture connue.** Dans **Chat**, avec l'agent **Smart Reasoning**, posez une question sur une facture dont vous connaissez la commande, la réception de marchandises et le connaissement. Comparez la quantité, l'unité, le facteur et sa source avec les documents dans DocBits.
4. **Tester une facture conforme.** Une facture sans différence ne doit montrer aucun écart.
5. **Tester en tant qu'utilisateur d'une autre sous-organisation.** La facture ne doit pas être trouvée.

## Qui voit quelles factures

La fonction suit la **vue de sous-organisation de l'utilisateur qui pose la question**. Les factures des autres sous-organisations ne sont pas trouvées : l'assistant répond qu'il n'a trouvé aucune facture et n'indique pas si la facture existe. Les commandes, les réceptions de marchandises et les connaissements sont lus dans l'organisation et la sous-organisation de la facture. Un utilisateur qui signale « no invoice found » pour une facture existante travaille donc souvent dans une autre sous-organisation.

## Protection des données

* L'assistant travaille avec les données de **votre organisation** et uniquement pour les factures que l'utilisateur qui pose la question a le droit de voir.
* La fonction **ne fait que lire**. Elle n'écrit rien dans DocBits ni dans votre ERP.
* Le texte des documents est réduit à des **codes**, par exemple numéros d'articles, unités et numéros de documents. Les textes libres tels que descriptions, remarques et noms ne sont pas transmis.
* La réponse indique des ID de documents comme sources. Quiconque voit la réponse voit ces ID.

## Limites de cette étape

* **Une facture par question.** Il n'existe pas d'analyse portant sur de nombreuses factures.
* **Factures uniquement.** Pour d'autres types de documents, par exemple les bons de livraison, la fonction ne trouve pas de point de départ.
* **Au maximum 50 lignes de facture et 5 commandes par question.** La réponse indique ce qui a été laissé de côté (« gaps »).
* **Les livraisons partielles, les factures partielles et les avoirs** ne sont pas évalués comme un écart. Les lignes à quantité ou montant négatif ne sont pas comparées.
* **Devise.** Si la devise de la facture diffère de celle de la commande ou est inconnue, le prix et le total ne sont pas comparables.
* **Les nombres ambigus** tels que « 12,500 » ne sont ni devinés ni comparés.
* **Pas de maintenance des facteurs.** La fonction ne modifie ni facteurs, ni unités, ni tolérances. Les propositions de correction ne font pas partie de cette fonction.
* **Le motif de rapprochement** provient du journal du rapprochement avec la commande. Si DocBits n'a rien consigné pour une ligne, la réponse indique « not logged ».

Voir aussi : [Faire expliquer les écarts d'unité de mesure dans le chat](uom-reconcile.md), [Tâches et où les trouver](tasks-and-where-to-find-them.md) et [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md).
