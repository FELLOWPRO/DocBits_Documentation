# Configurer une base de connaissances

Lorsque vous créez une base de connaissances, vous décidez comment DocBits lit vos documents. Cette page explique chaque choix avec un exemple, afin que vous choisissiez correctement dès la première fois. Certains choix ne peuvent plus être modifiés dès que la base de connaissances contient des documents.

{% hint style="info" %}
Dans la boîte de dialogue **Créer une base de connaissances**, vous ne voyez d'abord que le nom. Ouvrez la ligne **Advanced** pour voir le type, l'indexation, la description, la segmentation et les autres paramètres ci-dessous. Les paramètres d'une base de connaissances existante s'ouvrent avec le symbole d'engrenage à côté de l'onglet **Documents**.
{% endhint %}

## Étape 1 : choisir le type

| Type | À choisir lorsque | Exemple |
| --- | --- | --- |
| **Documentaire** | Vous avez des fichiers que les gens lisent : contrats, directives, manuels, bons de livraison. | Un dossier de contrats fournisseurs. Vous demandez « Quel est le délai de préavis dans le contrat avec le fournisseur X ? » et la réponse nomme le contrat. |
| **FAQ Questions et réponses** | Vous disposez déjà d'une liste de questions avec des réponses fixes. | La liste de votre équipe d'assistance « Comment réinitialiser mon mot de passe ? » avec la réponse approuvée. |

* **Documentaire** lit des fichiers entiers et les découpe en passages. C'est le bon choix pour la plupart des bases de connaissances.
* **FAQ Questions et réponses** convient aux listes structurées de questions et de réponses, pas aux documents ordinaires. Une base de connaissances FAQ a ses propres **FAQ Settings** et ne propose pas les paramètres d'indexation, de segmentation, avancés et de graphe ci-dessous.

{% hint style="warning" %}
Le type ne peut plus être modifié dès que la base de connaissances contient du contenu.
{% endhint %}

## Étape 2 : choisir comment les documents sont indexés

Sous **Stratégie d'indexation** :

| Indexation | Ce qu'elle fait | À choisir lorsque |
| --- | --- | --- |
| **Recherche RAG** | Découpe chaque document en passages et les rend consultables par le sens et par mots-clés. | Vous voulez des réponses précises issues de passages précis : « Que dit la clause 7 ? » |
| **Base de connaissances Wiki** | Construit des pages de synthèse reliées à partir de vos documents, à l'aide du modèle de langage. | Vous voulez une vue d'ensemble et les liens entre les sujets : « Quels produits ce fournisseur livre-t-il ? » |

Vous pouvez activer les deux.

{% hint style="warning" %}
Vous ne pouvez modifier l'indexation que tant que la base de connaissances est vide. Si vous ajoutez d'abord des documents, vous devez vider la base de connaissances pour la modifier.
{% endhint %}

## Étape 3 : décrire la base de connaissances

