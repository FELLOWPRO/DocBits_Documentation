# Analyste de données DocBits · Calculer avec des tableaux

Le service achats a besoin d'un montant pour les commandes concernées. Les lignes pour P8 et les commandes annulées fausseraient la somme.

## Comment préparer l'exercice

[Télécharger le pack d'exercices (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/P7-V57-fr.zip)

Le ZIP contient six PDF fictifs et un fichier CSV. Décompressez-le. Pour une première tentative, K57.pdf suffit. Pour comparer les cinq agents, vous avez besoin d'une base de connaissances d’exercice dédiée.

**Fichiers** · B57.csv · B57.pdf

1. Ouvrez les bases de connaissances dans Company Brain. Créez une base de connaissances documentaire et nommez-la P7 Demo · V57. Utilisez un espace de test à accès restreint.
2. Ouvrez les paramètres avancés avant le téléversement. Activez la recherche RAG pour les passages de texte et, pour l'exercice Wiki, activez en plus la création automatique de pages Wiki. Pour les relations, suivez d'abord le guide du graphe de connaissances.

Enregistrez la base de connaissances. Ajoutez les sept fichiers décompressés comme documents et lancez le traitement. Vérifiez la liste des fichiers. Un texte consultable ne signifie pas que le Wiki et le graphe sont également prêts.

## Essayer dans le chat

1. Ouvrez un nouveau chat. Sous le champ de saisie, cliquez sur l'agent actuel et sélectionnez le nom dans le tableau. Saisissez @V57 et sélectionnez la base de connaissances dans la liste de résultats. Un seul résultat de fichier limite la question à ce fichier.
2. Vérifiez le nom au-dessus du champ de saisie avant l'envoi. Supprimez les sources étrangères avec la croix. Limitez également l'accès via les autorisations.
3. Sélectionnez la base de connaissances avec B57.csv. Lisez la règle de calcul dans B57.pdf. Demandez le produit, le statut, la quantité et le prix unitaire. Faites indiquer les lignes utilisées et comparez la somme avec le tableau d'origine.

**Analyste de données DocBits** ↔ DocBits Datenanalyst

Si vous ne voyez que des fichiers individuels, vérifiez que vous êtes dans la bonne organisation et que vous disposez de droits de lecture sur la base de connaissances. Parmi les résultats, sélectionnez la collection avec l'icône de dossier.

```text
Quel est le montant net confirmé pour P7 par site et au total ? Multiplie la quantité par le prix unitaire et exclus les commandes annulées. Réponds en français en trois phrases courtes au maximum avec les sources.
```

<figure><img src="../../../.gitbook/assets/cb-select-fr-in4.png" alt="Question de départ · Analyste de données DocBits"><figcaption><p>Question de départ · Analyste de données DocBits</p></figcaption></figure>

## Réponse issue du test

La capture d'écran montre un test avec les originaux allemands des fichiers d'exercice. Le téléchargement contient la version dans votre langue. Les identifiants de fichiers et les chiffres restent identiques. La formulation et les passages cités peuvent différer.

<figure><img src="../../../.gitbook/assets/cb-select-fr-out4.png" alt="Analyste de données DocBits · B57.csv · B57.pdf"><figcaption><p>Analyste de données DocBits · B57.csv · B57.pdf</p></figcaption></figure>

Ouvrez la source indiquée et comparez la réponse à la solution de contrôle. S'il manque un lien vers la source, ouvrez le fichier directement dans la base de connaissances. Une réponse seule ne montre pas encore quel outil l'agent a effectivement utilisé.

### Solution de contrôle

Pour P7, B01 et B02 à l'usine Nord donnent au total 1900 EUR. B03 à l'usine Sud donne 1200 EUR. La valeur nette confirmée est de 3100 EUR. B04 est annulé et B05 appartient à P8. Le montant est une valeur de commande, pas une prévision de surcoûts.

Le fichier CSV ne précise pas la devise. B57.pdf confirme que les prix unitaires sont en euros.

Seules les commandes confirmées pour P7 comptent dans la valeur nette concernée. La colonne quantité contient des nombres de pièces. Le prix unitaire est indiqué en EUR. Les lignes annulées ne sont pas comptées.

| Commande | Usine | Produit | Statut | Quantité | Prix unitaire (EUR) |
| --- | --- | --- | --- | --- | --- |
| B01 | Nord | P7 | Confirmé | 10 | 120 |
| B02 | Nord | P7 | Confirmé | 5 | 140 |
| B03 | Sud | P7 | Confirmé | 8 | 150 |
| B04 | Nord | P7 | Annulé | 3 | 120 |
| B05 | Ouest | P8 | Confirmé | 2 | 200 |

**B01 + B02 + B03** · 10 × 120 + 5 × 140 + 8 × 150 = **3100 EUR**

### En cas de problème

Si le tableau n'est pas trouvé, vérifiez l'import du fichier CSV ou Excel et les noms de colonnes. B57.pdf seul ne contient aucun montant. En cas d'écart, contrôlez le statut, le produit et le format des nombres.

## Dix questions à copier

La première question correspond au test. Les neuf autres questions sont des exercices pour votre propre base de connaissances. Les références aux sources dans les enregistrements concernent les données d'exemple.

1. Quel est le montant net confirmé pour P7 par site et au total ? Multiplie la quantité par le prix unitaire et exclus les commandes annulées.
2. Combien de commandes confirmées pour P7 la table contient-elle ?
3. Combien d'unités de P7 sont confirmées par site ?
4. Quel est le montant de la commande annulée ?
5. Quelles lignes as-tu utilisées pour le montant confirmé de P7 ?
6. Quel est le montant net confirmé de P8 ?
7. Quelle est la différence entre les montants confirmés de P7 et P8 ?
8. Quelle part du montant confirmé de P7 revient au site Sud ?
9. Quel serait le résultat pour P7 si l'on incluait à tort la commande annulée ?
10. Les totaux des sites correspondent-ils au montant global de toutes les commandes confirmées ?

## Quand vous devriez changer

Si vous voulez savoir si la commande est reprise dans l'avenant, passez à la comparaison de contrats. Pour le lien entre la commande et la ligne de production, vous avez besoin en plus d'un justificatif d'utilisation.

[Standard](standard.md) · [Thorough](thorough.md) · [Questions au wiki](wiki-questioner.md) · [Expert du graphe de connaissances](knowledge-graph-expert.md)

## Poursuivre le travail en équipe

Pour des contrôles récurrents, vous pouvez configurer un agent personnalisé avec les accès en lecture nécessaires. Testez la consigne d'abord dans le chat. Limitez une future automatisation à un brouillon interne et vérifiez l'historique avant chaque utilisation régulière.

### Consigne pour l'agent personnalisé

```text
Calculez pour chaque nouvelle liste de commandes les valeurs nettes confirmées par produit et par usine. Indiquez les filtres, les lignes utilisées et une somme de contrôle. Soumettez les lignes incomplètes pour vérification.
```

[Collaboration de plusieurs agents](../multi-agent.md) · [Configurer des agents personnalisés](../agents.md) · [Automatisations](../automations.md) · [Base de connaissances et recherche](../knowledge-bases-and-search.md)

[Retour à la sélection](../choose-the-right-agent.md)
