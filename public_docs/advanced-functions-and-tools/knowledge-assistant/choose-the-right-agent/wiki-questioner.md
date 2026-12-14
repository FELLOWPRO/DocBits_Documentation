# Questions au wiki · Comprendre un processus

Une nouvelle collègue prend en charge le service achats. Elle ne connaît pas encore les noms de fichiers et souhaite comprendre qui prépare un changement et qui le confirme.

## Comment préparer l'exercice

[Télécharger le pack d'exercices (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/P7-V57-fr.zip)

Le ZIP contient six PDF fictifs et un fichier CSV. Décompressez-le. Pour une première tentative, K57.pdf suffit. Pour comparer les cinq agents, vous avez besoin d'une base de connaissances d’exercice dédiée.

**Fichiers** · W57.pdf

1. Ouvrez les bases de connaissances dans Company Brain. Créez une base de connaissances documentaire et nommez-la P7 Demo · V57. Utilisez un espace de test à accès restreint.
2. Ouvrez les paramètres avancés avant le téléversement. Activez la recherche RAG pour les passages de texte et, pour l'exercice Wiki, activez en plus la création automatique de pages Wiki. Pour les relations, suivez d'abord le guide du graphe de connaissances.

<figure><img src="../../../.gitbook/assets/cb-select-fr-index.png" alt="Base de connaissances et recherche"><figcaption><p>Base de connaissances et recherche</p></figcaption></figure>

Enregistrez la base de connaissances. Ajoutez les sept fichiers décompressés comme documents et lancez le traitement. Vérifiez la liste des fichiers. Un texte consultable ne signifie pas que le Wiki et le graphe sont également prêts.

## Essayer dans le chat

1. Ouvrez un nouveau chat. Sous le champ de saisie, cliquez sur l'agent actuel et sélectionnez le nom dans le tableau. Saisissez @V57 et sélectionnez la base de connaissances dans la liste de résultats. Un seul résultat de fichier limite la question à ce fichier.
2. Vérifiez le nom au-dessus du champ de saisie avant l'envoi. Supprimez les sources étrangères avec la croix. Limitez également l'accès via les autorisations.
3. Ouvrez l'onglet Wiki dans la base de connaissances. Attendez la génération des pages. Commencez dans le chat par la question de processus. Suivez un lien thématique jusqu'à la procédure de travail W57.

**Questions au wiki** ↔ Wiki-Fragen

Si vous ne voyez que des fichiers individuels, vérifiez que vous êtes dans la bonne organisation et que vous disposez de droits de lecture sur la base de connaissances. Parmi les résultats, sélectionnez la collection avec l'icône de dossier.

```text
Comment se déroule le changement de fournisseur pour P7 ? Indique les responsabilités et lie les pages du Wiki. Réponds en français en trois phrases courtes au maximum avec les sources.
```

<figure><img src="../../../.gitbook/assets/cb-select-fr-in3.png" alt="Question de départ · Questions au wiki"><figcaption><p>Question de départ · Questions au wiki</p></figcaption></figure>

## Réponse issue du test

La capture d'écran montre un test avec les originaux allemands des fichiers d'exercice. Le téléchargement contient la version dans votre langue. Les identifiants de fichiers et les chiffres restent identiques. La formulation et les passages cités peuvent différer.

<figure><img src="../../../.gitbook/assets/cb-select-fr-out3.png" alt="Questions au wiki · W57.pdf"><figcaption><p>Questions au wiki · W57.pdf</p></figcaption></figure>

Ouvrez la source indiquée et comparez la réponse à la solution de contrôle. S'il manque un lien vers la source, ouvrez le fichier directement dans la base de connaissances. Une réponse seule ne montre pas encore quel outil l'agent a effectivement utilisé.

### Solution de contrôle

Le service achats enregistre le préavis et détermine les usines concernées. Le contrôle qualité vérifie Z17 et Z18. S'il manque une date, il demande des informations par écrit. Ce n'est qu'après la vérification que la direction d'usine confirme la conversion.

### En cas de problème

Vérifiez sans W57 si la responsabilité de la confirmation reste indéterminée. S'il manque des pages wiki, vérifiez l'indexation, la création automatique et le statut de traitement. Pour une citation exacte, lisez W57 dans l'original.

## Dix questions à copier

La première question correspond au test. Les neuf autres questions sont des exercices pour votre propre base de connaissances. Les références aux sources dans les enregistrements concernent les données d'exemple.

1. Comment se déroule le changement de fournisseur pour P7 ? Indique les responsabilités et lie les pages du Wiki.
2. Quelles étapes le service achats accomplit-il après la réception d'une résiliation ?
3. Quelles preuves le service assurance qualité vérifie-t-il ?
4. Qui confirme la bascule ?
5. Comment l'équipe procède-t-elle lorsqu'une date est manquante ?
6. Pourquoi un projet de document ne suffit-il pas pour la bascule ?
7. Où trouver la procédure de travail initiale pour la passation ?
8. Quels articles une nouvelle collègue devrait-elle lire en premier ?
9. Que devrait savoir l'intérimaire au sujet de P7 et P8 ?
10. Quels points pour l'intégration restent encore ouverts dans le Wiki ?

## Quand vous devriez changer

Utilisez la recherche documentaire pour le texte exact. Si vous voulez savoir quelle ligne de production est concernée, vérifiez les relations dans le graphe de connaissances.

[Standard](standard.md) · [Thorough](thorough.md) · [Analyste de données DocBits](docbits-data-analyst.md) · [Expert du graphe de connaissances](knowledge-graph-expert.md)

## Poursuivre le travail en équipe

Pour des contrôles récurrents, vous pouvez configurer un agent personnalisé avec les accès en lecture nécessaires. Testez la consigne d'abord dans le chat. Limitez une future automatisation à un brouillon interne et vérifiez l'historique avant chaque utilisation régulière.

### Consigne pour l'agent personnalisé

```text
Créez à partir des pages wiki validées une check-list pour l'intérimaire. Indiquez la tâche, le rôle responsable et la source originale. Signalez les justificatifs manquants et les instructions obsolètes.
```

[Collaboration de plusieurs agents](../multi-agent.md) · [Configurer des agents personnalisés](../agents.md) · [Automatisations](../automations.md) · [Base de connaissances et recherche](../knowledge-bases-and-search.md)

[Retour à la sélection](../choose-the-right-agent.md)
