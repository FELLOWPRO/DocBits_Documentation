# Choisir le bon agent

Dans **Chat**, vous choisissez un **agent** sous le champ de saisie. L'agent détermine la manière dont votre question est traitée : par un seul coup d'œil rapide dans vos documents, ou en plusieurs étapes avec des outils. Cette page présente les cinq agents intégrés et explique quand utiliser lequel. Les agents des modèles sectoriels sont traités à la fin.

{% hint style="info" %}
Nous avons testé en détail les assistants des modèles sectoriels. Nous n'avons pas testé systématiquement les cinq agents intégrés. Leurs descriptions ci-dessous reflètent leur configuration. Quel que soit l'agent utilisé, vérifiez une réponse à partir de sa source.
{% endhint %}

## Les cinq agents intégrés

| Agent | À utiliser pour | Fonctionnement | Rapidité et coût (approximatifs) | Prérequis | Limites |
| --- | --- | --- | --- | --- | --- |
| **Quick Answer** (par défaut) | Une question sur un ou plusieurs documents : une valeur, une clause, une date. | Recherche les meilleurs passages dans vos bases de connaissances et répond à partir de ceux-ci en une seule passe. Reformule d'abord la question pour trouver davantage de résultats. | En général l'agent le plus rapide. | Des documents dans une base de connaissances. | Une seule passe : il ne planifie ni ne compare étape par étape. Ouvrez la source pour vérifier la valeur. |
| **Smart Reasoning** | Une question qui demande plusieurs étapes : comparer des documents, approfondir un premier résultat, lire un document en entier. | Travaille en boucle : il réfléchit, cherche, lit des documents et recommence jusqu'à pouvoir répondre. Il peut aussi consulter le graphe de connaissances et vous poser une question. | En général plus lent que Quick Answer, car il travaille en plusieurs étapes et sollicite le modèle plusieurs fois. | Des documents dans une base de connaissances. | Peut prendre plus de temps et utiliser plus d'étapes que la question ne l'exige. Pour une simple recherche, utilisez Quick Answer. |
| **Wiki Questioner** | Des questions sur une base de connaissances dotée d'un **Wiki** : des pages de synthèse générées et reliées entre elles à partir de vos documents. | Cherche et lit les pages du Wiki et suit les liens. Pour des citations exactes, il ouvre le document d'origine. | Plusieurs étapes, comme Smart Reasoning. | Une base de connaissances avec l'indexation « Wiki ». | Sur une base de connaissances sans Wiki, il n'a rien à chercher, comme dans les modèles sectoriels. |
| **DocBits Data Analyst** | Des chiffres issus d'une feuille de calcul : totaux, moyennes, parts, nombres dans un document **CSV ou Excel**. | Lit la structure du tableau, puis calcule avec des requêtes SQL en lecture seule au lieu d'estimer. Il indique ses hypothèses et vérifie que les totaux concordent. | Plusieurs étapes ; le calcul est effectué par une requête, pas par le modèle. | Un document CSV ou Excel dans une base de connaissances. | Fonctionne uniquement avec des fichiers CSV et Excel. Ne remplace pas le tableau de bord DocBits. |
| **Knowledge Graph Expert** | Des questions sur les **relations entre documents** : quels contrats une partie détient, qui est caution, quelles filiales sont concernées. | Recherche l'entité dans le graphe de connaissances, puis vérifie chaque nom, numéro et date dans les passages sources. Se rabat sur une recherche textuelle si le graphe ne donne rien. | Plusieurs étapes. | Une base de connaissances dotée d'un **graphe de connaissances**. | Aussi bon que le graphe. Sans graphe, il s'agit d'une recherche textuelle. Ne donne pas de conseil juridique. |

## Quel agent choisir ?

