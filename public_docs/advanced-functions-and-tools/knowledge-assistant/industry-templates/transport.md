# Company Brain pour le transport, la douane et les pièces aéronautiques

Lorsqu'une réclamation pour dommage ou un contrôle arrive, vous réunissez rapidement les documents d'un envoi, même à partir d'une numérisation, et vous voyez les différences entre les pièces avant que des preuves ne soient perdues.

*Langue de la vidéo · anglais*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4" %}

_Démonstration avec des données inventées · Anglais · 1:32 min · Full HD_

[Vidéo anglaise avec sous-titres](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.html) · [Télécharger la vidéo anglaise](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4)

{% hint style="info" %}
Les exemples de cette page utilisent des **données de démonstration inventées** : 30 documents fictifs pour ce secteur. Les noms d'entreprises, numéros de documents et valeurs sont inventés.
{% endhint %}

## Ce que le modèle fournit

Un administrateur active le modèle de ce secteur sous **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Voir [Tâches et où les trouver](../tasks-and-where-to-find-them.md#activer-un-modele-sectoriel-administrateur). La carte affiche alors « On · 3 agents · 3 knowledge bases ».

**Bases de connaissances** (vous y téléversez vos documents) :

* Freight contracts and damage claims (allemand : Frachtverträge und Schadensfälle)
* Customs and dangerous goods (allemand : Zoll und Gefahrgut)
* Aviation: parts and releases (allemand : Luftfahrt: Teile und Freigaben)

**Agents** (vous en choisissez un dans Chat) :

* Freight damage assistant CMR (allemand : Frachtschaden-Assistent CMR)
* Evidence watch (allemand : Nachweis-Wächter)
* Parts provenance checker (allemand : Teile-Herkunftsprüfer)

Les noms et les descriptions sont fournis avec le modèle. Ils sont créés dans la langue de la personne qui l'active ; le nom allemand figure ici entre parenthèses. Les mêmes noms apparaissent sous **Knowledge Base** et dans la sélection de l'agent dans Chat.

## Exemples de questions issues du jeu de démonstration

| Question | Réponse |
| --- | --- |
| Quelle plaque d'immatriculation et quelle remarque de dommage sont enregistrées pour l'envoi CMR-2602-1062 ? | Plaque XX-NR 4471, remarque de dommage « pallet tipped », avec la lettre de voiture comme source. |
| Existe-t-il des indications contradictoires sur la masse brute de la déclaration en douane ZA-2609-9833 ? | Oui : 17 478 kg dans l'original et 8 194 kg dans la copie. L'assistant nomme les deux fichiers et indique qu'ils se contredisent. |
| Le certificat de remise en service PN-2607-5726 est-il encore valable aujourd'hui (23 novembre 2026) ? | Le document indique une validité jusqu'au 8 juin 2025. L'assistant indique la date, signale le conflit avec le statut et vous laisse la décision. |

Vous pouvez poser vos questions en allemand, en anglais ou en français. Lors de nos tests, la réponse suivait la langue de la question, quelle que soit la langue du document.

## Ce qui reste de votre ressort

* **Vérification :** chaque réponse indique sa source. Ouvrez-la et lisez le passage avant d'agir. Si une information ne figure pas dans vos documents, l'assistant répond « pas dans les documents ».
* **Contrôle :** le modèle est désactivé tant que votre administrateur ne l'active pas. Le désactiver supprime les assistants ; vos documents restent.
* **Séparation :** les documents et les réponses sont séparés par organisation.
* **Décision :** l'assistant recherche et compare. L'approbation, le paiement et l'évaluation restent du ressort de vos spécialistes. Il ne donne aucun conseil juridique.

## Non testé avec le jeu de démonstration

La rédaction d'une lettre de réclamation pour dommage et la comparaison de la commande, du bon de livraison et du certificat de remise en service pour des pièces n'ont pas été testées avec le jeu de démonstration. L'assistant ne donne aucun conseil juridique, n'assume aucune responsabilité et ne libère aucune pièce.

Seul un pilote avec vos propres documents peut montrer dans quelle mesure l'assistant fonctionne avec vos documents, par exemple de longs contrats, de l'écriture manuscrite, des tampons ou des copies de mauvaise qualité. Voir [Ce qu'il peut et ne peut pas faire](../what-it-can-and-cannot-do.md).
