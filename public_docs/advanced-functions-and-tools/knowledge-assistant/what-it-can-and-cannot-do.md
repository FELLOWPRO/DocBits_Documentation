# Ce qu'il peut et ne peut pas faire

Company Brain est une **aide à la recherche avec sources**. Il trouve ce qui figure dans vos documents et montre où. Il ne remplace ni la vérification à la source, ni une décision professionnelle, juridique ou d'assurance qualité. Pour la chimie, les sciences de la vie et les marchandises dangereuses en particulier : **ouvrez la source et lisez vous-même le passage avant chaque décision.**

Nos tests ont utilisé des documents de démonstration inventés, courts et propres (30 par secteur dans huit secteurs ; dix contrats de test pour Juridique et contrats). La plupart ont été exécutés sur une installation de test distincte en novembre 2026. Sur l'environnement de développement actuel, nous avons en outre vérifié les écrans, un exemple de question avec son aperçu de source, les modèles sectoriels et la liste des documents. La suppression de documents, les rôles, la séparation des organisations et le traitement des téléversements n'y ont pas été testés à nouveau. Seul un pilote avec vos propres documents peut montrer dans quelle mesure l'assistant fonctionne avec vos documents.

Libellés utilisés ci-dessous :

* **Prouvé en test :** observé ainsi lors de nos tests (novembre 2026).
* **Limite connue :** s'applique aujourd'hui ; nous l'indiquons explicitement.

## Réponses

| Affirmation | Libellé |
| --- | --- |
| Les réponses proviennent de vos documents téléversés et nomment le document. Un clic ouvre l'endroit où la réponse a été trouvée. Lors des tests, l'assistant a nommé la source pour les questions auxquelles il était possible de répondre, avec deux exceptions isolées qui ne se sont pas reproduites. | Prouvé en test |
| Sur environ 650 questions de test, 654 sur 656 ont reçu une réponse correcte via l'interface de programmation et 143 sur 144 dans le navigateur. Les échecs étaient un numéro de page décalé de un, une réponse sans référence de source et une question de différence mal traitée. Il s'agit d'un résultat obtenu avec des documents de démonstration courts, pas d'une promesse pour vos documents. | Prouvé en test |
| Un modèle de langage peut se tromper. Pour les chiffres qui touchent à l'argent, à la sécurité ou aux délais, ouvrez la source. | Limite connue |
| Si un détail manque, l'assistant répond « pas dans les documents » (88 sur 88 questions de test de ce type, sans valeur inventée). Cela signifie : pas dans les documents téléversés, et non : n'existe pas. Des références de source peuvent apparaître dans ce cas ; ce sont des documents qui ont été vérifiés, pas une preuve. | Prouvé en test |
| En cas de contradiction entre deux versions, l'assistant nomme la plus récente et renvoie à la plus ancienne ; pour deux valeurs différentes, il nomme les deux avec leurs sources. | Prouvé en test |
| Questions de validité : si un document expiré porte lui-même la mention « valid », la réponse reste parfois hésitante. Avec l'ajout « Répondez par oui ou non et indiquez la date de fin de validité. », elle était claire dans les cas que nous avons contrôlés. | Prouvé en test |
| Les questions de calcul portant sur plusieurs documents (différence de deux valeurs) ont reçu une réponse correcte lors du test. Une question de différence portant sur un numéro de section, qui n'est pas une quantité, n'a pas reçu de réponse correcte. | Prouvé en test |
| Les totaux, listes et filtres portant sur de nombreux documents (« toutes les factures ouvertes supérieures à 10 000 EUR ») proviennent du tableau de bord DocBits et des champs extraits, pas de Company Brain. | Limite connue |
| Company Brain ne prend aucune décision et ne donne aucun conseil juridique. L'approbation, le paiement et l'évaluation restent du ressort de vos spécialistes. Ce n'est pas une archive ; les originaux restent dans votre archive ou votre système de gestion documentaire. | Limite connue |
| Company Brain n'est pas un système validé. Pour des usages GxP, par exemple dans les sciences de la vie, utilisez-le uniquement comme aide à la recherche, pas comme base validée pour des décisions. | Limite connue |

## Documents et formats

