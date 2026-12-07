# Configuration ZUGFeRD

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
Tutoriel DocBits E-Invoice : traiter XRechnung / ZUGFeRD (Factur-X), valider les données et automatiser les workflows
{% endembed %}

Les factures ZUGFeRD fonctionnent d’emblée : la configuration standard est toujours active. Ne la modifiez que si les fichiers de vos fournisseurs placent des valeurs à des endroits que la configuration par défaut ne lit pas, ou si vous avez besoin d’un champ supplémentaire dans l’écran de validation. Cette page explique où modifier les trois étapes de configuration d’un format ZUGFeRD et comment mettre une modification en production en toute sécurité. Pour la liste des champs que DocBits lit par défaut, voir la [vue d’ensemble de ZUGFeRD](README.md).

## Versions prises en charge

DocBits prend en charge les versions 1.0, 2.0, 2.1, 2.2, 2.3, 2.3.2, 2.4 et 2.5 de ZUGFeRD (CII et UBL), chacune avec ses propres entrées E-Doc. Voir le [tableau des versions](README.md#versions-de-zugferd-prises-en-charge) et le [guide Allemagne](../supported-electronic-documents/germany.md) pour les détails.

## Ouvrir la configuration

1. Accédez à **Paramètres → Traitement des documents → Types de documents → Facture**.
2. Cliquez sur **E-Doc**. La liste affiche tous les formats de documents électroniques disponibles, regroupés par pays.
3. Ouvrez la version de ZUGFeRD que vous souhaitez modifier. Chaque version comporte les trois étapes **Transformation**, **Preview** et **Extraction Paths**.

## Quelle étape modifier ?

| Étape | Fonction | À modifier lorsque |
| --- | --- | --- |
| **Transformation** | Lit le XML contenu dans le PDF et enregistre les valeurs dans une nouvelle structure XML plus simple. | Une valeur se trouve à un endroit que la configuration par défaut ne lit pas, ou vous souhaitez dériver une valeur. |
| **Preview** | Produit une vue lisible du document. | Uniquement pour **Factur-X**. Les documents ZUGFeRD utilisent le PDF d’origine comme aperçu. |
| **Extraction Paths** | Renseigne les champs DocBits dans l’écran de validation, par exemple le tableau de la facture. | Vous voulez une autre valeur XML dans un champ DocBits existant, ou qu’un nouveau champ soit renseigné. |

## Modifier une étape en toute sécurité

Les trois étapes suivent le même schéma. Un brouillon n’affecte jamais les documents en production tant que vous ne l’activez pas.

1. Ouvrez l’étape (**Transformation**, **Preview** ou **Extraction Paths**).
2. Créez un nouveau brouillon avec l’**icône de crayon** et sélectionnez-le.
3. Créez un nouveau champ ou modifiez un champ existant (voir les remarques propres à chaque étape ci-dessous).
4. Cliquez sur **Save**. L’enregistrement ne stocke qu’un brouillon.
5. Testez le brouillon avec le panneau de test **Preview** et un document représentatif importé.
6. Activez le brouillon avec la **coche**.

{% hint style="warning" %}
Après l’activation, la nouvelle version est utilisée pour tous les futurs documents ZUGFeRD de ce format dans votre organisation. Testez d’abord avec une facture et un avoir représentatifs.
{% endhint %}

### Transformation

Dans la transformation, vous définissez le chemin qui localise une valeur dans le fichier XML et vous l’enregistrez dans une nouvelle structure, ce qui facilite l’accès aux données par la suite.

Si vous ajoutez ou renommez des valeurs ici, vous devez utiliser les **nouveaux chemins XML créés**, et non les chemins d’origine, dans **Preview** et dans les **Extraction Paths**.

### Preview

L’aperçu n’est utilisé que pour **Factur-X** et non pour ZUGFeRD ; ZUGFeRD utilise le PDF d’origine. Pour Factur-X, il génère une version lisible du document que vous pouvez personnaliser avec du HTML. Si vous avez modifié la Transformation, référencez les nouveaux chemins XML dans la mise en page de l’aperçu.

### Extraction Paths

Les Extraction Paths renseignent l’écran de validation, par exemple le tableau de la facture ou les champs configurés dans la mise en page de la facture.

* Le côté gauche est l’**ID de champ DocBits**. Vous trouvez les ID sous **Paramètres → Traitement des documents → Types de documents → Facture → Champs**.
* Le côté droit est le **chemin vers la valeur** créée dans la Transformation.

## Règles effectivement utilisées et activation

Les règles propres à l’organisation ont priorité sur celles par défaut pour le format eDoc détecté. Vérifiez la Transformation active et vérifiez quel nœud fournit `invoice_type` dans le XML transformé ; le chemin dépend du format. Un rendu Preview ne prouve pas le type de document enregistré. Consultez le [guide de dépannage de la classification](../credit-note-recognized-as-invoice.md) pour les codes 381/261, les scripts suivants et les précautions à prendre avant un retraitement.
