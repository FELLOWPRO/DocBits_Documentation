# Tâches et où les trouver

Tout commence dans le client DocBits sous **Company Brain**. Les onglets en haut affichent **Chat**, **Knowledge Base**, **Agents**, **Automations**, **Toolbox**, **Shared Space** et **Settings**. Vous posez vos questions dans **Chat**, vous gérez les documents dans **Knowledge Base**, et un administrateur active les modèles sectoriels sous **Settings**. **Toolbox** et **Shared Space** ne sont pas traités dans cette documentation.

Les écrans suivent la langue de votre utilisateur DocBits. Nous avons vérifié l'anglais et l'allemand ; les noms ci-dessous sont les noms anglais, exactement tels qu'ils apparaissent à l'écran. Les noms des bases de connaissances et des agents d'un modèle sectoriel sont créés dans la langue de la personne qui active le modèle (allemand ou anglais) et restent ensuite dans cette langue. Dans l'interface française, les onglets s'appellent **Chat**, **Base de connaissances**, **Agents**, **Automatisations**, **Boîte à outils**, **Espace partagé** et **Paramètres**.

<figure><img src="../../.gitbook/assets/cb-chat-start-fr.png" alt="Menu Company Brain avec Chat, Base de connaissances, Agents, Automatisations, Boîte à outils, Espace partagé et Paramètres, et chat vide avec le champ de saisie et la sélection de l'agent Standard"><figcaption><p>Le menu Company Brain et un chat vide.</p></figcaption></figure>

Colonne État : **Disponible** fonctionne lors de nos tests. **Limité** fonctionne avec la limite indiquée. **Non disponible** est volontairement désactivé ou non proposé.

## Tâche et chemin de clic