| Affirmation | Libellé |
| --- | --- |
| PDF, PDF numérisés, Word, Excel, Markdown, texte et photos (en tant que texte) ont été lus et ont reçu une réponse avec source. L'aperçu de la source fonctionne pour ces formats ; pour Excel, la ligne n'est pas mise en évidence, pour les images, le texte n'est pas confirmé. | Prouvé en test |
| Les fichiers d'e-mail (.eml) et les fichiers XML sont refusés au téléversement. L'import par adresse web est désactivé. | Limite connue |
| Le temps de traitement était de 8 à 23 secondes par document pour les petits fichiers (2 à 137 Ko). Nous n'avons pas mesuré les temps pour les gros fichiers. | Prouvé en test |
| L'écran indique un maximum de 50 Mo par fichier. Nous n'avons pas testé de fichiers de cette taille, ni de nombreux gros fichiers à la fois. | Limite connue |
| Volume : nous avons testé avec 30 documents par jeu de bases de connaissances. Nous n'avons pas testé de bases de connaissances comportant des centaines ou des milliers de documents. | Limite connue |
| Les longs contrats riches en clauses, la correspondance, l'écriture manuscrite, les tampons et les copies de mauvaise qualité n'ont pas été testés ; vérifiez ici par rapport à la source. | Limite connue |
| La description courte automatique des documents Excel et CSV échoue parfois. Le contenu est tout de même lu et permet de répondre à des questions. | Limite connue |

## Tableaux PDF

| Affirmation | Libellé |
| --- | --- |
| Les tableaux des PDF sont lus **ligne par ligne**. Lors de nos tests, les questions sur une entrée isolée, sur la valeur la plus haute et la plus basse et sur le nombre de lignes d'un tableau récapitulatif étaient correctes. Les cellules fusionnées, plusieurs tableaux sur une page et les tableaux répartis sur plusieurs pages n'ont pas été testés ; vérifiez-y les valeurs dans l'aperçu. | Limite connue |

## Numérisations

| Affirmation | Libellé |
| --- | --- |
| Les PDF numérisés sont lus par reconnaissance de texte et sont ensuite consultables. Cela s'applique aux numérisations imprimées, propres et pleine page. | Prouvé en test |
| Sans reconnaissance de texte joignable, une numérisation reste sans texte ; le document se termine alors par un message d'erreur au lieu de rester bloqué. Une image qui ne couvre qu'une partie de la page n'est pas traitée comme une numérisation. | Prouvé en test |
| Veuillez vérifier l'écriture manuscrite, les tampons et les copies de mauvaise qualité par rapport à la source. | Limite connue |

## Numéros de page

| Affirmation | Libellé |
| --- | --- |
| Pour les longs documents (environ 30 pages), le numéro de page était correct pour les dix questions lors de la seconde exécution ; lors de la première, un numéro était décalé d'une page. Un numéro de page n'est pas garanti : confirmez la page dans l'aperçu. | Limite connue |

## Images et galerie

| Affirmation | Libellé |
| --- | --- |
| La galerie n'affiche que les images **intégrées dans des documents** (par exemple dans un PDF ou un document Word), et uniquement si le traitement des images est activé. Les photos et numérisations téléversées seules n'y apparaissent pas. | Limite connue |
| Les descriptions des images de la galerie sont actuellement vides (« No caption ») ; la recherche de texte de description dans la galerie ne renvoie rien. | Limite connue |
| Les photos téléversées seules sont lues par reconnaissance de texte. Les questions sur le texte écrit dans la photo ont reçu une réponse correcte dans 24 exécutions sur 24. L'assistant n'évalue pas le contenu des images (par exemple « La palette est-elle endommagée ? »). | Prouvé en test |
| Dans des versions de test antérieures, le téléversement d'une photo à l'écran était bloqué tant que le traitement des images n'était pas activé. Nous ne l'avons pas revérifié sur la version actuelle. Les photos peuvent être lues comme du texte. | Limite connue |

## Organisations, autorisations et données

| Affirmation | Libellé |
| --- | --- |
| Chaque organisation dispose de son propre espace. Une seconde organisation n'a obtenu aucun accès à la base de connaissances, aux documents, au téléchargement et aux assistants de la première. | Prouvé en test |
| Rôles : une personne qui n'a le droit que de lire (Viewer) ne peut ni téléverser, ni modifier, ni supprimer, ni télécharger. Les membres ont par défaut les droits Contributor. | Prouvé en test |
| Les documents supprimés n'apparaissent plus dans les réponses ; l'espace de stockage est libéré. | Prouvé en test |
| **Les sous-organisations sont séparées.** Une base de connaissances appartient aux sous-organisations qui y ont accès, et chaque document appartient à exactement une sous-organisation. Un utilisateur qui travaille dans une sous-organisation voit les données de cette sous-organisation et les données valables pour toute l'organisation, pas celles d'une autre sous-organisation ; chaque sous-organisation ne lit et ne modifie que ses propres documents. La vue **CROSS** affiche toutes les sous-organisations. Elle est en lecture seule et les chats restent privés ; pour créer une base de connaissances ou téléverser des documents, vous choisissez d'abord une sous-organisation. Cela découle du programme et de ses contrôles d'isolation automatisés. Nous ne l'avons pas testé de bout en bout sur un environnement réel ; vérifiez-le donc lors d'un pilote avant d'enregistrer des documents confidentiels. | Limite connue |
| Il existe un quota de stockage par organisation ; lorsqu'il est dépassé, le téléversement est refusé. | Prouvé en test |

