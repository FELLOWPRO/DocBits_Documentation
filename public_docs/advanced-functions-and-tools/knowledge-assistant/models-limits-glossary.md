# Modèles, limites et glossaire

Cette page explique ce que le Knowledge Assistant utilise pour lire, rechercher et répondre, ce que le graphe de connaissances ne sait pas faire, et les termes employés dans cette section.

## Ce qu'il utilise

Le Knowledge Assistant fonctionne avec des modèles aux rôles différents. La plateforme les fournit.

| Rôle | Ce qu'il fait |
| --- | --- |
| **Modèle d'embedding** | Transforme le texte en nombres afin que des passages similaires puissent être trouvés. Il est utilisé lors de la lecture des documents et lorsque vous posez une question |
| **Modèle de reranking** | Trie les passages trouvés selon la qualité avec laquelle ils répondent à la question |
| **Modèle de chat** | Rédige la réponse. Il lit aussi des documents pour proposer les types de connexion du graphe de connaissances |
| **Modèle de vision** | Lit les photos et les images dans les documents |

Les questions sur le lieu de traitement, le modèle de langage utilisé et les contrats de sous-traitance de données sont traitées pour votre environnement, de façon contraignante, dans votre offre. Cette documentation n'en dit rien.

## Où le graphe de connaissances est conservé

Les connexions du graphe de connaissances sont stockées dans le même système de recherche que vos documents (OpenSearch). La vérification des types de connexion ([Vérifier les types de connexion](review-connection-types.md)) et les sources ([Choisir d'où provient une connexion](set-connection-source.md)) fonctionnent avec ce stockage. Si une base de connaissances utilise un autre stockage de graphes, la vérification n'est pas proposée.

## Limites

* **Masqués jusqu'à l'approbation.** Lorsque **Find new connection types automatically** est activé, les nouveaux types de connexion n'apparaissent dans la recherche et le chat que lorsque quelqu'un les approuve.
* **Nouveaux documents uniquement.** L'activation du paramètre et l'enregistrement d'une règle de source s'appliquent aux documents lus ensuite. Les connexions existantes ne changent pas.
* **Une source par document.** Un document compte comme document, document DocBits, tableau ou page wiki, jamais comme deux à la fois.
* **Les propositions dépendent du modèle.** Les types de connexion proposés dépendent du modèle de langage et de vos documents. Les noms peuvent différer d'un document à l'autre (« émet », « a émis »). Utilisez **It is the same as …** pour les fusionner.
* **Les règles par type d'élément** dépendent du type que nomme le modèle. Elles sont moins précises que les règles sur les types de connexion.
* **Taille.** La vérification liste au maximum les 100 types les plus fréquents par liste. La liste des types approuvés contient au maximum 50 types.
* **Qui peut décider.** Seules les personnes autorisées à modifier la base de connaissances peuvent vérifier et décider.

## Glossaire

| Terme | Signification |
| --- | --- |
| **Base de connaissances** | Une collection de documents sur lesquels vous pouvez poser des questions |
| **Graphe de connaissances** | Les éléments trouvés dans les documents (éléments) et les connexions entre eux |
| **Élément** | Un élément du graphe, par exemple une entreprise, une facture ou une commande |
| **Type d'élément** | Ce qu'est un élément, par exemple « Commande » ou « Fournisseur ». Il peut servir pour une règle de source |
| **Connexion** | Un lien entre deux éléments, par exemple « Mueller GmbH émet la facture RE-2291 » |
| **Type de connexion** | La nature d'une connexion, par exemple « émet » |
| **Approuvé, rejeté** | Votre décision sur un type de connexion proposé. Les types rejetés sont masqués et ne sont plus proposés |
| **Source** | Où une connexion a été trouvée : document, document DocBits, tableau ou wiki |
| **Sous-organisation** | Une partie de votre organisation dans DocBits. Les bases de connaissances et les documents appartiennent à des sous-organisations. Voir [Ce qu'il peut et ne peut pas faire](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/what-it-can-and-cannot-do) |
| **CROSS** | La vue sur toutes les sous-organisations. Elle est en lecture seule et les chats restent privés. Pour créer une base de connaissances ou déposer des documents, choisissez d'abord une sous-organisation |
