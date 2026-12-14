# Company Brain

[12 cas pratiques multi-agents](multi-agent-use-cases.md)

[Faire travailler plusieurs agents ensemble](multi-agent.md)

**Quand la collègue la plus expérimentée part**

Vendredi, la responsable du service part à la retraite. Lundi, un client demande quand il peut attendre une réponse concernant la « Bleue Sept ». La nouvelle collègue ne connaît ni le surnom ni la dérogation prévue au contrat de service.

[Parcours d'apprentissage · Transmettre le savoir](knowledge-transfer.md) · [Cabinet et examen des contrats](industry-templates/legal-and-contracts.md)

[Télécharger le pack d'exercice · douze PDF fictifs répartis dans quatre dossiers](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/fr/public_docs/.gitbook/assets/Company-Brain-12-fr.zip)

**Trouver la réponse. Mettre le savoir au travail.**

Company Brain est la partie de DocBits qui travaille avec vos propres documents : contrats, certificats, rapports, manuels, protocoles et numérisations. Vous posez vos questions en phrases complètes et obtenez la réponse avec le passage de l'original. Chaque réponse indique le document dont elle est issue, et un clic ouvre ce document à côté de la réponse. Vous n'avez pas à faire confiance aveuglément à la réponse : vous ouvrez la source et vous vérifiez.

Ensuite, le savoir se met au travail. Un agent prend en charge une question récurrente, une automatisation la livre chaque lundi, et le graphe de connaissances montre ce qui va ensemble d'un document à l'autre.

*Langue de la vidéo · anglais*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Démonstration avec des données inventées · Anglais · 1:23 min · Full HD_

[Vidéo anglaise avec sous-titres](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Télécharger la vidéo anglaise](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/fr.mp4" %}

_Company Brain : des connaissances partagées à l'automatisation par les agents · Français · 2:35 min_

[Télécharger la vidéo Company Brain](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/fr.mp4)

<figure><img src="../../.gitbook/assets/cb-chat-start-fr.png" alt="Company Brain avec les onglets Chat, Base de connaissances, Agents, Automatisations, Boîte à outils, Espace partagé et Paramètres, et un chat vide avec le champ de saisie"><figcaption><p>Company Brain dans le client DocBits : les onglets en haut, un chat vide en dessous.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-source-preview-fr.png" alt="Réponse française dans le chat avec la source ouverte à droite et l'indication Trouvé sur la page 1"><figcaption><p>Une réponse avec sa source : le document s'ouvre à côté du chat.</p></figcaption></figure>

{% hint style="info" %}
Tous les exemples de cette section utilisent des **données de démonstration inventées** : entreprises fictives, numéros de documents, montants et valeurs. Ils montrent uniquement le fonctionnement de l'assistant. Il ne s'agit ni de données clients ni d'une promesse de résultats avec vos documents.
{% endhint %}

## Les éléments de base

| Élément | Ce que c'est | Où le trouver |
| --- | --- | --- |
| **Base de connaissances** | Une étagère pour vos documents. DocBits les lit, y compris les numérisations et les photos, et les rend consultables. | Onglet **Base de connaissances**, voir [Configurer une base de connaissances](set-up-a-knowledge-base.md) |
| **Chat** | La conversation. Vous posez la question, l'agent cherche et montre la source de chaque réponse. | Onglet **Chat**, voir [Chat avec sources](chat-with-sources.md) |
| **Agent** | Un spécialiste doté d'instructions fixes et de bases de connaissances fixes. Des agents intégrés existent, et vous pouvez créer les vôtres, même à partir d'une phrase. | Onglet **Agents**, voir [Agents](agents.md) |
| **Automatisation** | Une tâche qui revient d'elle-même, par exemple un rapport chaque lundi à 07:00. | Onglet **Automatisations**, voir [Automatisations](automations.md) |
| **Approbation** | L'assistant demande avant de modifier quoi que ce soit. Vous choisissez jusqu'où il peut agir. | **Paramètres** → **Assistant**, voir [Approbations et niveaux d'accès](approvals.md) |
| **Graphe de connaissances** | Une carte des parties, des contrats et des dates qui vont ensemble d'un document à l'autre. Facultatif. | Onglet **Graph** d'une base de connaissances, voir [Graphe de connaissances](knowledge-graph.md) |
| **Modèle sectoriel** | Trois bases de connaissances et trois agents prêts à l'emploi pour votre secteur. Neuf secteurs sont disponibles. | **Paramètres** → **Organisation**, voir [Modèles sectoriels](industry-templates/README.md) |

## Ce que vous pouvez faire

* **Poser des questions en phrases complètes.** Par exemple : « Quel délai de paiement et quel préavis de résiliation s'appliquent au contrat de fourniture LV-2607-9239 ? » Vous obtenez la valeur et le document dont elle provient.
* **Travailler avec la version en vigueur.** Si un document existe en deux versions, l'assistant indique la valeur de la plus récente et précise quelle version elle remplace. Si deux documents se contredisent, il indique les deux valeurs avec leurs sources au lieu d'en choisir une.
* **Obtenir « absent des documents » plutôt qu'un chiffre inventé.** Si une information ne figure pas dans vos documents téléchargés, l'assistant le dit. Vous pouvez exploiter cette réponse : le document manque.
* **Lire des numérisations et des photos de documents.** Les PDF numérisés sont lus par reconnaissance de texte, puis deviennent consultables et interrogeables.
* **Poser des questions dans votre langue.** Lors de nos tests, la réponse suivait la langue de la question (allemand, anglais et français testés), même si le document était rédigé dans une autre langue.
* **Décrire un agent en une phrase.** Company Brain propose les bases de connaissances et les instructions. Voir [Agents](agents.md).
* **Faire tourner une question selon un calendrier.** Voir [Automatisations](automations.md).
* **Commencer avec un modèle sectoriel.** Un administrateur active un modèle pour l'un des neuf secteurs et obtient des bases de connaissances et des agents prêts à l'emploi. Voir [Modèles sectoriels](industry-templates/README.md).

## Fonctionnement en quatre étapes

1. **Un administrateur active Company Brain** pour votre organisation et, si souhaité, un modèle sectoriel. Voir [Administration](administration.md).
2. **Vous téléchargez des documents** dans une base de connaissances (PDF, PDF numérisés, Word, Excel, Markdown, texte, photos).
3. **Vous posez une question dans le chat** et choisissez un agent. Voir [Chat avec sources](chat-with-sources.md).
4. **Vous ouvrez la source** sous la réponse et confirmez la valeur dans le document.

Dès qu'une question mérite d'être répétée, créez un agent pour elle et une automatisation qui l'exécute selon un calendrier.

## Ce qu'il n'est pas

Company Brain est une **aide à la recherche avec sources**. Il ne remplace pas la vérification de l'original et ne décide pas à votre place.

* Il ne fournit **aucun conseil juridique** et ne prend aucune décision d'approbation, de paiement ou de conformité.
* Ce n'est **pas une archive**. Votre archive ou votre système de gestion documentaire reste l'emplacement des originaux.
* Il ne **remplace pas les rapports et tableaux de bord de DocBits**. Les totaux, listes et filtres portant sur de nombreux documents (« toutes les factures ouvertes supérieures à 10 000 EUR ») proviennent du tableau de bord DocBits et des champs extraits.
* Ce n'est **pas un système validé**. Dans les domaines réglementés, par exemple les sciences de la vie, utilisez-le uniquement comme aide à la consultation.

Lisez [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md) avant de vous y fier pour des décisions importantes.

## Dans cette section

| Page | Utilisation |
| --- | --- |
| [Qu'est-ce que la base de connaissances DocBits ?](what-is-the-knowledge-base.md) | Comprendre la base de connaissances comme une étagère pour vos documents |
| [Configurer une base de connaissances](set-up-a-knowledge-base.md) | Choisir le type, l'indexation, la description et le type de document lors de la création d'une base de connaissances |
| [Chat avec sources](chat-with-sources.md) | Poser une question, choisir un agent, ouvrir la source et lire ce que montre chaque réponse |
| [Agents](agents.md) | Choisir un agent intégré, décrire un nouvel agent en une phrase ou faire partager une tâche par plusieurs agents |
| [Automatisations](automations.md) | Exécuter une question selon un calendrier et lire le résultat |
| [Approbations et niveaux d'accès](approvals.md) | Décider jusqu'où l'assistant peut agir et approuver ou rejeter ses modifications |
| [Graphe de connaissances](knowledge-graph.md) | Activer la carte des parties, des contrats et des dates, et poser des questions à travers les documents |
| [Modèles sectoriels](industry-templates/README.md) | Voir ce que le modèle de votre secteur propose, avec des exemples de questions |
| [Crédits et facturation](credits-and-billing.md) | Voir comment l'import de documents utilise des crédits |
| [Administration](administration.md) | Administrateurs : activer Company Brain, les modèles, les fonctions et les sous-organisations |
| [Tâches et où les trouver](tasks-and-where-to-find-them.md) | Trouver où cliquer pour chaque tâche |
| [Choisir le bon agent](choose-the-right-agent.md) | Comprendre les agents intégrés et choisir celui qui convient à votre question |
| [Vérifier les types de connexion](review-connection-types.md) | Approuver, modifier ou rejeter les types de connexion que l'assistant propose pour le graphe de connaissances, et annuler chaque décision |
| [Choisir d'où provient une connexion](set-connection-source.md) | N'autoriser un type de connexion ou un type d'élément que depuis certaines sources |
| [Faire expliquer les écarts d'unité de mesure dans le chat](uom-reconcile.md) | Demander pourquoi la quantité, l'unité ou le prix d'une facture diffèrent de la commande, de la réception et du connaissement |
| [Faire expliquer les délais de traitement des factures dans le chat](invoice-processing-times.md) | Demander pourquoi une facture a été payée en retard et lire la réponse avec le nombre de jours par étape |
| [Configurer les délais de traitement des factures](invoice-processing-times-setup.md) | Administrateurs : activer la fonction par organisation et la vérifier |
| [Configurer le rapprochement des unités de mesure](uom-reconcile-setup.md) | Administrateurs : activer la fonction par organisation et vérifier les données de base et les tolérances |
| [Bases de connaissances : ce qui est lu et comment poser une question](knowledge-bases-and-search.md) | Savoir ce que DocBits lit dans un document et comment demander un chiffre exact |
| [Dépannage](troubleshooting.md) | Rechercher un symptôme et l'action qui permet de le résoudre |
| [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md) | Comprendre les limites et ce qui a été testé |
| [Modèles, limites et glossaire](models-limits-glossary.md) | Voir quels types de modèles sont utilisés, où le graphe de connaissances est conservé, ses limites et les termes employés |
| [Utiliser la recherche web dans l'assistant](web-search-use.md) | Utilisateurs : poser des questions nécessitant des informations publiques et connaître les limites |
| [Activer et contrôler la recherche web](web-search-admin.md) | Administrateurs : activer la recherche web facultative et comprendre la protection des données et les limites |

{% hint style="warning" %}
Les documents de démonstration avec lesquels nous avons effectué nos tests sont courts et propres. Seul un pilote avec vos propres documents permettra d'évaluer le fonctionnement de l'assistant avec vos documents, par exemple de longs contrats, de l'écriture manuscrite ou des copies de mauvaise qualité.
{% endhint %}
