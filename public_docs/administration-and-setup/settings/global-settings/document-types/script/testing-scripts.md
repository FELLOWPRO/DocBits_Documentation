# Tester les scripts

Un script modifie automatiquement les données d'un document. Un script défectueux peut écrire de mauvaises valeurs dans chaque document d'un type de document : testez donc chaque script avant qu'il s'exécute sur des documents réels. C'est particulièrement important dans les environnements clients tels que sandbox, demo et production.

L'éditeur de scripts n'a pas de bouton **Test**. Vous testez un script en traitant des documents réels ou de test, comme décrit ci-dessous.

## Comment tester un script

1. **Travaillez d'abord dans une organisation de test ou un environnement de développement.** N'essayez pas un nouveau script en production.
2. **Gardez le script inactif pendant les tests.** Créez le script ou un brouillon de la version modifiée et laissez-le inactif, ou désactivez-le. Voir [Activation et gestion des scripts](script-activation-and-management.md) : une version publiée est en lecture seule, les modifications se font donc dans un brouillon qui n'est rendu actif que lorsqu'il est prêt.
3. **Choisissez des documents représentatifs.** Incluez un document normal, des documents avec des valeurs manquantes et un document avec des valeurs inhabituelles, comme d'autres devises ou dates.
4. **Activez le script et traitez les documents.** Chargez-les ou redémarrez des documents de test existants afin que le script s'exécute à son déclenchement.
5. **Vérifiez le résultat.** Comparez les valeurs des champs avec ce que vous attendez. Sur l'écran de validation d'un document, le journal des scripts liste les scripts exécutés (nom, déclenchement, statut, dernière exécution et durée), ce qui vous permet de voir si votre script s'est exécuté et s'il a échoué.
6. **Corrigez et recommencez.** Modifiez le brouillon, enregistrez-le et traitez à nouveau les mêmes documents jusqu'à ce que le résultat soit correct.
7. **Déployez.** Rendez la version testée active dans l'environnement cible et vérifiez les premiers documents réels.

## Erreurs typiques

* Un **Déclenchement sur** ou un **Ordre d'exécution** incorrect : le script s'exécute trop tôt ou trop tard, ou après un autre script qui écrase son résultat. L'ordre d'exécution ne trie que les scripts ayant le même déclenchement.
* Un nom de champ mal orthographié : `get_field_value` renvoie alors la valeur par défaut, et `set_field_value` crée un nouveau champ au lieu de remplir le champ existant. Vérifiez les noms techniques des champs sur la page [Champs](../fields/README.md).
* Un script qui fonctionne sur un document mais échoue sur des documents avec une valeur vide : testez toujours avec des valeurs vides.

Si le script échoue ou n'a aucun effet, vérifiez d'abord le statut dans le journal des scripts, puis le code. L'[assistant IA](script-ai-assistant.md) peut aider à expliquer une erreur.
