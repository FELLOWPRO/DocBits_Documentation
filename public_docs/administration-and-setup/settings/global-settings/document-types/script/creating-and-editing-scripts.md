# Créer et modifier des scripts

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits Explication des scripts de document : automatisez la logique personnalisée dans votre flux de travail de documents
{% endembed %}

Créez un script lorsque vous voulez que DocBits applique votre propre règle à chaque document d'un type de document. Les scripts sont écrits en Python ; l'éditeur n'a pas de choix de langage. Vous avez besoin du module **Document Script** (sinon le lien **Scénarios** est absent) et d'un compte administrateur (sinon l'éditeur affiche une carte **No access**). Cette page explique l'éditeur et montre un premier exemple fonctionnel. L'activation et la désactivation des scripts, les versions et l'ordre d'exécution sont traités dans [Activation et gestion des scripts](script-activation-and-management.md).

## Créer un script

1. Ouvrez **Paramètres → Traitement des documents → Types de documents** et sélectionnez **Scénarios** sur la carte du type de document.
2. Cliquez sur **Nouveau** (**New**). L'éditeur de script s'ouvre.
3. Renseignez les champs en haut de l'éditeur :

| Champ | Signification |
| --- | --- |
| **Nom** | Un nom explicite qui décrit l'objectif du script. |
| **Type de document** | Le type de document auquel le script s'applique. |
| **Sous-type de document** | Facultatif. Limite le script à un sous-type de document. |
| **Déclenchement sur** (**Trigger On**) | Quand le script s'exécute, par exemple **After Extraction** ou **Before Validation**. Voir la liste dans [Script](README.md). |
| **Ordre d'exécution** (**Execution order**) | Un nombre entier à partir de 0. Parmi les scripts ayant le **même déclenchement**, les numéros les plus bas s'exécutent d'abord ; les scripts à déclenchements différents s'exécutent dans l'ordre des étapes de traitement, et **All** s'exécute en dernier. |

4. Écrivez le code. Chaque script reçoit le document sous le nom `document_data` ; les fonctions disponibles sont décrites sous [Scripts dans DocBits](scripting-in-docbits/README.md). Un nouveau script démarre avec un modèle. La barre d'outils de l'éditeur propose **Format**, **Undo Unsaved Changes**, **Save**, le chat IA ([Assistant IA dans l'éditeur de scripts](script-ai-assistant.md)) et **Show Version History**.
5. Cliquez sur **Enregistrer** (**Save**).

## Un premier exemple

Ce script convertit des symboles et des mots monétaires en codes ISO. Réglez **Déclenchement sur** sur **After Extraction** et le type de document sur **Facture**.

```python
currency_map = {
    "€": "EUR",
    "EURO": "EUR",
    "$": "USD",
    "£": "GBP"
}
currency_value = get_field_value(document_data, "currency", None)
if currency_value:
    currency_value = currency_value.upper()
    if currency_value in currency_map:
        currency_value = currency_map[currency_value]
    set_field_value(document_data, "currency", currency_value)
```

D'autres exemples figurent dans les [scripts d'exemple](scripting-in-docbits/sample-scripts/README.md).

## Avant de vous fier à un script

Un script actif s'exécute sur chaque nouveau document du type de document. Après l'enregistrement, vérifiez le statut **Actif/Inactif**, testez le script en traitant des documents représentatifs (l'éditeur n'a pas de bouton **Test**) et gardez-le inactif jusqu'à ce que le résultat soit correct. Voir [Tester des scripts](testing-scripts.md).

Pour modifier un script déjà publié, créez un brouillon depuis son historique des versions ; voir [Activation et gestion des scripts](script-activation-and-management.md).
