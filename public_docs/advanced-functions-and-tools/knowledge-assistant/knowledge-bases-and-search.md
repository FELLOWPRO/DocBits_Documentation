# Bases de connaissances : ce qui est lu et comment poser une question

Lorsque vous créez une base de connaissances, vous ne définissez **pas** ce que l'assistant doit extraire. Il n'y a ni liste de champs ni modèle d'extraction par base de connaissances. L'assistant lit le **texte intégral** de chaque document que vous téléversez et répond à partir de celui-ci. Cette page explique ce que cela signifie pour la création d'une base de connaissances et pour la manière de poser vos questions.

## Ce qui est lu automatiquement

| Contenu | Comment il est lu |
| --- | --- |
| Texte dans les fichiers PDF, Word, Markdown et texte | Lu intégralement et découpé en passages. |
| Tableaux dans les PDF et Excel | Lus **ligne par ligne**. |
| PDF numérisés et photos | Lus par reconnaissance de texte, puis consultables comme n'importe quel autre texte. |
| Un court résumé par document | Rédigé automatiquement une fois le texte lu. |

Tout ce qui figure dans le document peut faire l'objet d'une question, par exemple un numéro de bon de livraison, un ordre de fabrication ou une adresse de livraison. Vous n'avez pas à nommer ces valeurs à l'avance.

{% hint style="info" %}
L'extraction de **champs** tels que le numéro de facture, le montant ou le fournisseur est une autre fonction : le traitement des documents dans DocBits. Les totaux, listes et filtres portant sur de nombreux documents proviennent du tableau de bord DocBits, pas de l'assistant de connaissances.
{% endhint %}

## Nom et description lors de la création d'une base de connaissances

| Champ | Ce qu'il fait |
| --- | --- |
| **Name** | Affiché dans la liste et dans le champ de question lorsque vous sélectionnez la base de connaissances. |
| **Description** | Facultative. L'assistant voit les 240 premiers caractères lorsqu'il doit choisir entre plusieurs bases de connaissances. Elle ne modifie **pas** ce qui est lu ni trouvé. |

Une description vide ne pose pas de problème tant que vous sélectionnez vous-même la base de connaissances (voir ci-dessous). Si votre organisation compte plusieurs bases de connaissances, rédigez une ligne qui dit de quels documents il s'agit, par exemple « Bons de livraison et confirmations de commande de Pfaudler, 2025 ».

## Poser une question sur un numéro ou un nom précis

1. **Sélectionnez la base de connaissances** dans le champ de question (le bouton **@**) afin que l'assistant ne cherche que là.
2. **Écrivez la valeur exactement comme elle figure dans le document**, avec le type de document et, si vous le connaissez, l'intitulé. Par exemple : « Dans le bon de livraison Pfaudler, quel ordre de fabrication et quel numéro de livraison sont indiqués ? 9353939 est-il le numéro de livraison ? »
3. **Ouvrez la source** sous la réponse et confirmez la valeur dans le document.

Les intitulés de la question et du document n'ont pas besoin de coïncider. Un bon de livraison peut imprimer « Lieferungsnr. » là où vous écrivez « numéro de livraison » ou « numéro de pièce » ; nommer le numéro lui-même aide le plus.

## Si l'assistant ne trouve pas une valeur qui figure dans le document

* Vérifiez que le document affiche **Completed** dans la base de connaissances. Un document encore en cours de traitement n'est pas encore consultable.
* Sélectionnez la base de connaissances du document avec **@** au lieu de chercher dans toutes les bases de connaissances.
* Choisissez **Rebuild Document** pour le document, attendez qu'il affiche **Completed**, puis posez de nouveau la question. Cela relit et réindexe le document.
* Si la réponse indique toujours qu'elle ne peut pas vérifier la valeur, signalez au support le **nom du document et la valeur**.

Voir aussi [Dépannage](troubleshooting.md) et [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md).
