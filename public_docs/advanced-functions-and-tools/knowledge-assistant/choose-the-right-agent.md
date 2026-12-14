# Choisir le bon agent

## Quel agent correspond à ma question ?

Le fournisseur Demo Nord annonce l'arrêt des livraisons de P7. Les achats doivent éclaircir trois points aujourd'hui. Quand la livraison prend-elle fin ? Quel est le montant commandé ? Quels sites ont besoin d'une solution de remplacement ? Choisissez l'agent en fonction de la question à laquelle vous souhaitez répondre.

Ces cinq entrées sont des agents intégrés. Le choix du modèle linguistique est un réglage distinct. Vous pouvez configurer séparément des agents personnalisés pour des tâches et des sources de données fixes.

<figure><img src="../../.gitbook/assets/cb-select-fr-choice.png" alt="Quel agent correspond à ma question ?"><figcaption><p>Quel agent correspond à ma question ?</p></figcaption></figure>

| Votre question | Agent dans le chat | Ce que vous vérifiez |
| --- | --- | --- |
| Trouver une date | [Standard](choose-the-right-agent/standard.md) | Réception et fin de livraison |
| Comparer plusieurs pièces | [Thorough](choose-the-right-agent/thorough.md) | Règle et exception |
| Comprendre un processus | [Questions au wiki](choose-the-right-agent/wiki-questioner.md) | Responsabilités et étapes de vérification |
| Calculer avec des tableaux | [Analyste de données DocBits](choose-the-right-agent/docbits-data-analyst.md) | Montant et lignes exclues |
| Suivre des dépendances | [Expert du graphe de connaissances](choose-the-right-agent/knowledge-graph-expert.md) | Liaison et justificatif d'origine |

<figure><img src="../../.gitbook/assets/cb-select-fr-menu.png" alt="Entrée dans le menu de sélection"><figcaption><p>Entrée dans le menu de sélection</p></figcaption></figure>

Sur les versions plus anciennes, les deux premières entrées peuvent encore s'appeler Quick Answer et Smart Reasoning. L'ordre et les agents visibles dépendent des fonctions activées.

Certains noms apparaissent en allemand dans les captures. Voici les correspondances. **Questions au wiki** ↔ Wiki-Fragen · **Analyste de données DocBits** ↔ DocBits Datenanalyst · **Expert du graphe de connaissances** ↔ Wissensgraph-Experte

## Comment préparer l'exercice

