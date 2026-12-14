# Agents

[12 cas pratiques multi-agents](multi-agent-use-cases.md)

[Faire travailler plusieurs agents ensemble](multi-agent.md)

Un agent est un spécialiste doté d'instructions fixes et de bases de connaissances fixes. Vous le choisissez dans **Chat**, et le même agent peut s'exécuter dans une automatisation. Company Brain fournit des agents intégrés, les modèles sectoriels en ajoutent trois chacun, et vous pouvez créer les vôtres.

## La liste des agents

Ouvrez **Company Brain** → **Agents**. Les onglets **Tous**, **Étoile**, **Récent** et **Espace de travail** filtrent la liste. Les cartes sont regroupées :

* **Intégré :** les agents fournis avec Company Brain : **Standard**, **Thorough**, **Wiki Questioner** et **DocBits Data Analyst**. [Choisir le bon agent](choose-the-right-agent.md) explique en quoi ils diffèrent.
* **Créé par moi :** vos propres agents.
* **Espace de travail · Autres membres :** les agents de vos collègues et ceux des modèles sectoriels.

<figure><img src="../../.gitbook/assets/cb-agents-fr.png" alt="Onglet Agents avec les boutons Créer un agent et Créer avec assistant, les filtres Tous, Étoile, Récent et Espace de travail, et les cartes des agents intégrés"><figcaption><p>La liste des agents avec les agents intégrés.</p></figcaption></figure>

Chaque carte affiche le nom, une courte description, qui peut utiliser l'agent (par exemple **Organisation-wide**) et des icônes indiquant ce qu'il peut utiliser, comme les bases de connaissances.

## Décrire un agent en une phrase

1. Choisissez **Créer avec assistant**.
2. Écrivez à qui l'agent s'adresse et ce qu'il doit faire. Le champ accepte jusqu'à 2000 caractères. L'indication à l'écran donne un exemple : un agent d'assistance qui répond aux questions sur les produits en utilisant notre base de connaissances, cite ses sources et reconnaît les informations manquantes.
3. Choisissez **Poursuivre avec l'assistant**. L'assistant choisit les ressources et crée l'agent. Choisissez **Configurer manuellement** pour tout renseigner vous-même.

<figure><img src="../../.gitbook/assets/cb-agent-describe-fr.png" alt="Boîte de dialogue Décrivez votre agent avec le champ Description de la tâche et les boutons Configurer manuellement et Poursuivre avec l'assistant"><figcaption><p>La boîte de dialogue « Décrivez votre agent ».</p></figcaption></figure>

Vérifiez le résultat avant de vous y fier. Ouvrez le nouvel agent et regardez les bases de connaissances et les instructions choisies par l'assistant. Modifiez ce qui ne convient pas.

## Créer un agent à la main

Choisissez **Créer un agent**. L'éditeur comporte ces sections :

| Section | Ce que vous définissez |
| --- | --- |
| **Basic Info** | **Running Mode** (**Standard** ou **Thorough**), **Agent Type** (un préréglage qui renseigne les instructions, la liste des outils et les bases de connaissances recommandées), **Name**, **Description** et **Long-term Memory**. |
| **Prompts** | Les instructions de l'agent. |
| **Conversation** | La manière dont l'agent mène une conversation. |
| **Question suggestions** | Des questions suggérées au début d'un chat. |
| **Knowledge Base** | Les bases de connaissances dans lesquelles l'agent lit. |
| **Tools** | Les outils que l'agent peut utiliser. |

Rédigez les instructions de sorte que l'agent indique la source de chaque valeur et réponde « pas dans les documents » lorsqu'une valeur manque. Les agents des modèles sectoriels suivent ces règles et peuvent servir de modèle.

## Faire partager une tâche par plusieurs agents

Vous pouvez nommer plusieurs agents et leurs missions dans une même tâche. L'assistant DocBits confie chaque partie à l'agent désigné, et les agents travaillent avec leurs propres modèles et leurs propres bases de connaissances. Par exemple : « Demande à l'agent Clause lookup le délai de préavis du contrat X et à l'agent Contract parties toutes les parties du contrat. Résume ensuite les deux dans une seule réponse avec les sources. »

Cela fonctionne dans un chat et dans une automatisation. Dans une automatisation, vous ne pouvez pas choisir un agent dans un champ. Vous nommez les agents dans le texte de la tâche. Voir [Automatisations](automations.md).

<!-- Belegstand: Delegation an benannte Agenten ist im Code und in den Oberflächentexten belegt (agent.ts: "To delegate work, name the agents and their assignments in the task", "Delegated agents use their own models", "Delegated task"). Ein Lauf mit zusammengeführter Antwort ist im Browser noch nicht abgenommen (Gate G3 der Video-Skripte). Vor dem Veröffentlichen von Beispielantworten prüfen. -->

## Qui peut utiliser un agent

Avec **Organisation-wide**, un agent est visible par tous les membres de l'organisation. Dans une sous-organisation, vous voyez les agents de cette sous-organisation. Voir [Administration](administration.md#sous-organisations).

## Conseils

* Donnez à l'agent un nom clair et une description qui précise pour quels documents il est conçu. Vos collègues choisissent d'après la description.
* Un agent, une tâche. Créez un second agent plutôt que d'ajouter une deuxième tâche au premier.
* Commencez avec **Standard**. Passez à **Thorough** lorsque les réponses exigent des comparaisons entre documents.
