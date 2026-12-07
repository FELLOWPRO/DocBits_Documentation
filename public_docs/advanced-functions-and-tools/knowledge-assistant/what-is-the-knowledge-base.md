# Qu'est-ce que la base de connaissances DocBits ?

La **base de connaissances DocBits** est votre propre bibliothèque dans Company Brain. Vous y déposez des documents, et l'assistant répond aux questions exactement à partir de ces documents. Chaque réponse indique le document dont elle est issue, et un clic ouvre ce document à côté de la réponse, à l'endroit où l'information a été trouvée.

<figure><img src="../../.gitbook/assets/knowledge-base-overview-fr.png" alt="Aperçu en trois colonnes : ajouter des documents, poser des questions, vérifier la source. Chaque colonne montre trois étapes."><figcaption><p>La base de connaissances en trois étapes : les documents entrent, vous posez vos questions en langage courant, chaque réponse montre sa source.</p></figcaption></figure>

## En bref

* **Ce que c'est :** une collection de vos propres documents dans laquelle l'assistant peut chercher. Vous pouvez créer plusieurs bases de connaissances, par exemple une par thème ou par service.
* **À quoi elle sert :** trouver des informations dans des contrats, des directives, des bons de livraison et d'autres documents en posant une question plutôt qu'en parcourant des fichiers.
* **Comment elle fonctionne :** DocBits lit chaque document, le rend consultable et répond en indiquant le document comme source.
* **Ce qu'elle n'est pas :** une archive, un outil de reporting ou un décideur (voir ci-dessous).

## Ce que vous pouvez y déposer

* **Des fichiers :** PDF, PDF numérisé, Word, Excel, Markdown, texte et photos. L'écran indique un maximum de 50 Mo par fichier.
* **Des dossiers entiers :** la structure des dossiers est conservée.
* **Du texte que vous rédigez vous-même :** avec **Online Edit**, vous écrivez un document Markdown directement dans la base de connaissances.
* **Des documents que DocBits détient déjà,** par exemple des factures : utilisez **From DocBits** au lieu de les téléverser à nouveau.

{% hint style="warning" %}
Toute personne qui peut ouvrir une base de connaissances peut lire le contenu des documents que vous ajoutez, même si elle ne peut pas les ouvrir dans DocBits. N'ajoutez que des documents que tous les lecteurs de la base de connaissances ont le droit de voir.
{% endhint %}

## Ce qui arrive à un document

1. DocBits le **lit**. Les PDF numérisés sont lus par reconnaissance de texte.
2. Le texte est **découpé en sections**. Vous pouvez consulter les sections et les corriger (**View Chunks**).
3. Le document devient **consultable**. La colonne d'état affiche Completed, Failed ou May be stuck.

Vous classez les documents avec des dossiers et des étiquettes, et vous pouvez ajouter jusqu'à 20 champs personnalisés par document.

## Comment l'utiliser

1. Ouvrez **Company Brain** → **Chat**, choisissez un agent et posez votre question avec vos propres mots.
2. Lisez la réponse et cliquez sur la référence de la source située en dessous. Le document s'ouvre à côté de la réponse, à l'endroit où l'information a été trouvée.
3. Si l'information ne figure pas dans vos documents, l'assistant le dit (« pas dans les documents ») au lieu d'inventer une valeur.

La réponse suit la langue de votre question, même lorsque le document est rédigé dans une autre langue.

## Ce qu'elle n'est pas

* Ce n'est **pas une archive.** Votre archive ou votre système de gestion documentaire reste le lieu des originaux.
* Elle **ne remplace pas les rapports et les tableaux de bord** de DocBits. Les totaux, les listes et les filtres portant sur de nombreux documents proviennent du tableau de bord DocBits et des champs extraits.
* Elle ne donne **aucun conseil juridique** et ne prend aucune décision d'approbation, de paiement ou de conformité.
* Ce n'est **pas un système validé.** Ouvrez la source et vérifiez la valeur avant de décider.

## Contexte technique

Techniquement, la base de connaissances repose sur la Retrieval-Augmented Generation (RAG) : les documents sont découpés en sections et indexés ; pour chaque question, les sections les plus pertinentes sont recherchées et transmises au modèle de langage comme base de sa réponse.

## Étapes suivantes

[Company Brain](README.md) · [Tâches et où les trouver](tasks-and-where-to-find-them.md) · [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md)
