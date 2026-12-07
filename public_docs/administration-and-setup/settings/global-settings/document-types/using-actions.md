# Utiliser les actions

Le menu **Actions** d'un sous-type propose aussi **Copy** et **Delete**. Ouvrez-le depuis **Settings → Document Processing → Document Types → Document Sub Types**, dans la ligne du sous-type. Les autres entrées (**Fields**, **Layout Builder**, **Scripts**) sont décrites dans [Configurer les sous-types](configure-subtypes.md).

## Copier un sous-type

Utilisez **Copy** lorsqu'un nouveau sous-type doit partir d'un sous-type existant, par exemple une deuxième variante de fournisseur avec de petites différences.

1. Dans la ligne du sous-type, ouvrez **Actions** et sélectionnez **Copy**.
2. Dans la boîte de dialogue **Clone Sub Document Type**, conservez le nom proposé (il se termine par `_copy`) ou saisissez un nom plus clair.
3. Sélectionnez **Save** pour créer la copie, ou **Cancel** pour quitter sans la créer.

La copie démarre avec les champs, les paramètres de champs et les mises en page de l'original. Les scripts ne sont **pas** copiés ; rattachez-les de nouveau à la copie sous **Scripts**. Le titre de la copie est d'abord identique à son nom ; modifiez-le sous **Edit** si vous souhaitez un autre nom d'affichage. Les modifications de la copie ne changent pas l'original.

## Supprimer un sous-type

1. Dans la ligne du sous-type, ouvrez **Actions** et sélectionnez **Delete**.
2. Confirmez le message **Are you sure?** avec **Delete**.

{% hint style="warning" %}
La suppression retire uniquement le sous-type lui-même ; le type de document parent et ses documents ne sont pas supprimés. Ne supprimez un sous-type que s'il n'est plus nécessaire, et vérifiez au préalable si des documents ou des fournisseurs l'utilisent encore. L'interface ne propose pas d'annulation ; si vous voulez simplement essayer quelque chose, utilisez **Copy** et travaillez sur la copie.
{% endhint %}