Les questions sur le lieu de traitement, le modèle de langage utilisé et les contrats de sous-traitance de données sont traitées pour votre environnement, de façon contraignante, dans votre offre. Cette documentation n'en dit rien.

## Langue

| Affirmation | Libellé |
| --- | --- |
| L'allemand, l'anglais et le français ont été testés. Dans tous les tests, la langue de la réponse suivait celle de la question, même lorsque le document était rédigé dans une autre langue. Ce n'est **pas garanti** ; indiquez si nécessaire la langue souhaitée dans la question. Nous n'avons pas testé d'autres langues. | Prouvé en test |
| Les écrans suivent la langue de votre utilisateur DocBits. Nous avons vérifié l'anglais et l'allemand. Dans des versions de test antérieures, certains messages apparaissaient en chinois. | Limite connue |

## Utilisation et fonctions

| Affirmation | Libellé |
| --- | --- |
| L'enregistrement de la taille des sections dans les paramètres de la base de connaissances n'a pas fonctionné de manière fiable lors de nos tests ; nous ne l'avons pas revérifié sur la version actuelle. | Limite connue |
| Les diagrammes Mermaid dans les documents Markdown ne sont pas dessinés. | Limite connue |
| À l'écran, les documents ne peuvent pas être déplacés entre bases de connaissances ; ils peuvent l'être entre dossiers d'une même base de connaissances. | Limite connue |
| La copie d'une base de connaissances porte le même nom que l'original. | Limite connue |
| Documents DocBits (factures, bons de livraison, contrats) comme source de connaissances sans nouveau téléversement (**From DocBits**) : le transfert a été vérifié via l'interface pour développeurs et le panneau de sélection existe. Nous n'avons pas ajouté de documents par ce panneau. Toute personne qui peut ouvrir la base de connaissances peut lire le contenu ajouté. | Limite connue |
| L'aperçu hebdomadaire (Automations) est désactivé par défaut, livre son résultat dans l'historique de l'assistant et n'envoie aucun e-mail. Lors des tests, il s'est exécuté sur démarrage manuel dans huit des neuf secteurs. | Prouvé en test |
| Les outils qui exigent une connexion à un service externe ne peuvent actuellement pas être connectés dans Company Brain. | Limite connue |
| Le graphe de connaissances fait partie du modèle sectoriel Juridique et contrats. Il a été testé sur des bases de connaissances de démonstration distinctes ; les dix contrats de test du modèle ont des résultats attendus, mais aucun test d'acceptation complet n'est encore terminé. | Limite connue |

## Temps de réponse

| Affirmation | Libellé |
| --- | --- |
| Le temps de réponse était en moyenne de 6 à 9 secondes, des réponses isolées allant jusqu'à 25 secondes (plusieurs tests s'exécutaient en même temps). Les questions sur des contradictions ont pris le plus de temps (11 à 15 secondes). Aucune réponse n'a pris plus de 60 secondes. | Prouvé en test |
## Qu'est-ce qui est activé dans votre environnement ?

Dans Paramètres, Organisation, Fonctions, vous voyez l'état de chaque fonction. Il vaut pour votre organisation et peut différer de notre environnement de test.

* **Activé :** l'organisation autorise la fonction. Par exemple, les modèles que vous avez ajoutés ne sont utilisables que tant que **Modèles personnalisés** (Own models) est sur **Activé**.
* **Désactivé :** la fonction est proposée, mais désactivée. Vérifiez les préconditions ; un administrateur peut ensuite l'activer.
* **Pas encore disponible :** la fonction n'est pas proposée dans votre environnement pour le moment et vous ne pouvez pas l'activer.

Dans notre environnement de test, les modèles personnalisés et les services MCP étaient activés lors du dernier contrôle. La recherche Web, les sources de données, le bac à sable de code et les canaux affichaient Pas encore disponible. C'est un instantané, pas une promesse. Ce qui compte, c'est ce qu'affiche votre environnement sous Paramètres, Organisation, Fonctions. Nous ne nous engageons ni sur ces fonctions ni sur un canal ou un connecteur précis pour votre environnement. L'affichage d'un interrupteur ne prouve pas à lui seul une connexion utilisable.

[Administration](administration.md) · [Faire travailler plusieurs agents ensemble](multi-agent.md)

## Non testé (aucune déclaration possible)

* La charge provenant de plusieurs organisations en même temps, les très gros imports, les téléversements parallèles de fichiers de plus de 20 Mo.
* Le téléchargement de plus de 200 documents ou de très gros volumes.
* Le comportement en cas de défaillance du service de synthèse ou d'embedding lors d'une modification de texte.

Voir aussi : [Tâches et où les trouver](tasks-and-where-to-find-them.md) et [Dépannage](troubleshooting.md).
