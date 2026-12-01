# Knowledge Assistant

Le Knowledge Assistant répond aux questions à partir de **vos propres documents**, directement dans le client DocBits. Chaque réponse indique le document dont elle est issue. Un clic ouvre ce document à côté de la réponse, à l'endroit où l'information a été trouvée. Vous n'avez pas à faire confiance aveuglément à la réponse : ouvrez la source et vérifiez-la.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Démonstration avec des données inventées · Anglais · 1:23 min · Full HD_

[Vidéo anglaise avec sous-titres](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Télécharger la vidéo anglaise](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/fr.mp4" %}

_Company Brain : des connaissances partagées à l'automatisation par les agents · Français · 2:35 min_

[Télécharger la vidéo Company Brain](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/fr.mp4)

<figure><img src="../../.gitbook/assets/ka-source-preview-fr.png" alt="Réponse française dans le chat avec la source ouverte à droite et l'indication Trouvé sur la page 1"><figcaption><p>Une réponse avec sa source : le document s'ouvre à côté du chat.</p></figcaption></figure>

{% hint style="info" %}
Tous les exemples de cette section utilisent des **données de démonstration inventées** : entreprises fictives, numéros de documents, montants et valeurs. Ils montrent uniquement le fonctionnement de l'assistant. Il ne s'agit ni de données clients ni d'une promesse de résultats avec vos documents.
{% endhint %}

## Ce que vous pouvez faire

* **Poser des questions en phrases complètes.** Par exemple : « Quel délai de paiement et quel préavis de résiliation s'appliquent au contrat de fourniture LV-2607-9239 ? » Vous obtenez la valeur et le document dont elle provient.
* **Travailler avec la version en vigueur.** Si un document existe en deux versions, l'assistant indique la valeur de la plus récente et précise quelle version elle remplace. Si deux documents se contredisent, il indique les deux valeurs avec leurs sources au lieu d'en choisir une.
* **Obtenir « absent des documents » plutôt qu'un chiffre inventé.** Si une information ne figure pas dans vos documents téléchargés, l'assistant le dit. Vous pouvez exploiter cette réponse : le document manque.
* **Lire des numérisations et des photos de documents.** Les PDF numérisés sont lus par reconnaissance de texte, puis deviennent consultables et interrogeables.
* **Poser des questions dans votre langue.** Lors de nos tests, la réponse suivait la langue de la question (allemand, anglais et français testés), même si le document était rédigé dans une autre langue.
* **Commencer avec un modèle sectoriel.** Un administrateur active un modèle pour huit secteurs et obtient des bases de connaissances et des assistants prêts à l'emploi. Voir [Modèles sectoriels](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/industry-templates).

## Fonctionnement en quatre étapes

1. **Un administrateur active le Knowledge Assistant** pour votre organisation et, si souhaité, un modèle sectoriel. Voir [Tâches et où les trouver](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/tasks-and-where-to-find-them#switch-on-the-knowledge-assistant-administrator).
2. **Vous téléchargez des documents** dans une base de connaissances (PDF, PDF numérisés, Word, Excel, Markdown, texte, photos).
3. **Vous posez une question dans le chat** et choisissez un agent. Voir [Choisir le bon agent](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/choose-the-right-agent).
4. **Vous ouvrez la source** sous la réponse et confirmez la valeur dans le document.

## Ce qu'il n'est pas

Le Knowledge Assistant est une **aide à la recherche avec sources**. Il ne remplace pas la vérification de l'original et ne décide pas à votre place.

* Il ne fournit **aucun conseil juridique** et ne prend aucune décision d'approbation, de paiement ou de conformité.
* Ce n'est **pas une archive**. Votre archive ou votre système de gestion documentaire reste l'emplacement des originaux.
* Il ne **remplace pas les rapports et tableaux de bord de DocBits**. Les totaux, listes et filtres portant sur de nombreux documents (« toutes les factures ouvertes supérieures à 10 000 EUR ») proviennent du tableau de bord DocBits et des champs extraits.
* Ce n'est **pas un système validé**. Dans les domaines réglementés, par exemple les sciences de la vie, utilisez-le uniquement comme aide à la consultation.

Lisez [Ce qu'il peut et ne peut pas faire](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/what-it-can-and-cannot-do) avant de vous y fier pour des décisions importantes.

## Dans cette section

| Page | Utilisation |
| --- | --- |
| [Tâches et où les trouver](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/tasks-and-where-to-find-them) | Trouver où cliquer pour chaque tâche : configuration, téléchargement, questions, vérification des sources et gestion des bases de connaissances |
| [Choisir le bon agent](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/choose-the-right-agent) | Comprendre les agents intégrés et choisir celui qui convient à votre question |
| [Vérifier les types de connexion](review-connection-types.md) | Approuver, modifier ou rejeter les types de connexion que l'assistant propose pour le graphe de connaissances, et annuler chaque décision |
| [Choisir d'où provient une connexion](set-connection-source.md) | N'autoriser un type de connexion ou un type d'élément que depuis certaines sources, par exemple les commandes uniquement depuis le tableau |
| [Faire expliquer les écarts d'unité de mesure dans le chat](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/uom-reconcile) | Demander pourquoi la quantité, l'unité ou le prix d'une facture diffèrent de la commande, de la réception et du connaissement, puis lire la réponse |
| [Faire expliquer les délais de traitement des factures dans le chat](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/invoice-processing-times) | Demander pourquoi une facture a été payée en retard et lire la réponse avec le nombre de jours par étape |
| [Configurer les délais de traitement des factures](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/invoice-processing-times-setup) | Administrateurs : activer la fonction par organisation et la vérifier |
| [Configurer le rapprochement des unités de mesure](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/uom-reconcile-setup) | Administrateurs : activer la fonction par organisation et vérifier les données de base et les tolérances |
| [Dépannage](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/troubleshooting) | Rechercher un symptôme et l'action qui permet de le résoudre |
| [Ce qu'il peut et ne peut pas faire](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/what-it-can-and-cannot-do) | Comprendre les limites et ce qui a été testé |
| [Modèles, limites et glossaire](models-limits-glossary.md) | Voir quels types de modèles sont utilisés, où le graphe de connaissances est conservé, ses limites et les termes employés |
| [Utiliser la recherche web dans l'assistant](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/web-search-use) | Utilisateurs : poser des questions nécessitant des informations publiques, consulter les sources et connaître les limites |
| [Activer et contrôler la recherche web](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/web-search-admin) | Administrateurs : activer la recherche web facultative, définir la confirmation et comprendre la protection des données et les limites |
| [Modèles sectoriels](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/industry-templates) | Voir ce que le modèle de votre secteur propose, avec des exemples de questions |

{% hint style="warning" %}
Les documents de démonstration avec lesquels nous avons effectué nos tests sont courts et propres. Seul un pilote avec vos propres documents permettra d'évaluer le fonctionnement de l'assistant avec vos documents, par exemple de longs contrats, de l'écriture manuscrite ou des copies de mauvaise qualité.
{% endhint %}