[Télécharger le pack d'exercices (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/P7-V57-fr.zip)

Le ZIP contient six PDF fictifs et un fichier CSV. Décompressez-le. Pour une première tentative, K57.pdf suffit. Pour comparer les cinq agents, vous avez besoin d'une base de connaissances d’exercice dédiée.

### Démarrage rapide avec un fichier

Pour la question rapide, vous pouvez téléverser K57.pdf directement dans une nouvelle conversation. Pour les exercices wiki et graphe, une simple pièce jointe ne suffit pas.

### Fichiers

1. Ouvrez les bases de connaissances dans Company Brain. Créez une base de connaissances documentaire et nommez-la P7 Demo · V57. Utilisez un espace de test à accès restreint.
2. Ouvrez les paramètres avancés avant le téléversement. Activez la recherche RAG pour les passages de texte et, pour l'exercice Wiki, activez en plus la création automatique de pages Wiki. Pour les relations, suivez d'abord le guide du graphe de connaissances.
3. Enregistrez la base de connaissances. Ajoutez les sept fichiers décompressés comme documents et lancez le traitement. Vérifiez la liste des fichiers. Un texte consultable ne signifie pas que le Wiki et le graphe sont également prêts.

[Activer le graphe de connaissances](choose-the-right-agent/knowledge-graph-expert.md)

<figure><img src="../../.gitbook/assets/cb-select-fr-index.png" alt="Base de connaissances et recherche"><figcaption><p>Base de connaissances et recherche</p></figcaption></figure>

Ouvrez un nouveau chat. Sous le champ de saisie, cliquez sur l'agent actuel et sélectionnez le nom dans le tableau. Saisissez @V57 et sélectionnez la base de connaissances dans la liste de résultats. Un seul résultat de fichier limite la question à ce fichier.

Vérifiez le nom au-dessus du champ de saisie avant l'envoi. Supprimez les sources étrangères avec la croix. Limitez également l'accès via les autorisations.

Si vous ne voyez que des fichiers individuels, vérifiez que vous êtes dans la bonne organisation et que vous disposez de droits de lecture sur la base de connaissances. Parmi les résultats, sélectionnez la collection avec l'icône de dossier.

## Un cas, cinq angles d'approche

La capture d'écran montre un test avec les originaux allemands des fichiers d'exercice. Le téléchargement contient la version dans votre langue. Les identifiants de fichiers et les chiffres restent identiques. La formulation et les passages cités peuvent différer.

### 1 · [Standard](choose-the-right-agent/standard.md)

À quelle date la livraison de P7 prend-elle fin selon K57 ? Indique la source.

<figure><img src="../../.gitbook/assets/cb-select-fr-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

K57 confirme la date de fin de livraison pour P7 au 30.09.2027. Le 15.06.2027 correspond à la réception du document. Cette source ne dit rien au sujet de P8.

### 2 · [Thorough](choose-the-right-agent/thorough.md)

Compare V57, N57 et K57. Quand la livraison de P7 et P8 prend-elle fin ? Justifie les deux dates.

<figure><img src="../../.gitbook/assets/cb-select-fr-out2.png" alt="Thorough · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Thorough · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

V57 indique le 31.12.2027. N57 ne reporte la fin que pour P7 au 30.09.2027. K57 confirme cette date. P8 reste au 31.12.2027. Le service achats a besoin d'une solution de remplacement plus tôt pour P7.

### 3 · [Questions au wiki](choose-the-right-agent/wiki-questioner.md)

Comment se déroule le changement de fournisseur pour P7 ? Indique les responsabilités et lie les pages du Wiki.

<figure><img src="../../.gitbook/assets/cb-select-fr-out3.png" alt="Questions au wiki · W57.pdf"><figcaption><p>Questions au wiki · W57.pdf</p></figcaption></figure>

Le service achats enregistre le préavis et détermine les usines concernées. Le contrôle qualité vérifie Z17 et Z18. S'il manque une date, il demande des informations par écrit. Ce n'est qu'après la vérification que la direction d'usine confirme la conversion.

### 4 · [Analyste de données DocBits](choose-the-right-agent/docbits-data-analyst.md)

Quel est le montant net confirmé pour P7 par site et au total ? Multiplie la quantité par le prix unitaire et exclus les commandes annulées.

<figure><img src="../../.gitbook/assets/cb-select-fr-out4.png" alt="Analyste de données DocBits · B57.csv · B57.pdf"><figcaption><p>Analyste de données DocBits · B57.csv · B57.pdf</p></figcaption></figure>

Pour P7, B01 et B02 à l'usine Nord donnent au total 1900 EUR. B03 à l'usine Sud donne 1200 EUR. La valeur nette confirmée est de 3100 EUR. B04 est annulé et B05 appartient à P8. Le montant est une valeur de commande, pas une prévision de surcoûts.

### 5 · [Expert du graphe de connaissances](choose-the-right-agent/knowledge-graph-expert.md)

Quels sites et quelles lignes sont liés à Demo Nord via P7 ? Montre les relations avec les sources.

<figure><img src="../../.gitbook/assets/cb-select-fr-out5.png" alt="Expert du graphe de connaissances · R57.pdf"><figcaption><p>Expert du graphe de connaissances · R57.pdf</p></figcaption></figure>

Demo Nord livre P7. L'usine Nord utilise P7 en L1 et l'usine Sud en L2. L'usine Ouest utilise P8 en L3. Le fait que Demo Nord soit un fournisseur commun ne suffit pas à considérer L3 comme une ligne concernée.

## Cinq résultats pour le transfert

Regroupez les cinq résultats vérifiés dans un tableau avec source, constat, question ouverte et personne responsable. Le changement dans le menu de sélection ne transmet aucune tâche automatiquement. En cas de délégation, vérifiez les appels d'outils et la clôture de chaque tâche. Si la fonction manque, transmettez les résultats manuellement.

```text
Résumez uniquement les constats vérifiés concernant le changement de fournisseur. Séparez les dates de fin, le montant de commande confirmé, les lignes concernées, les justificatifs manquants et les responsabilités. Indiquez la source pour chaque affirmation. Signalez les lacunes. Ne déclenchez aucune commande, aucune validation ni aucun message.
```

### Tester deux sous-tâches dans le même chat

Pour cet exercice, sélectionnez le deuxième agent de la liste. Démarrez une nouvelle conversation. La commande contient les données déjà vérifiées. Vous testez ainsi la délégation. Pour la recherche dans les documents originaux, utilisez les exercices individuels.

```text
Lancez deux sous-agents en parallèle avec spawn_agent. N'utilisez que ces données d'exercice vérifiées. A vérifie les échéances de V57 et N57. B vérifie l'étendue de R57 et B57. V57 expire le 31.12.2027, N57 reporte P7 au 30.09.2027. R57 mentionne P7 en L1 et L2, P8 en L3. La valeur confirmée de P7 selon B57 est de 3100 EUR. Attendez les deux et synthétisez les résultats pour les achats en trois phrases maximum. Aucun envoi, aucune approbation. Si vous ne pouvez pas démarrer les deux sous-agents, précisez lequel n’a pas démarré. Réponds en français en trois phrases courtes au maximum avec les sources.
```

Ouvrez les appels d'outils et recherchez deux tâches terminées. Deux paragraphes dans la réponse ne suffisent pas comme preuve. Les rôles A et B s'appliquent à cette commande. Les cinq entrées du menu ne sont pas exécutées automatiquement ensemble pour autant.

<figure><img src="../../.gitbook/assets/cb-select-fr-joint.png" alt="Vérifier les appels d&#x27;outils"><figcaption><p>Vérifier les appels d&#x27;outils</p></figcaption></figure>

[Collaboration de plusieurs agents](multi-agent.md) · [Configurer des agents personnalisés](agents.md) · [Automatisations](automations.md) · [Base de connaissances et recherche](knowledge-bases-and-search.md)

## Testez par vous-même

Pour votre première tentative, choisissez un cas avec un résultat connu. Remplacez ensuite les fichiers d'exercice par vos propres documents validés. Vérifiez d'abord un cas avec des pièces complètes, puis un cas avec une lacune.

[Collaboration de plusieurs agents · 12](multi-agent-use-cases.md)

## Assistants des modèles sectoriels

Les **Custom Agents** de la liste sont les assistants de vos modèles sectoriels (voir [Modèles sectoriels](industry-templates/README.md)). Ils sont prêts pour les documents d'un secteur : chacun a des instructions fixes et travaille avec les bases de connaissances de son modèle. Tous travaillent en plusieurs étapes et utilisent la recherche, la lecture de documents et la liste des documents ; certains peuvent aussi vous poser une question. <!-- docbits/templates/*/agents.yaml: 27 agents, all mode smart-reasoning, tools search_knowledge, read_document, list_documents, 17 with ask_user, 2 with query_knowledge_graph -->

Lorsque vous en choisissez un, ses bases de connaissances s'affichent sous forme de pastilles au-dessus du champ de saisie. Pour des questions sur les documents de votre secteur, choisissez l'assistant correspondant plutôt qu'un agent intégré.

## Choisir les bases de connaissances

Les agents intégrés sont configurés pour chercher dans toutes les bases de connaissances que vous avez le droit de lire. Les pastilles au-dessus du champ de saisie indiquent les bases de connaissances utilisées ; vous pouvez en retirer une avec son **×** pour restreindre la recherche. Moins de bases de connaissances, mais mieux adaptées, donnent des réponses plus précises.

## Wiki et graphe de connaissances : à quoi s'attendre

Les deux agents spécialisés ne sont utiles que sur des bases de connaissances disposant de l'index correspondant. Huit des neuf modèles sectoriels utilisent la recherche documentaire standard (« RAG Search ») et n'ont ni Wiki ni graphe de connaissances. Le modèle **Juridique et contrats** construit un graphe de connaissances dans sa base de connaissances **Contracts and amendments** (voir [Juridique et contrats](industry-templates/legal-and-contracts.md)). L'option Wiki et le paramètre du graphe de connaissances sont proposés dans les paramètres de la base de connaissances, et les deux agents apparaissent dans la liste des agents. Nous avons testé le Wiki et le graphe de connaissances sur des bases de connaissances de démonstration distinctes, pas de bout en bout sur les modèles sectoriels.
## Qu'est-ce qui est activé dans votre environnement ?

Dans Paramètres, Organisation, Fonctions, vous voyez l'état de chaque fonction. Il vaut pour votre organisation et peut différer de notre environnement de test.

* **Activé :** l'organisation autorise la fonction. Par exemple, les modèles que vous avez ajoutés ne sont utilisables que tant que **Modèles personnalisés** (Own models) est sur **Activé**.
* **Désactivé :** la fonction est proposée, mais désactivée. Vérifiez les préconditions ; un administrateur peut ensuite l'activer.
* **Pas encore disponible :** la fonction n'est pas proposée dans votre environnement pour le moment et vous ne pouvez pas l'activer.

Dans notre environnement de test, les modèles personnalisés et les services MCP étaient activés lors du dernier contrôle. La recherche Web, les sources de données, le bac à sable de code et les canaux affichaient Pas encore disponible. C'est un instantané, pas une promesse. Ce qui compte, c'est ce qu'affiche votre environnement sous Paramètres, Organisation, Fonctions. Nous ne nous engageons ni sur ces fonctions ni sur un canal ou un connecteur précis pour votre environnement. L'affichage d'un interrupteur ne prouve pas à lui seul une connexion utilisable.

[Administration](administration.md) · [Faire travailler plusieurs agents ensemble](multi-agent.md)

Voir aussi : [Tâches et où les trouver](tasks-and-where-to-find-them.md#poser-une-question-et-ouvrir-la-source) et [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md).
