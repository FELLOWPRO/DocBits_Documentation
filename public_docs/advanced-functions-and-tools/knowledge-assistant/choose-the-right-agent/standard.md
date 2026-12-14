# Standard · Trouver une date

Vous appelez l'usine et avez besoin de la date de fin de livraison pour P7. Une question précise sur une seule valeur suffit.

## Comment préparer l'exercice

[Télécharger le pack d'exercices (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/P7-V57-fr.zip)

Le ZIP contient six PDF fictifs et un fichier CSV. Décompressez-le. Pour une première tentative, K57.pdf suffit. Pour comparer les cinq agents, vous avez besoin d'une base de connaissances d’exercice dédiée.

**Fichiers** · K57.pdf

1. Ouvrez les bases de connaissances dans Company Brain. Créez une base de connaissances documentaire et nommez-la P7 Demo · V57. Utilisez un espace de test à accès restreint.
2. Ouvrez les paramètres avancés avant le téléversement. Activez la recherche RAG pour les passages de texte et, pour l'exercice Wiki, activez en plus la création automatique de pages Wiki. Pour les relations, suivez d'abord le guide du graphe de connaissances.

Enregistrez la base de connaissances. Ajoutez les sept fichiers décompressés comme documents et lancez le traitement. Vérifiez la liste des fichiers. Un texte consultable ne signifie pas que le Wiki et le graphe sont également prêts.

## Essayer dans le chat

1. Ouvrez un nouveau chat. Sous le champ de saisie, cliquez sur l'agent actuel et sélectionnez le nom dans le tableau. Saisissez @V57 et sélectionnez la base de connaissances dans la liste de résultats. Un seul résultat de fichier limite la question à ce fichier.
2. Vérifiez le nom au-dessus du champ de saisie avant l'envoi. Supprimez les sources étrangères avec la croix. Limitez également l'accès via les autorisations.
3. Ouvrez K57.pdf via le trombone ou sélectionnez la base de connaissances d'exercice. Posez la question en indiquant l'identifiant du document. Ouvrez la référence de source à côté de la date.

Si vous ne voyez que des fichiers individuels, vérifiez que vous êtes dans la bonne organisation et que vous disposez de droits de lecture sur la base de connaissances. Parmi les résultats, sélectionnez la collection avec l'icône de dossier.

```text
À quelle date la livraison de P7 prend-elle fin selon K57 ? Indique la source. Réponds en français en trois phrases courtes au maximum avec les sources.
```

<figure><img src="../../../.gitbook/assets/cb-select-fr-in1.png" alt="Question de départ · Standard"><figcaption><p>Question de départ · Standard</p></figcaption></figure>

## Réponse issue du test

La capture d'écran montre un test avec les originaux allemands des fichiers d'exercice. Le téléchargement contient la version dans votre langue. Les identifiants de fichiers et les chiffres restent identiques. La formulation et les passages cités peuvent différer.

<figure><img src="../../../.gitbook/assets/cb-select-fr-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

Ouvrez la source indiquée et comparez la réponse à la solution de contrôle. S'il manque un lien vers la source, ouvrez le fichier directement dans la base de connaissances. Une réponse seule ne montre pas encore quel outil l'agent a effectivement utilisé.

### Solution de contrôle

K57 confirme la date de fin de livraison pour P7 au 30.09.2027. Le 15.06.2027 correspond à la réception du document. Cette source ne dit rien au sujet de P8.

### En cas de problème

Écartez K57 et demandez la date de réception du document. Le contrat ne contient que la règle relative à la documentation. Ne confondez pas la durée du contrat avec la réception du préavis.

## Dix questions à copier

La première question correspond au test. Les neuf autres questions sont des exercices pour votre propre base de connaissances. Les références aux sources dans les enregistrements concernent les données d'exemple.

1. À quelle date la livraison de P7 prend-elle fin selon K57 ? Indique la source.
2. Quand le courrier K57 a-t-il été reçu ?
3. Qui a envoyé la résiliation ?
4. Quelle pompe est mentionnée dans K57 ?
5. Un fournisseur de remplacement est-il déjà confirmé selon K57 ?
6. Quand se termine la durée du contrat initial V57 ?
7. Quelle est la durée de préavis dans V57 ?
8. Quels produits V57 mentionne-t-il ?
9. Qui documente la réception selon V57 ?
10. Quel est le nom du certificat de contrôle pour P7 selon W57 ?

## Quand vous devriez changer

Dès que deux dates sont sur la table, comparez le contrat initial et l'avenant avec le second agent.

[Thorough](thorough.md) · [Questions au wiki](wiki-questioner.md) · [Analyste de données DocBits](docbits-data-analyst.md) · [Expert du graphe de connaissances](knowledge-graph-expert.md)

## Poursuivre le travail en équipe

Pour des contrôles récurrents, vous pouvez configurer un agent personnalisé avec les accès en lecture nécessaires. Testez la consigne d'abord dans le chat. Limitez une future automatisation à un brouillon interne et vérifiez l'historique avant chaque utilisation régulière.

### Consigne pour l'agent personnalisé

```text
Pour chaque nouveau préavis, relevez la date de réception, le produit concerné, la date de fin de livraison et la source. Signalez les informations inconnues et soumettez-les au service achats pour vérification.
```

[Collaboration de plusieurs agents](../multi-agent.md) · [Configurer des agents personnalisés](../agents.md) · [Automatisations](../automations.md) · [Base de connaissances et recherche](../knowledge-bases-and-search.md)

[Retour à la sélection](../choose-the-right-agent.md)
