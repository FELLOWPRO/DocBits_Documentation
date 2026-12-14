# Administration

Dans Paramètres, Organisation, Fonctions, vous voyez l'état de chaque fonction. **Activé :** l'organisation autorise la fonction. **Désactivé :** la fonction est proposée, mais désactivée ; vérifiez les préconditions, puis un administrateur peut l'activer. **Pas encore disponible :** la fonction n'est pas proposée dans votre environnement pour le moment et ne peut pas être activée. [Faire travailler plusieurs agents ensemble](multi-agent.md)

Cette page s'adresse aux administrateurs. Elle liste tout ce que vous configurez pour Company Brain et où le trouver. Les membres sans droits d'administrateur utilisent Chat, les bases de connaissances et les agents que vous mettez à leur disposition.

## Activer Company Brain

1. Ouvrez **Settings** → **Module** → **Document Integration**.
2. Trouvez la carte **Company Brain** et activez-la.

L'entrée **Company Brain** apparaît alors dans le menu de gauche. La carte indique aussi où se trouvent les fonctions : « The functions of Company Brain (web search, skills, memory, knowledge graph and more) are set in the Company Brain settings, under Functions. » Un bouton ouvre ces paramètres.

## L'onglet Organisation

Tout le reste, ce que vous définissez pour l'ensemble de l'organisation, se trouve sous **Company Brain** → **Paramètres** → **Organisation**. Seuls les administrateurs voient cet onglet. À côté, **My settings** contient vos paramètres personnels. Voir [Approbations et niveaux d'accès](approvals.md).

L'onglet comporte trois parties : **Model Settings**, **Modèles industriels** et **Functions**.

### Model Settings

La liste affiche les modèles de votre organisation par type : **Chat**, **Embedding**, **ReRank** et **Vision**. Les modèles standard de DocBits sont **DocBits Fast**, **DocBits Vision**, **DocBits Embedding** et **DocBits Reranker**. Vous pouvez ajouter votre propre modèle avec **Add Model**. Un modèle propre vaut pour toute l'organisation, sous-organisations comprises. Chaque membre peut l'utiliser, et personne ne peut lire la clé. Les questions et le contenu des documents sont transmis au fournisseur de ce modèle.

### Modèles industriels

Neuf cartes, une par secteur. **Allumer** crée trois bases de connaissances et trois agents pour toute votre organisation. Désactiver le modèle supprime de nouveau les agents. Les bases de connaissances et les documents restent. Voir [Modèles sectoriels](industry-templates/README.md).

<figure><img src="../../.gitbook/assets/cb-templates-fr.png" alt="Section Modèles industriels avec les cartes Construction, Produits chimiques, Électrique, Commerce, Nourriture, sciences de la vie, Génie mécanique, Legal and contracts et Transport, chacune avec la mention agents 3 et Bases de connaissances 3 et un bouton Allumer"><figcaption><p>Les neuf modèles sectoriels. Les cartes des modèles désactivés proposent Allumer.</p></figcaption></figure>

### Functions

Certaines fonctions envoient des données hors de DocBits ou s'exécutent en dehors de votre organisation. Chacune est désactivée jusqu'à ce que vous l'activiez, et le paramètre vaut pour toute l'organisation, sous-organisations comprises. Les fonctions se règlent uniquement ici, pas dans les paramètres du module.

<figure><img src="../../.gitbook/assets/cb-functions-fr.png" alt="Section Functions avec les commutateurs Web search, Web search without confirmation, Import from web addresses, Data sources, Code sandbox et Skills"><figcaption><p>Les fonctions de Company Brain. Chaque commutateur vaut pour toute l'organisation.</p></figcaption></figure>

| Fonction | Ce qu'elle fait |
| --- | --- |
| **Recherche Web** (Web search) | L'assistant peut chercher sur Internet. Les requêtes de recherche quittent DocBits. Voir [Activer et contrôler la recherche web](web-search-admin.md). |
| **Recherche Web sans confirmation** (Web search without confirmation) | Un texte de recherche qui provient de la question elle-même est envoyé sans demander. Nécessite que la recherche web soit activée. |
| **Import depuis des adresses web** (Import from web addresses) | Des pages issues d'adresses web peuvent être ajoutées aux bases de connaissances. DocBits récupère ces adresses sur Internet. |
| **Sources de données** (Data sources) | Connecter des services externes comme source de documents. Des données sont échangées avec ces services. |
| **Bac à sable de code** (Code sandbox) | L'assistant exécute du code de programme dans un environnement isolé et peut créer des fichiers avec. |
| **Compétences** (Skills) | Installer et exécuter des capacités supplémentaires pour l'assistant. Elles proviennent de sources externes. Nécessite le bac à sable de code. |
| **Navigateur local** (Local browser) | L'assistant peut piloter un navigateur sur un ordinateur connecté et y ouvrir des pages web. |
| **Mémoire** (Memory) | L'assistant retient des détails sur les personnes d'une conversation à l'autre et les enregistre. |
| **Saisie vocale** (Voice input) | La saisie vocale est envoyée à un service vocal et convertie en texte. |
| **Modèles personnalisés** (Own models) | Utiliser vos propres modèles d'IA avec votre propre clé. |
| **Canaux** (Channels) | Rendre l'assistant accessible de l'extérieur, par exemple via des services de messagerie. |
| **Services MCP** (MCP services) | Services d'outils externes que l'assistant peut appeler. Les questions et les données sont envoyées à ces services. |
| **Images et documents avec des images** (Images and documents with pictures) | Les images des questions et des documents sont envoyées au service d'IA de la plateforme pour être décrites. Les photos peuvent montrer des personnes. |
| **Graphe de connaissances** (Knowledge graph) | Les entités et les relations sont extraites des documents avec le modèle d'IA et enregistrées avec la base de connaissances. Nécessaire pour les parties au contrat et les questions sur le graphe. Voir [Graphe de connaissances](knowledge-graph.md). |
| **Import automatique des documents DocBits** (Automatic import of DocBits documents) | Les documents des types choisis sont copiés dans une base de connaissances lorsqu'ils atteignent l'état choisi. Supprimer un document dans DocBits supprime la copie. |
| **Invoice processing times** | L'assistant peut rechercher où sont passés les jours d'une facture. Voir [Configurer les délais de traitement des factures](invoice-processing-times-setup.md). |
| **Unit of measure reconciliation** | L'assistant compare ligne par ligne la facture, la commande, la réception de marchandises et le connaissement. Lecture seule. Voir [Configurer le rapprochement des unités de mesure](uom-reconcile-setup.md). |
| **Supply chain investigations** | Cinq outils d'investigation pour les modifications de commande, la réception de marchandises, les échéances, le rapprochement et la qualité des fournisseurs. Investigation uniquement, aucune comptabilisation. |

Certains commutateurs affichent **Pas encore disponible.** dans votre environnement. Cette fonction n'y est alors pas proposée. Les modèles que vous avez ajoutés ne sont utilisables que tant que **Modèles personnalisés** (Own models) est sur **Activé**. Nous ne promettons ni la recherche Web, ni les canaux, ni le bac à sable de code, ni les sources de données, ni un canal ou connecteur précis pour votre environnement ; l'écran Fonctions montre ce que votre organisation peut utiliser. Dans notre environnement de développement, **Modèles personnalisés** affichait lors du dernier contrôle **Activé**, tandis que **Recherche Web** (Web search), **Canaux** (Channels), **Bac à sable de code** (Code sandbox) et **Sources de données** (Data sources) affichaient **Pas encore disponible.**

<!-- Beleg: Oberfläche dev (Company Brain, Settings, Organisation, Functions), Stand 14.12.2026 (Ticket CORE-7990). Eigene Modelle An; Websuche, Kanäle, Code-Umgebung und Datenquellen Noch nicht verfügbar. Nicht als Zusage für andere Umgebungen formuliert. -->

## Sous-organisations

Une base de connaissances appartient à une sous-organisation. Cela sépare les documents et les réponses entre les unités d'une même organisation.

* Dans l'organisation parente, vous pouvez lire et attribuer, mais rien ne peut être créé ni téléversé. Créez les bases de connaissances et téléversez les documents dans une sous-organisation.
* Les bases de connaissances sans sous-organisation sont marquées **Organisation-wide** et sont en lecture seule dans la vue de la sous-organisation. La bannière « organisation-wide knowledge bases without a sub-organisation, read-only in this view » propose le bouton **Assign**. Une carte propose **Assign to sub-organisation**.
* Les agents et les automatisations suivent la même attribution. Un membre voit les bases de connaissances, les agents et les automatisations de la sous-organisation dans laquelle il travaille.
* Les fonctions et les modèles s'appliquent à toute l'organisation, y compris chaque sous-organisation.

## Rôles

* **Administrateur :** active et désactive le module, les modèles sectoriels et les fonctions, et définit le plafond du niveau d'accès.
* **Contributor (rôle par défaut des membres) :** téléverse, modifie et supprime ses propres bases de connaissances et en crée de nouvelles.
* **Viewer :** lit et pose des questions. Le téléversement, la modification, la suppression, la création et le téléchargement sont bloqués.

## Liste de contrôle pour démarrer

1. Activez **Company Brain** sous **Settings** → **Module** → **Document Integration**.
2. Ouvrez **Company Brain** → **Paramètres** → **Organisation** et activez le modèle de votre secteur.
3. Décidez quelles fonctions vous nécessitez. Laissez les autres désactivées.
4. Vérifiez le **Niveau d'accès le plus élevé** sous **Paramètres** → **Assistant**.
5. Créez ou choisissez une sous-organisation et téléversez les premiers documents.
6. Posez trois questions dont vous connaissez les réponses, et une sur un sujet qui ne figure pas dans les documents.