| Tâche | Chemin de clic | Ce qui se passe | État |
| --- | --- | --- | --- |
| Activer Company Brain | Settings → Module → Document Integration → carte **Company Brain** (administrateur) | L'entrée **Company Brain** apparaît dans le menu de gauche. | Disponible |
| Activer la recherche web (facultatif) | Company Brain → Settings → **Organisation** → **Functions** → **Web search** (administrateur) | L'assistant peut chercher sur Internet public ; chaque texte de recherche nécessite par défaut votre confirmation. Voir [Activer et contrôler la recherche web](web-search-admin.md). | Limité : au mieux |
| Utiliser la recherche web dans une question | Company Brain → Chat → agent **Smart Reasoning** → poser une question qui nécessite des informations publiques | L'assistant propose un texte de recherche ; vous le confirmez avec **Send**, sauf si votre administrateur a désactivé la confirmation. Voir [Utiliser la recherche web dans l'assistant](web-search-use.md). | Limité : au mieux |
| Activer un modèle sectoriel | Company Brain → Settings → **Organisation** → **Industry templates** (administrateur) | Trois bases de connaissances et trois assistants sont créés. | Disponible |
| Activer le rapprochement des unités de mesure (facultatif) | Company Brain → Settings → **Organisation** → **Functions** → **Unit of measure reconcile** (administrateur) | L'assistant peut expliquer les écarts d'unité, de taille de conditionnement, de quantité et de prix d'une seule facture par rapport à la commande, à la réception de marchandises et au connaissement. Voir [Configurer le rapprochement des unités de mesure](uom-reconcile-setup.md). | Limité : une facture par question, lecture seule |
| Activer les délais de traitement des factures (facultatif) | Company Brain → Settings → **Organisation** → **Functions** → **Invoice processing times** (administrateur) | L'assistant peut expliquer étape par étape le délai de traitement d'une seule facture. Voir [Configurer les délais de traitement des factures](invoice-processing-times-setup.md). | Limité : une facture par question |
| Demander pourquoi une facture a été payée en retard | Company Brain → Chat → agent **Smart Reasoning** → poser la question avec le numéro de facture ou l'ID du document | Vous obtenez les jours par étape. Voir [Faire expliquer les délais de traitement des factures dans le chat](invoice-processing-times.md). | Limité : pas de montants, pas d'analyse sur de nombreuses factures |
| Demander pourquoi les quantités ou les unités d'une facture ne concordent pas | Company Brain → Chat → agent **Smart Reasoning** → poser la question avec le numéro de facture, le nom de fichier ou l'ID du document | Vous obtenez les documents par ligne, le facteur de conversion avec sa source et la tolérance. Voir [Faire expliquer les écarts d'unité de mesure dans le chat](uom-reconcile.md). | Limité : une facture par question, aucune modification des facteurs |
| Poser une question | Company Brain → Chat → choisir un agent sous le champ de saisie → saisir la question | Vous obtenez une réponse avec une référence de source. | Disponible |
| Ouvrir une source | Chat → cliquer sur la référence de la source sous la réponse | Le document s'ouvre à droite, à la page où la réponse a été trouvée. | Disponible ; limité pour Excel et les images |
| Démarrer une nouvelle conversation | **New chat** (le bouton **+** à côté de la liste des chats) | Une conversation vide, sans l'historique précédent. | Disponible |
| Créer une base de connaissances | Knowledge Base → **Create Knowledge Base** | Vous choisissez le type et l'indexation et saisissez un nom. | Disponible |
| Téléverser des documents | Knowledge Base → ouvrir une base de connaissances → **Add Document** → **Upload Document** | Les fichiers sont lus et rendus consultables. | Disponible ; photos non revérifiées |
| Téléverser un dossier entier | **Add Document** → **Upload Folder** | La structure des dossiers est conservée. | Limité : la structure a été testée, la boîte de dialogue de sélection non |
| Rédiger du texte directement | **Add Document** → **Online Edit** | Vous rédigez un document Markdown et le publiez avec **Publish**. | Disponible |
| Ajouter des documents depuis DocBits | Ouvrir une base de connaissances → **From DocBits** | Vous sélectionnez des documents DocBits et les ajoutez à la base de connaissances. | Limité : voir ci-dessous |
| Lire l'état du traitement | Base de connaissances → liste des documents, colonne **Status** | Completed, Failed ou May be stuck ; un clic sur le document affiche ses détails et son pipeline de traitement. | Disponible |
| Traiter à nouveau un document | Sélectionner un document → **Rebuild Document** | Le document est lu à nouveau. | Disponible |
| Dossiers et étiquettes | Base de connaissances → arborescence des dossiers à gauche ; **Add tags** dans la ligne du document | Les documents peuvent être triés et filtrés. | Disponible |
| Déplacer des documents entre dossiers | Sélectionner des documents → **Move to folder** | Le document change de dossier sans être relu. | Disponible |
| Télécharger plusieurs documents | Sélectionner des documents → **Download selected** | Vous obtenez un fichier ZIP avec les originaux. | Disponible |
| Modifier des sections de texte | Ouvrir un document → **View Chunks** → crayon sur la section | Le texte modifié est utilisé immédiatement pour les réponses. | Disponible |
| Gérer les métadonnées | Ouvrir un document → **Custom metadata** → crayon | Jusqu'à 20 champs personnalisés par document. | Disponible |
| Suivre les modifications | Base de connaissances → symbole d'engrenage → **Management & Audit** → **Activity** | Une liste des créations, téléversements et modifications avec l'heure et la personne. | Disponible |
| Afficher les images des documents | Base de connaissances → onglet **Gallery** | Affiche les images intégrées dans les documents. | Limité |
| Aperçu hebdomadaire | Company Brain → **Automations** | Un assistant compile un aperçu des documents arrivant à échéance. | Limité |
| Copier une base de connaissances | Fonction **Copy** de la base de connaissances | La copie est créée en arrière-plan, dossiers compris. | Limité : le chemin à l'écran n'a pas été vérifié séparément |
| Déplacer des documents entre bases de connaissances | – | Non proposé dans la sélection multiple. | Non disponible |
| Récupérer un document par adresse web | – | L'import par adresse web est désactivé. | Non disponible |

## Activer Company Brain (administrateur)

1. Ouvrez **Settings** → **Module** → **Document Integration**.
2. Trouvez la carte **Company Brain** et activez-la. La carte indique : « Chat with your documents. Answers cite their sources. Includes knowledge bases, agents and automations. » et « After you switch this on, Company Brain appears in the left menu. »

<figure><img src="../../.gitbook/assets/ka-module-card-en.png" alt="Settings, Module, Document Integration : la carte Company Brain avec sa description et un commutateur activé"><figcaption><p><em>Illustration · anglais</em> — La carte Company Brain sous Document Integration.</p></figcaption></figure>

{% hint style="info" %}
Si l'entrée **Company Brain** est absente du menu de gauche, le module n'est pas activé pour votre organisation. Demandez à votre administrateur.
{% endhint %}

## Activer un modèle sectoriel (administrateur)

Ouvrez **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Des modèles existent pour la construction, la chimie, l'électrique, le commerce, l'alimentation, les sciences de la vie, la construction mécanique, le juridique et les contrats, et le transport. Voir [Modèles sectoriels](industry-templates/README.md) pour ce que chacun fournit.

<figure><img src="../../.gitbook/assets/cb-templates-fr.png" alt="Company Brain Paramètres, section Modèles industriels : neuf cartes avec 3 agents et 3 bases de connaissances et un bouton Allumer"><figcaption><p>La section Modèles industriels avec les neuf modèles.</p></figcaption></figure>

1. Ouvrez la carte de votre secteur et activez-la. La carte affiche alors « On » et « 3 agents · 3 knowledge bases ».
2. Téléversez des documents dans les bases de connaissances.
3. Pour le désactiver, choisissez **Switch off**. Les assistants disparaissent ; les bases de connaissances et les documents restent. La réactivation ne crée aucun doublon.

Seuls les administrateurs voient l'onglet **Organisation** avec **Industry templates**. Les membres sans droits d'administrateur utilisent Chat et les assistants existants. **Settings** contient aussi les onglets **Assistant**, **Chat history**, **Memory** et **Models** ; ils ne sont pas traités ici.

## Poser une question et ouvrir la source

Ouvrez **Chat**. Sous le champ de saisie, le bouton affiche l'agent sélectionné ; **Quick Answer** est l'agent par défaut. Choisissez un agent sous **Custom Agents** pour utiliser un assistant d'un modèle sectoriel. Les bases de connaissances de cet assistant apparaissent alors sous forme de pastilles au-dessus du champ de saisie. Saisissez votre question et envoyez-la. [Choisir le bon agent](choose-the-right-agent.md) explique en quoi les agents intégrés diffèrent.

<figure><img src="../../.gitbook/assets/cb-agent-picker-fr.png" alt="La sélection de l'agent sous le champ de saisie du chat, avec le titre Agent sélectif et la liste des agents intégrés suivie des agents personnalisés"><figcaption><p>Choisir un agent : d'abord les agents intégrés, puis les agents personnalisés de vos modèles.</p></figcaption></figure>

Chaque réponse ayant un lieu d'origine affiche une référence de source sous le texte. Un clic ouvre l'aperçu à droite. Il montre le document, sa base de connaissances et la page où la réponse a été trouvée. Pour PDF, PDF numérisé, Word, Markdown et texte, l'endroit où la réponse a été trouvée était affiché lors de nos tests.

<figure><img src="../../.gitbook/assets/cb-chat-answer-fr.png" alt="Réponse du chat à une question sur un avenant avec la quantité supplémentaire et le prix unitaire, et une référence de source sous le texte"><figcaption><p>Une réponse avec sa référence de source.</p></figcaption></figure>

* **Excel :** le fichier s'ouvre, mais la ligne n'est pas mise en évidence. L'aperçu indique « Could not pinpoint the cited passage; the original is open ».
* **Images et photos :** l'aperçu montre l'image. Le texte qu'elle contient n'est pas confirmé (« exact text not confirmed »).
* Des références de source peuvent aussi apparaître à côté de « pas dans les documents ». Elles listent des documents que l'assistant a vérifiés ; elles ne sont pas la preuve d'une valeur.
* **Soyez précis**, par exemple en utilisant le numéro du document. Si vous demandez un numéro qui n'existe pas, l'assistant répond « pas dans les documents » au lieu de donner la valeur d'un numéro proche.

## Téléverser des documents et lire l'état

La base de connaissances affiche ses documents dans une liste avec nom, étiquettes et état. **Add Document** ouvre un menu avec **Upload Document**, **Upload Folder** et **Online Edit**.

<figure><img src="../../.gitbook/assets/cb-knowledge-bases-fr.png" alt="Liste des bases de connaissances avec une description et un nombre de documents sur chaque carte"><figcaption><p>Les bases de connaissances de votre organisation.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-add-document-menu-en.png" alt="Liste des documents d'une base de connaissances avec le menu Add Document ouvert montrant Upload Document, Upload Folder et Online Edit"><figcaption><p><em>Illustration · anglais</em> — Le menu Add Document.</p></figcaption></figure>

1. Knowledge Base → ouvrez une base de connaissances → **Add Document** → **Upload Document**.
2. Choisissez des fichiers. Sur la page de confirmation, vous pouvez définir des étiquettes et des options, par exemple si un résumé est créé. Choisissez ensuite **Upload and parse**.
3. Le panneau de téléversement affiche des compteurs (« Parsing 0 of 7 ») et des états intermédiaires (« Waiting to parse », « Generating summary... », « Searchable, still optimizing », « Done »). Vous pouvez quitter la page ; le traitement continue.

Remarques sur les fichiers :

* L'écran indique un maximum de **50 Mo par fichier** pour PDF, formats bureautiques, texte et Markdown. Nous n'avons pas testé de fichiers de cette taille.
* Lors de nos tests, PDF, PDF numérisé, Word, Excel, Markdown, texte et photos ont été lus. Les fichiers d'e-mail (.eml) et les fichiers XML sont refusés, de même que les fichiers vides.
* Téléverser à nouveau le même fichier est refusé ; le fichier existant reste inchangé.
* **Photos :** la lecture d'une photo en tant que texte a fonctionné lors de nos tests. Le téléversement d'une photo à l'écran était bloqué dans des versions de test antérieures tant que le traitement des images (« Multimodal ») n'était pas activé et qu'un modèle n'était pas choisi. Nous ne l'avons pas revérifié sur la version actuelle.

### État

| Affichage | Signification | Que faire |
| --- | --- | --- |
| Completed | Lu et consultable. | Rien. |
| Failed | Le traitement a échoué ; le message est affiché sur la carte. | Sélectionnez le document → **Rebuild Document**. S'il échoue de nouveau, voir [Dépannage](troubleshooting.md). |
| May be stuck | Aucune progression depuis un moment. | Ouvrez le pipeline de traitement, choisissez **Stop parsing**, puis **Rebuild Document**. Sans action, le document passe automatiquement à Failed au bout d'un moment. |

Cliquez sur un document pour voir ses détails : **Basic info**, **Custom metadata**, **Summary** et **File Content** avec **Preview** et **View Chunks**. Le symbole de pipeline en haut des détails ouvre le **Processing pipeline**. Il affiche la durée, les étapes principales et les étapes dans une chronologie : **Document parsing**, **Chunking**, **Vectorization**, **Multimodal recognition** et **Post-processing**. Le symbole d'information indique quelle configuration d'analyse l'exécution a utilisée, par exemple « Using knowledge base defaults ».

<figure><img src="../../.gitbook/assets/ka-processing-pipeline-en.png" alt="Pipeline de traitement d'un document avec l'état Done, la durée, les étapes principales, une chronologie des étapes et l'info-bulle Parse config for this run : Using knowledge base defaults"><figcaption><p><em>Illustration · anglais</em> — Le pipeline de traitement d'un document terminé.</p></figcaption></figure>

Lorsqu'un blocage est détecté, un avis apparaît : « No progress for N minutes; this may be stuck ». Lorsqu'un blocage se termine automatiquement, le message d'erreur indique « task stuck in processing… ». Utilisez **Rebuild Document** pour réessayer. Nous avons vu ces messages dans des versions de test antérieures.

## Ajouter des documents depuis DocBits

Utilisez **From DocBits** à côté de **Add Document** pour ajouter des documents que DocBits détient déjà, comme des factures, sans les téléverser à nouveau. Le panneau « Add documents from DocBits » liste vos documents DocBits avec un champ de recherche, un compteur (« 0 of 20 selected ») et le bouton **Add N documents**. En dessous, « Copies from DocBits in this knowledge base » liste ce que vous avez ajouté auparavant.

{% hint style="warning" %}
Toute personne qui peut ouvrir cette base de connaissances peut lire le contenu des documents que vous ajoutez, même si elle ne peut pas les ouvrir dans DocBits. N'ajoutez que des documents que tous les lecteurs de la base de connaissances ont le droit de voir.
{% endhint %}

État : nous avons vérifié le transfert de documents DocBits via l'interface pour développeurs (API) et vu le panneau de sélection à l'écran. Nous n'avons pas ajouté de documents par ce panneau lors de nos vérifications.

## Créer une base de connaissances

Knowledge Base → **Create Knowledge Base**. Vous choisissez :

* **Type de contenu :** Documents ou FAQ.
* **Indexation (Indexing Strategy) :** « RAG Search » pour la recherche dans les documents, « Wiki » pour des pages wiki reliées. Le graphe de connaissances est un paramètre distinct (**Knowledge Graph**).
* **Images :** **Image Processing** contrôle le traitement des images à l'intérieur des documents.

Pour ouvrir les paramètres d'une base de connaissances existante, utilisez le symbole d'engrenage à côté des onglets **Documents** et **Gallery**. Les paramètres sont regroupés en **Basic Information**, **Indexing & Parsing** (Parser Engine, Chunking Settings, Image Processing, Knowledge Graph, Advanced Settings), **Publishing** (Sharing) et **Management & Audit** (Activity).

Les modèles d'embedding, de synthèse et de traitement des images sont prédéfinis ; vous ne choisissez pas de modèle d'embedding. Vous pouvez modifier l'indexation tant que la base de connaissances est vide, mais pas ensuite (« The indexing strategy cannot be changed once the knowledge base contains content »).

{% hint style="warning" %}
**Enregistrement de la taille des sections :** lors de nos tests, l'enregistrement de la taille des sections (**Chunking Settings**) avec **Save and Close** n'a pas fonctionné de manière fiable : la modification n'a pas pris effet et des paramètres existants pouvaient être réinitialisés. Nous ne l'avons pas revérifié sur la version actuelle. Vérifiez les valeurs après l'enregistrement et ne les modifiez pas sans nécessité.
{% endhint %}

## Dossiers et étiquettes

* L'**arborescence des dossiers** se trouve à gauche dans la base de connaissances. Déplacez des documents avec **Move to folder** ; ils ne sont pas relus.
* Déplacer un dossier dans son propre sous-dossier est refusé. Nous avons testé le renommage, le déplacement et la fusion de dossiers via l'interface pour développeurs (API), pas séparément à l'écran.
* **Étiquettes :** utilisez **Add tags** dans la ligne du document, ou sélectionnez plusieurs documents et choisissez **Batch Tag**. Attention : **Batch Tag remplace les étiquettes existantes** des documents sélectionnés.
* Le filtrage par plusieurs étiquettes affiche les documents qui possèdent l'une quelconque des étiquettes (OU).
* Les étiquettes automatiques (Auto-Tag, au maximum 3 par document) sont facultatives, désactivées par défaut et n'affectent que les documents traités après leur activation.

## Sélectionner plusieurs documents

Sélectionnez des documents avec les cases à cocher. Une barre en bas indique combien sont sélectionnés et les actions **Download selected**, **Rebuild Document**, **Batch Tag**, **Move to folder** et **Delete selected**.

<figure><img src="../../.gitbook/assets/ka-multi-select-en.png" alt="Liste des documents avec deux documents sélectionnés et la barre d'actions avec Download selected, Rebuild Document, Batch Tag, Move to folder et Delete selected"><figcaption><p><em>Illustration · anglais</em> — La barre d'actions pour les documents sélectionnés.</p></figcaption></figure>

{% hint style="warning" %}
**Delete selected** supprime les documents sélectionnés. Vérifiez la sélection avant de confirmer.
{% endhint %}

## Modifier des sections de texte

Dans un document, **View Chunks** affiche les sections de texte. Chaque section possède un crayon, l'historique et un commutateur. Après l'enregistrement, la section est de nouveau indexée et les réponses utilisent le nouveau texte. Les versions antérieures restent dans l'historique et peuvent être restaurées. Si deux personnes modifient la même section en même temps, la seconde reçoit un message de conflit (« Chunk was modified by another user ») et doit recharger la page. Après une modification, vous pouvez régénérer le résumé du document ou le saisir à la main.

## Métadonnées

Chaque document peut avoir jusqu'à 20 champs personnalisés (affichés « 20/20 »). Un 21e champ est refusé.

## Copier, déplacer et télécharger

* **La copie d'une base de connaissances** s'exécute en arrière-plan et reprend les documents et les dossiers. La copie porte le même nom que l'original ; renommez-la pour pouvoir les distinguer.
* **Téléchargement en masse :** seuls les rôles avec droits de modification (Contributor et supérieurs) peuvent télécharger ; les Viewers ne le peuvent pas. Le fichier ZIP conserve les noms de fichiers d'origine.
* Nous n'avons pas testé le téléchargement de plus de 200 documents ni de très gros volumes.

## Wiki, graphe de connaissances et galerie

* **Gallery** (onglet à côté de **Documents**) : affiche les images **intégrées dans des documents** (par exemple dans un PDF ou Word), à condition que le traitement des images soit activé. Les photos téléversées seules n'y apparaissent pas ; elles sont lues par reconnaissance de texte et disponibles pour les questions. Les descriptions des images étaient vides lors de nos tests (« No caption »).
* **Wiki et graphe de connaissances :** l'agent **Knowledge Graph Expert** nomme les documents liés avec leurs sources, par exemple quels rapports renvoient à une lettre de voiture. Le modèle sectoriel Juridique et contrats construit un graphe pour sa base de connaissances **Contracts and amendments**. Voir [Graphe de connaissances](knowledge-graph.md).

## Aperçu hebdomadaire (Automations)

**Automations** liste une planification hebdomadaire par modèle sectoriel (« Every Mon at 07:00 »). Chaque planification démarre en **Paused**. L'assistant qui la sous-tend compile ce qui arrive à échéance d'après vos documents, avec le lieu d'origine et une remarque lorsqu'une date manque. Lors de nos tests, l'aperçu s'est exécuté avec succès sur démarrage manuel dans huit des neuf secteurs.

<figure><img src="../../.gitbook/assets/cb-automations-fr.png" alt="Liste Automatisations avec des planifications hebdomadaires, chacune Chaque lun. à 07:00 et marquée En pause"><figcaption><p>Les planifications hebdomadaires des modèles sectoriels, toutes en pause.</p></figcaption></figure>

Limites : le résultat apparaît dans l'historique de l'assistant ; il n'y a pas d'envoi par e-mail. Nous n'avons pas testé séparément le démarrage depuis l'écran **Automations**. Nous avons vérifié le résultat quant à son succès et à sa forme, pas chaque ligne quant à son exactitude.

## Rôles

* **Administrateur :** active et désactive le module et les modèles sectoriels.
* **Contributor (rôle par défaut des membres) :** téléverse, modifie et supprime ses propres bases de connaissances et en crée de nouvelles.
* **Viewer :** lit et pose des questions. Le téléversement, la modification, la suppression, la création et le téléchargement sont bloqués pour les Viewers et non proposés à l'écran.

Ces règles de rôles proviennent de nos tests sur une installation de test distincte ; nous ne les avons pas retestées sur l'environnement de développement actuel.

Voir aussi : [Dépannage](troubleshooting.md) et [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md).
