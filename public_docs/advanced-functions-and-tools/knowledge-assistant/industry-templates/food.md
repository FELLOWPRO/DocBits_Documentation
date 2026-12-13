# Company Brain pour l'alimentation et les boissons

Avant un audit, vous vérifiez de manière ciblée des chiffres et des versions de documents, avec les documents d'origine juste à côté : par exemple un certificat fournisseur, une spécification ou un relevé CCP, dès que ces documents se trouvent dans votre base de connaissances.

*Langue de la vidéo · anglais*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/food/v3/en.mp4" %}

_Démonstration avec des données inventées · Anglais · 1:55 min · Full HD_

[Vidéo anglaise avec sous-titres](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/food/v3/en.html) · [Télécharger la vidéo anglaise](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/food/v3/en.mp4)

{% hint style="info" %}
Les exemples de cette page utilisent des **données de démonstration inventées** : 30 documents fictifs pour ce secteur. Les noms d'entreprises, numéros de documents et valeurs sont inventés.
{% endhint %}

## Ce que le modèle fournit

Un administrateur active le modèle de ce secteur sous **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Voir [Tâches et où les trouver](../tasks-and-where-to-find-them.md#activer-un-modele-sectoriel-administrateur). La carte affiche alors « On · 3 agents · 3 knowledge bases ».

**Bases de connaissances** (vous y téléversez vos documents) :

* Suppliers and traceability (allemand : Lieferanten und Rückverfolgung)
* Specifications and labelling (allemand : Spezifikationen und Kennzeichnung)
* Quality system and HACCP (allemand : Qualitätssystem und HACCP)

**Agents** (vous en choisissez un dans Chat) :

* Recall and traceability assistant (allemand : Rückruf- und Rückverfolgungs-Assistent)
* Specification and allergen assistant (allemand : Spezifikations- und Allergen-Assistent)
* Weekly certificate and audit deadlines (allemand : Wöchentliche Zertifikats- und Auditfristen)

Les noms et les descriptions sont fournis avec le modèle. Ils sont créés dans la langue de la personne qui l'active ; le nom allemand figure ici entre parenthèses. Les mêmes noms apparaissent sous **Knowledge Base** et dans la sélection de l'agent dans Chat.

## Exemples de questions issues du jeu de démonstration

| Question | Réponse |
| --- | --- |
| Quel est le résultat d'audit actuellement valable pour le certificat IFS-2606-4336 ? | 78,6 % selon la version 2. Il remplace la version 1 avec 97,5 %. |
| Existe-t-il des indications contradictoires sur la durée de conservation de la spécification RS-2605-5290 ? | Oui : 269 jours dans l'original et 464 jours dans la copie. Les deux fichiers sont liés. |
| Indiquez la limite critique et les écarts du relevé CCP CCP-2610-4258. | 67 °C et 2 écarts, lus dans un relevé numérisé. |

Vous pouvez poser vos questions en allemand, en anglais ou en français. Lors de nos tests, la réponse suivait la langue de la question, quelle que soit la langue du document.

## Ce qui reste de votre ressort

* **Vérification :** chaque réponse indique sa source. Ouvrez-la et lisez le passage avant d'agir. Si une information ne figure pas dans vos documents, l'assistant répond « pas dans les documents ».
* **Contrôle :** le modèle est désactivé tant que votre administrateur ne l'active pas. Le désactiver supprime les assistants ; vos documents restent.
* **Séparation :** les documents et les réponses sont séparés par organisation.
* **Décision :** l'assistant recherche et compare. L'approbation, le paiement et l'évaluation restent du ressort de vos spécialistes. Il ne donne aucun conseil juridique.

## Non testé avec le jeu de démonstration

L'assistant n'approuve pas les étiquettes, ne décide pas d'un rappel et ne bloque pas de fournisseurs. Il montre ce que disent vos documents. Les listes et les totaux portant sur de nombreux documents proviennent toujours de votre tableau de bord DocBits ou de votre ERP.

Seul un pilote avec vos propres documents peut montrer dans quelle mesure l'assistant fonctionne avec vos documents, par exemple de longs contrats, de l'écriture manuscrite, des tampons ou des copies de mauvaise qualité. Voir [Ce qu'il peut et ne peut pas faire](../what-it-can-and-cannot-do.md).
