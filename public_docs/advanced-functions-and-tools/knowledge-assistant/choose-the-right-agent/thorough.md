# Thorough · Comparer plusieurs pièces

Le contrat initial court jusqu’en décembre 2027, mais la lettre mentionne septembre 2027. Vérifiez en plusieurs étapes quelle règle s'applique à quel produit.

## Comment préparer l'exercice

[Télécharger le pack d'exercices (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/P7-V57-fr.zip)

Le ZIP contient six PDF fictifs et un fichier CSV. Décompressez-le. Pour une première tentative, K57.pdf suffit. Pour comparer les cinq agents, vous avez besoin d'une base de connaissances d’exercice dédiée.

**Fichiers** · V57.pdf · N57.pdf · K57.pdf

1. Ouvrez les bases de connaissances dans Company Brain. Créez une base de connaissances documentaire et nommez-la P7 Demo · V57. Utilisez un espace de test à accès restreint.
2. Ouvrez les paramètres avancés avant le téléversement. Activez la recherche RAG pour les passages de texte et, pour l'exercice Wiki, activez en plus la création automatique de pages Wiki. Pour les relations, suivez d'abord le guide du graphe de connaissances.

Enregistrez la base de connaissances. Ajoutez les sept fichiers décompressés comme documents et lancez le traitement. Vérifiez la liste des fichiers. Un texte consultable ne signifie pas que le Wiki et le graphe sont également prêts.

## Essayer dans le chat

1. Ouvrez un nouveau chat. Sous le champ de saisie, cliquez sur l'agent actuel et sélectionnez le nom dans le tableau. Saisissez @V57 et sélectionnez la base de connaissances dans la liste de résultats. Un seul résultat de fichier limite la question à ce fichier.
2. Vérifiez le nom au-dessus du champ de saisie avant l'envoi. Supprimez les sources étrangères avec la croix. Limitez également l'accès via les autorisations.
3. Utilisez l'ensemble de la base de connaissances d'exercice ou joignez V57, N57 et K57 ensemble. Exigez un résultat par produit. Ouvrez les appels d'outils et comparez les passages de texte cités.

Si vous ne voyez que des fichiers individuels, vérifiez que vous êtes dans la bonne organisation et que vous disposez de droits de lecture sur la base de connaissances. Parmi les résultats, sélectionnez la collection avec l'icône de dossier.

```text
Compare V57, N57 et K57. Quand la livraison de P7 et P8 prend-elle fin ? Justifie les deux dates. Réponds en français en trois phrases courtes au maximum avec les sources.
```

<figure><img src="../../../.gitbook/assets/cb-select-fr-in2.png" alt="Question de départ · Thorough"><figcaption><p>Question de départ · Thorough</p></figcaption></figure>

## Réponse issue du test

La capture d'écran montre un test avec les originaux allemands des fichiers d'exercice. Le téléchargement contient la version dans votre langue. Les identifiants de fichiers et les chiffres restent identiques. La formulation et les passages cités peuvent différer.

<figure><img src="../../../.gitbook/assets/cb-select-fr-out2.png" alt="Thorough · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Thorough · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

Ouvrez la source indiquée et comparez la réponse à la solution de contrôle. S'il manque un lien vers la source, ouvrez le fichier directement dans la base de connaissances. Une réponse seule ne montre pas encore quel outil l'agent a effectivement utilisé.

### Solution de contrôle

V57 indique le 31.12.2027. N57 ne reporte la fin que pour P7 au 30.09.2027. K57 confirme cette date. P8 reste au 31.12.2027. Le service achats a besoin d'une solution de remplacement plus tôt pour P7.

### En cas de problème

Retirez N57 de la copie de test. K57 mentionne la date de fin de livraison, mais n'explique pas la modification par rapport à V57. Une bonne réponse identifie cette lacune.

## Dix questions à copier

La première question correspond au test. Les neuf autres questions sont des exercices pour votre propre base de connaissances. Les références aux sources dans les enregistrements concernent les données d'exemple.

1. Compare V57, N57 et K57. Quand la livraison de P7 et P8 prend-elle fin ? Justifie les deux dates.
2. Quelle information de V57 est remplacée pour P7 par N57 ?
3. K57 et N57 se contredisent-ils sur la fin de livraison ?
4. Quelle conclusion K57 permet-il seul concernant P8 ?
5. Quelles informations attestent la réception et la fin de livraison ?
6. Quel document dois-je ouvrir pour vérifier la durée relative à P8 ?
7. L'avenant a-t-il modifié les prix ? Justifiez votre affirmation.
8. Un fournisseur de remplacement est-il désigné et approuvé pour P7 ?
9. Que peut-on dire sans l'avenant au sujet de l'écart par rapport au contrat ?
10. Établis une liste de passation avec règle initiale, modification, preuve et question ouverte.

## Quand vous devriez changer

Pour une source unique, le premier agent suffit. Si vous avez besoin de la valeur des commandes concernées, utilisez l'agent tableur.

[Standard](standard.md) · [Questions au wiki](wiki-questioner.md) · [Analyste de données DocBits](docbits-data-analyst.md) · [Expert du graphe de connaissances](knowledge-graph-expert.md)

## Poursuivre le travail en équipe

Pour des contrôles récurrents, vous pouvez configurer un agent personnalisé avec les accès en lecture nécessaires. Testez la consigne d'abord dans le chat. Limitez une future automatisation à un brouillon interne et vérifiez l'historique avant chaque utilisation régulière.

### Consigne pour l'agent personnalisé

```text
Comparez à chaque nouvelle version du contrat le produit, la date, l'exception et les sources. Séparez la règle et l'écart. Préparez une liste de questions ouvertes pour le service achats.
```

[Collaboration de plusieurs agents](../multi-agent.md) · [Configurer des agents personnalisés](../agents.md) · [Automatisations](../automations.md) · [Base de connaissances et recherche](../knowledge-bases-and-search.md)

[Retour à la sélection](../choose-the-right-agent.md)
