# Dépannage

Raisons courantes pour lesquelles un script ne fait pas ce que vous attendez, et ce qu'il faut vérifier. L'éditeur affiche le script ; la liste des scripts affiche son déclenchement, son ordre d'exécution, sa version et son statut (voir [Activation et gestion des scripts](script-activation-and-management.md)).

## Le script ne s'exécute pas du tout

| Vérification | Explication |
| --- | --- |
| Le script est-il **Actif** ? | Un script inactif ne s'exécute pas pendant le traitement des documents. Vérifiez l'interrupteur sur la carte du script. |
| La bonne version est-elle active ? | L'enregistrement d'un brouillon ne l'active pas. Dans **Historique des versions**, la version marquée **ACTIF** est celle qui s'exécute. |
| Est-il attribué au bon type de document ? | Un script ne s'exécute que pour les documents du type de document sélectionné dans le script. |
| Le déclenchement est-il correct ? | Un script avec `AFTER_FORMATTING` s'exécute une fois par traitement et ne réagit pas aux modifications ultérieures d'un utilisateur ; pour cela, le déclenchement est `ON_FIELD_CHANGE`. Voir [Scripts d'exemple](scripting-in-docbits/sample-scripts/README.md#triggers). |
| Un autre script écrase-t-il le résultat ? | Les scripts ayant le même déclenchement s'exécutent dans l'ordre d'exécution, et un script avec un numéro plus élevé peut modifier à nouveau une valeur. Les scripts à déclenchements différents s'exécutent dans l'ordre des étapes de traitement (par exemple **After Extraction** avant **Before Validation**), quel que soit leur numéro ; **All** s'exécute en dernier. Vérifiez les pastilles de déclenchement et d'ordre d'exécution sur les cartes. |

## Le script s'exécute, mais le résultat est faux ou absent

| Symptôme | Cause probable | Que faire |
| --- | --- | --- |
| Un champ reste vide ou inchangé | Le nom du champ dans le script diffère du nom du champ de votre type de document | Comparez le nom avec la liste des champs du type de document. |
| `ValueError` lors d'un calcul | La valeur est vide ou n'est pas un nombre simple, par exemple `1.234,56` ou une chaîne vide | Convertissez avec `try` / `except ValueError` et utilisez une valeur par défaut, comme dans les [exemples](scripting-in-docbits/sample-scripts/README.md). |
| Un tableau est introuvable | Le nom du tableau dans `tables_dict.get("...")` n'est pas celui de votre tableau | Vérifiez le nom du tableau du type de document. Un script qui travaille sur `INVOICE_TABLE` ne trouve rien dans un autre tableau. |
| Une date ou un montant a un autre aspect que prévu | Les valeurs sont formatées avec le format de date et de montant du document | Utilisez `set_date_value()` et `set_amount_value()`, qui appliquent le format, voir [Fonctions de champ](scripting-in-docbits/field-functions.md). |
| Une fonction de recherche renvoie `Fulltext search license is missing` | La recherche plein texte n'est pas activée pour l'organisation | Voir [Fonctions de recherche Fulltext et vectorielle](scripting-in-docbits/fulltext-search-functions.md), ou contactez votre interlocuteur DocBits. |

## Comment trouver la cause

1. Reproduisez le problème avec un seul document de test dans une organisation de test.
2. Rendez les valeurs intermédiaires visibles : utilisez `set_field_as_invalid()` ou `set_field_as_valid()` avec un message qui contient la valeur, par exemple `f"net={net}"`. La sortie de `print()` va dans le journal du serveur, pas dans l'éditeur. Supprimez ensuite ces messages de test.
3. Désactivez temporairement les autres scripts du type de document, ou comparez leur ordre d'exécution, pour trouver quel script modifie la valeur.
4. Modifiez une seule chose à la fois dans un brouillon, testez-la, et ne faites du brouillon la version active qu'ensuite.
5. Si vous utilisez l'[assistant IA dans l'éditeur de scripts](script-ai-assistant.md), donnez-lui le symptôme et un exemple de valeur ; vérifiez sa suggestion avec cette page avant de l'activer.

Si la cause reste floue, contactez le support avec le nom du script, la version, le type de document, le déclenchement et un document d'exemple.
