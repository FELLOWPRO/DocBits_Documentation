# Bonnes pratiques

Recommandations pour les scripts qui s'exécutent dans le traitement des documents DocBits. Pour le fonctionnement, voir [Activation et gestion des scripts](script-activation-and-management.md) et [Scripts dans DocBits](scripting-in-docbits/README.md).

## Gardez chaque script petit et dédié à un seul objectif

* Un script par tâche, par exemple « calculer l'échéance » ou « contrôler le fournisseur ». Les petits scripts sont plus faciles à tester, à désactiver et à expliquer.
* Plusieurs scripts sur un type de document s'exécutent l'un après l'autre. Réglez l'**ordre d'exécution** (**Execution order**) lorsqu'un script dépend du résultat d'un autre script ayant le même déclenchement (les numéros les plus bas s'exécutent d'abord). Les scripts à déclenchements différents s'exécutent dans l'ordre des étapes de traitement.
* Donnez à chaque script un nom qui dit ce qu'il fait.

## Choisissez le déclenchement avec soin

* Utilisez `AFTER_FORMATTING` pour les contrôles et les calculs sur des documents fraîchement traités ; il s'exécute une fois par traitement.
* Utilisez `ON_FIELD_CHANGE` uniquement pour les règles qui doivent réagir pendant qu'une personne modifie un document, comme « obligatoire si ». Il s'exécute à chaque modification d'un champ : gardez ces scripts courts.
* La liste des déclenchements se trouve dans [Scripts d'exemple](scripting-in-docbits/sample-scripts/README.md#triggers).

## Utilisez les fonctions fournies par DocBits

* Lisez et écrivez des valeurs avec `get_field_value()` et `set_field_value()` et signalez le résultat avec `set_field_as_invalid()` et `set_field_as_valid()`, afin que les utilisateurs voient un message clair sur le champ.
* Protégez les calculs : un champ peut être vide, et `float("abc")` provoque une erreur. Encadrez les conversions avec `try` / `except ValueError` et utilisez des valeurs par défaut.
* Ne comptez pas sur `print()` : sa sortie va dans le journal du serveur et n'est pas visible dans l'éditeur.

## Testez avant d'activer

* Testez chaque script nouveau ou modifié dans une organisation de test avec des documents représentatifs, y compris des documents avec des champs vides et des valeurs inhabituelles.
* Une version publiée est en lecture seule. Modifiez-la en créant un brouillon depuis l'**historique des versions** (**Version History**), testez le brouillon, puis faites-en la version active. Gardez la version précédente disponible pour revenir en arrière.
* Les scripts qui modifient des statuts, créent des tâches ou exportent des documents ont des effets en aval. Testez-les avec un soin particulier.

## Gardez les scripts sûrs et traçables

* Ne mettez pas de mots de passe, de jetons ou d'autres secrets dans un script.
* Désactivez un script qui n'est plus nécessaire (**Inactif**) plutôt que de le laisser actif avec un objectif peu clair.
* Ajoutez de courts commentaires qui expliquent la raison métier (« Le fournisseur X envoie toujours le montant net sans frais de transport »), et pas seulement ce que fait le code.