La **Description de la base de connaissances** (jusqu'à 200 caractères) indique aux personnes et aux agents ce qu'elle contient. Les agents la lisent pour décider si une question relève de cette base de connaissances : une bonne description oriente les questions vers le bon endroit.

Une bonne description nomme :

* le sujet (« Contrats fournisseurs 2023 à 2026 »),
* le type de documents (« contrats et avenants PDF signés »),
* ce pour quoi elle n'est pas faite (« pas de factures, elles se trouvent dans la base de connaissances Factures »).

**Description générée par l'IA :** téléversez des documents, attendez que leurs résumés soient terminés, puis utilisez **Generate AI description**. DocBits rédige la description à partir des documents. Elle n'écrase jamais votre propre texte ; utilisez **Use as description** pour la copier dans le champ de description (elle est tronquée à 200 caractères), puis enregistrez. La carte liste aussi des sujets et des questions typiques, et indique quand elle a été générée et à partir de combien de documents.

{% hint style="info" %}
La génération nécessite une sous-organisation. Si vous travaillez dans l'organisation parente, choisissez d'abord une sous-organisation. Rien ne peut être créé ni téléversé dans l'organisation parente.
{% endhint %}

## Étape 4 : choisir le type de document (segmentation)

DocBits découpe chaque document en passages (chunks). Des passages trop petits perdent leur contexte ; des passages trop grands rendent les réponses vagues. Les boutons **Document kind** renseignent des valeurs adaptées aux cas les plus courants. Vous pouvez ensuite encore modifier chaque valeur.

| Type de document | Comment il est découpé | À choisir pour |
| --- | --- | --- |
| **Standard** | Choisit une stratégie par document. Les petits passages renvoient la section qui les entoure. | Des documents variés. Commencez ici en cas de doute. |
| **Scans** | Découpe par phrases avec davantage de chevauchement, car le texte lu dans des numérisations n'a pas de titres. | Des lettres numérisées, des télécopies, des pages photographiées. |
| **Long reports** | Découpe aux titres en passages plus grands et renvoie la section qui les entoure. | Des rapports annuels, des rapports d'audit, des manuels avec des chapitres. |
| **Tables / Excel** | Garde les tableaux ensemble, sans chevauchement. Les résumés nomment la feuille et chaque colonne. | Des listes de prix, des listes de stock, des feuilles de calcul. |
| **Contracts** | Découpe aux clauses et aux titres avec chevauchement, afin qu'une clause conserve son contexte. Allemand et anglais. | Des contrats, des conditions générales, des accords-cadres. |
| **Custom** | Affiché automatiquement lorsque vos valeurs ne correspondent à aucun préréglage. DocBits nomme le préréglage le plus proche. | Tout ce que vous avez réglé vous-même. |

Sous **Paramètres de segmentation**, vous pouvez aussi définir la taille des passages, le chevauchement entre passages, la segmentation parent-enfant et des indications de langue. **Preview chunking** vous permet de coller un exemple de texte et de voir comment il serait découpé, sans téléverser de document.

{% hint style="warning" %}
Vérifiez vos valeurs après avoir enregistré les paramètres de segmentation. Lors de tests antérieurs, l'enregistrement de la taille de section n'a pas toujours pris effet.
{% endhint %}

## Étape 5 : paramètres avancés

Tous sont facultatifs. Ils modifient la durée de traitement d'un document. Vous les trouvez sous **Paramètres avancés**.

| Paramètre | Ce qu'il fait | Exemple |
| --- | --- | --- |
| **AI Question Generation** | Rédige des questions associées pour chaque passage pendant la lecture du document. Cela aide la recherche à trouver un passage lorsque quelqu'un pose la question avec d'autres mots. Le traitement dure plus longtemps. Vous pouvez définir le modèle, le nombre de questions (1 à 10) et des instructions. | Instruction : « Rédige les questions comme le ferait un acheteur du service achats. » |
| **Automatic Tagging** | Après la lecture, choisit des étiquettes adaptées parmi celles que vous avez déjà créées. Il ne crée ni ne supprime jamais d'étiquettes et coûte un appel de modèle supplémentaire. Vous pouvez limiter les étiquettes par document et ignorer les documents qui en ont déjà. | Les étiquettes « Contrat », « Facture », « Offre » sont attribuées automatiquement. |
| **Auto-generate knowledge base description** | Maintient la description à jour après l'ajout, la suppression ou un nouveau résumé de documents. | Une base de connaissances qui grandit chaque semaine. |
| **Table Metadata Instructions** | Ajoute un contexte métier aux résumés des fichiers CSV et Excel. | « Il s'agit d'une liste de prix. Les montants sont en EUR et pour 100 pièces. » |

## Étape 6 : graphe de connaissances

Le **Knowledge Graph** est un paramètre distinct. Il apparaît sous **Indexation et analyse** uniquement lorsque votre administrateur a activé la fonction **Knowledge graph** pour l'organisation et que vous travaillez dans une sous-organisation. Activez **Enable Entity-Relationship Extraction** et DocBits lit le texte et y trouve les éléments (entités, comme des entreprises, des personnes ou des produits) et la manière dont ils sont reliés (relations).

Exemple : de la phrase « Müller GmbH livre la pompe P-200 à l'usine de Hambourg », le graphe retient *Müller GmbH*, *pompe P-200* et *Hambourg* comme entités, avec les relations « livre » et « est situé à ».

Vous pouvez saisir les types de relation à rechercher, ajouter des instructions comme « concentre-toi sur les parties au contrat, les montants et les dates », et tester l'extraction avec un exemple de texte avant de l'utiliser.

{% hint style="info" %}
Ce n'est pas la même chose que le graphe de liens à l'intérieur d'un Wiki. Le graphe du Wiki montre les références entre les pages du Wiki. Le Knowledge Graph montre les entités et les relations extraites de votre texte. Le résultat s'affiche dans l'[Explorateur de graphe de connaissances](../knowledge-graph-explorer.md).
{% endhint %}

<figure><img src="../../.gitbook/assets/cb-knowledge-bases-fr.png" alt="Onglet Base de connaissances avec le bouton Créer une base de connaissances, une indication sur les bases de connaissances à l'échelle de l'organisation et des cartes de bases de connaissances avec leur nombre de documents"><figcaption><p>L'onglet Base de connaissances.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-kb-create-fr.png" alt="Boîte de dialogue Créer une base de connaissances, Informations de base, avec le nom, le type Documentaire ou FAQ Questions et réponses, la stratégie d'indexation Recherche RAG ou Base de connaissances Wiki et la description"><figcaption><p>La boîte de dialogue « Créer une base de connaissances ».</p></figcaption></figure>

## Étapes suivantes

* [Qu'est-ce que la base de connaissances DocBits ?](what-is-the-knowledge-base.md)
* [Tâches et où les trouver](tasks-and-where-to-find-them.md)
* [Choisir le bon agent](choose-the-right-agent.md)