1. **S'agit-il d'une question sur une valeur, une clause ou une date dans vos documents ?** Utilisez **Quick Answer**.
2. **La réponse demande-t-elle plusieurs étapes, par exemple comparer deux versions ou suivre une référence ?** Utilisez **Smart Reasoning**, ou un assistant de votre modèle sectoriel.
3. **Les données sont-elles un tableau CSV ou Excel et avez-vous besoin de chiffres calculés ?** Utilisez **DocBits Data Analyst**.
4. **Votre base de connaissances possède-t-elle un Wiki et souhaitez-vous une vue d'ensemble ou un contexte relié ?** Utilisez **Wiki Questioner**.
5. **Demandez-vous comment des personnes, des entreprises et des contrats sont reliés entre documents, et la base de connaissances possède-t-elle un graphe de connaissances ?** Utilisez **Knowledge Graph Expert**.

En cas de doute, commencez avec **Quick Answer** ou avec l'assistant de votre modèle, et ouvrez la source.

## Assistants des modèles sectoriels

Les **Custom Agents** de la liste sont les assistants de vos modèles sectoriels (voir [Modèles sectoriels](industry-templates/README.md)). Ils sont prêts pour les documents d'un secteur : chacun a des instructions fixes et travaille avec les bases de connaissances de son modèle. Tous travaillent en plusieurs étapes et utilisent la recherche, la lecture de documents et la liste des documents ; certains peuvent aussi vous poser une question. <!-- docbits/templates/*/agents.yaml: 27 agents, all mode smart-reasoning, tools search_knowledge, read_document, list_documents, 17 with ask_user, 2 with query_knowledge_graph -->

Lorsque vous en choisissez un, ses bases de connaissances s'affichent sous forme de pastilles au-dessus du champ de saisie. Pour des questions sur les documents de votre secteur, choisissez l'assistant correspondant plutôt qu'un agent intégré.

## Choisir les bases de connaissances

Les agents intégrés sont configurés pour chercher dans toutes les bases de connaissances que vous avez le droit de lire. Les pastilles au-dessus du champ de saisie indiquent les bases de connaissances utilisées ; vous pouvez en retirer une avec son **×** pour restreindre la recherche. Moins de bases de connaissances, mais mieux adaptées, donnent des réponses plus précises.

## Wiki et graphe de connaissances : à quoi s'attendre

Les deux agents spécialisés ne sont utiles que sur des bases de connaissances disposant de l'index correspondant. Huit des neuf modèles sectoriels utilisent la recherche documentaire standard (« RAG Search ») et n'ont ni Wiki ni graphe de connaissances. Le modèle **Juridique et contrats** construit un graphe de connaissances dans sa base de connaissances **Contracts and amendments** (voir [Juridique et contrats](industry-templates/legal-and-contracts.md)). L'option Wiki et le paramètre du graphe de connaissances sont proposés dans les paramètres de la base de connaissances, et les deux agents apparaissent dans la liste des agents. Nous avons testé le Wiki et le graphe de connaissances sur des bases de connaissances de démonstration distinctes, pas de bout en bout sur les modèles sectoriels.
## Qu'est-ce qui est activé dans votre environnement ?

Dans Paramètres, Organisation, Fonctions, vous voyez l'état. Activé signifie que l'organisation autorise la fonction. Pour Désactivé, vérifiez les préconditions. Pas encore disponible signifie que vous ne pouvez pas activer cette fonction ici pour le moment.

Dans notre environnement de test, les modèles propres et les services MCP étaient activés. La recherche web, les sources de données externes, l'environnement de code et les canaux n'étaient pas encore disponibles. L'affichage d'un interrupteur ne prouve pas à lui seul une connexion utilisable.

[Administration](administration.md) · [Faire travailler plusieurs agents ensemble](multi-agent.md)

## Reconnaître un agent dans la liste

Fiez-vous au **nom** ; il est identique dans la liste et sous le champ de saisie. Les icônes n'aident que peu : Wiki Questioner, DocBits Data Analyst et Knowledge Graph Expert affichent un petit pictogramme (livres, graphique à barres, réseau). Quick Answer et Smart Reasoning affichent un symbole simple. Les agents personnalisés des modèles sectoriels affichent une tuile colorée avec la première lettre de leur nom.

Voir aussi : [Tâches et où les trouver](tasks-and-where-to-find-them.md#poser-une-question-et-ouvrir-la-source) et [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md).
