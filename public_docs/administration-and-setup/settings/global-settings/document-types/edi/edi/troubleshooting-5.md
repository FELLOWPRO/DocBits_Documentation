---
hidden: true
---

# Dépannage

DocBits reçoit et lit des messages EDI ; il n’en envoie pas. Les problèmes proviennent donc de l’un des quatre fichiers de configuration des [paramètres EDI](README.md) ou du message lui-même. Testez avec **Document d’exemple** et **Exécuter toutes les étapes** en utilisant le document concerné.

| Symptôme | Cause probable | Ce qu’il faut vérifier |
| :--- | :--- | :--- |
| Des segments liés (par exemple les lignes de nom et d’adresse) ne sont pas regroupés | Le [descripteur de structure](edi-structure-descriptor-file-guide/README.md) ne liste pas le segment ou la boucle | Ouvrez le descripteur de structure, sélectionnez le document concerné comme **Document d’exemple** et cliquez sur **Exécuter toutes les étapes**. |
| Le XML transformé est vide ou ne contient pas une valeur | La [transformation](edi-transformation-file-guide.md) ne sélectionne pas le segment qui contient la valeur | Comparez les expressions XSLT `select` avec les segments de votre message. |
| Un champ ou un tableau DocBits est vide alors que le XML contient la valeur | Le XPath des [chemins d’extraction](edi-extraction-paths-file-guide.md) ne correspond pas à la structure du XML | Copiez le chemin à partir du XML transformé de votre propre document. |
| La vue lisible est incorrecte, mais les valeurs des champs sont correctes | La feuille de style de l’[aperçu](edi-preview-file-guide.md) | Corrigez le fichier APERÇU. Un aperçu correct ne prouve pas le type de document enregistré. |
| Une modification n’a aucun effet | La modification est encore un brouillon, ou une version personnalisée (Custom) prévaut sur la version par défaut (Default) | Vérifiez quelle version est marquée **Active** et son statut (Default ou Custom). |
| Un avoir est affiché comme une facture | Le code de type n’est pas associé au type avoir | Voir [Un avoir électronique est reconnu comme une facture](../credit-note-recognized-as-invoice.md). |

Si un champ est indiqué comme « pas encore mappé » dans les [mappages EDI](edi-mappings/README.md), la référence n’a pas d’élément source pour lui ; ajoutez-en un dans la transformation et les chemins d’extraction si votre partenaire l’envoie.
