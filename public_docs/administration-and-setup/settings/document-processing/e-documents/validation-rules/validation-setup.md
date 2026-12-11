# Configuration de la validation et versions acceptées

Cette page explique l'assistant de configuration, les versions XRechnung acceptées et les profils ZUGFeRD / Factur-X acceptés de la page [Validation des factures électroniques](./) (**Paramètres → Traitement des documents → Documents électroniques → Validation des factures électroniques**, onglet **Règles et politique**). Seuls les administrateurs de l'organisation peuvent modifier ces paramètres.

[Les douze questions de l’assistant de validation](validation-questions.md)

## Configuration de la validation

La carte **Configuration de la validation** affiche votre profil de validation actuel et son statut (par exemple **Enregistré** et _B2G — Récepteur du secteur public_). Cliquez sur **Modifier les réponses** pour lancer l'assistant de configuration. L'assistant comporte deux étapes : **Installation** et **Revoir**.

À l'étape **Installation**, vous choisissez l'un des cinq profils rapides :

| Profil rapide | Situation métier | Ce qu'il définit |
| --- | --- | --- |
| **B2G — Récepteur du secteur public** | Vous recevez des factures XRechnung en tant qu'organisme public allemand. | XRechnung 2.2, 2.3, 3.0 · XRECHNUNG. Blocage et notifications activés. |
| **B2B national — Standard allemand B2B** (par défaut) | Factures interentreprises normales en Allemagne. | XRechnung 2.0–2.3, 3.0 · BASIC, EN 16931, EXTENDED, XRECHNUNG. Blocage désactivé. |
| **B2B UE transfrontalière** | Factures de fournisseurs d'autres pays de l'UE. | Contrôles d'identification et de TVA plus stricts, contrôles bancaires assouplis (IBAN non allemands), ne bloque pas. |
| **Migration / Tests** | Vous débutez avec les factures électroniques et voulez que les fournisseurs s'adaptent sans perdre de factures. | Consultez le rapport pendant que le traitement se poursuit. |
| **Personnalisation — répondez aux questions détaillées** | Aucun des profils ci-dessus ne convient. | Part de la base B2B national et vous guide à travers des questions détaillées (format du document, banque, TVA, identification, comportement). |

<figure><img src="../../../../../.gitbook/assets/einvoice-wizard-step1-20261207-fr.png" alt="Étape 1 Installation de l'assistant de validation avec les cinq profils rapides"><figcaption><p>Étape 1 de l'assistant : les cinq profils rapides.</p></figcaption></figure>

À l'étape **Revoir**, vous voyez ce que le validateur appliquera après l'enregistrement : les catégories de règles, les versions et profils acceptés, ainsi que le comportement de blocage et de notification. Sélectionnez **Save & apply** pour l'activer.

{% hint style="warning" %}
L’assistant conserve les niveaux de gravité modifiés manuellement. Avant d’enregistrer, vérifiez les versions, les profils, le blocage et les notifications. Les rapports existants restent inchangés. [Gravité des règles](validation-rule-severities.md)
{% endhint %}

En cas de doute, commencez par **B2B national** (il ne bloque rien) et activez **Blocage** par type de document plus tard, voir [Validation pour chaque type de document](validation-per-document-type.md).

## Versions XRechnung acceptées

La carte **Versions XRechnung acceptées** répertorie les versions de XRechnung. Chaque version porte un badge **actuel**, **obsolète** ou **fin de vie**, sa date de publication et une remarque. Cochez les versions que vous acceptez et sélectionnez **Enregistrer**.

* **Objectif :** écarter les versions que votre processus ou votre ERP ne sait pas traiter, ou qui sont obsolètes.
* `VAL-VERSION-NOT-ALLOWED`. Sélectionnez les versions de vos fournisseurs. Si la version est exclue, la validation s’arrête avant le contrôle du schéma.
* Sélectionner `3.0.2` couvre la famille `3.0`.
* **Accepter tout :** accepte toutes les versions, y compris celles ajoutées plus tard. L'enregistrement est immédiat, sans **Enregistrer**. C'est la valeur par défaut si vous n'avez jamais configuré de politique.
* **Au moins une entrée :** vous ne pouvez pas enregistrer une sélection vide. Pour tout accepter, utilisez **Accepter tout**.
* Réservez 4.0 Preview aux essais. Le code `VAL-VERSION-NO-BUNDLE` signifie que DocBits n’a vérifié ni le schéma ni les règles métier. [Codes du rapport de validation](validation-findings.md)

## Profils ZUGFeRD / Factur-X acceptés

La carte **Profils ZUGFeRD / Factur-X acceptés** fonctionne comme la carte des versions. Les profils décrivent la quantité de données que contient une facture, du minimum à l'étendu :

| Profil | Signification |
| --- | --- |
| **MINIMUM** | Uniquement les données d'en-tête de base. Badge **non EN 16931**. |
| **BASIC WL** | Données d'en-tête sans lignes de facture. Badge **non EN 16931**. |
| **BASIC** | Données d'en-tête et lignes de facture. |
| **EN 16931 / COMFORT** | La norme européenne complète. |
| **EXTENDED** | La norme et des extensions. |
| **XRECHNUNG (CIUS)** | La variante allemande pour le secteur public. |

Un profil exclu entraîne `VAL-PROFILE-NOT-ALLOWED`. Ce choix ne concerne pas les fichiers XRechnung UBL.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-20261207-fr.png" alt="La carte Configuration de la validation et la carte Versions XRechnung acceptées avec les cases des versions"><figcaption><p>Versions XRechnung acceptées.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-20261207-fr.png" alt="La carte Profils ZUGFeRD / Factur-X acceptés avec les cases des profils"><figcaption><p>Profils ZUGFeRD et Factur-X acceptés.</p></figcaption></figure>

## Gravités

Chaque règle de validation a une **gravité** qui détermine ce qui se passe lorsqu'elle se déclenche. Les mêmes noms s'affichent dans la carte **Que signifient ces niveaux de gravité ?** de la page :

| Gravité | Effet |
| --- | --- |
| **Erreur fatale** | Arrête immédiatement la validation. Aucun autre contrôle ne s'exécute. Le blocage du document dépend aussi du paramètre **Blocage** du type de document. |
| **Erreur** | Si le traitement continue malgré une erreur dans le rapport, vérifiez l’option **Blocage** du type de document. Quand elle est désactivée, DocBits enregistre l’erreur et poursuit le traitement. |
| **Avertissement** | Apparaît dans le rapport de validation, mais le document poursuit normalement le flux. |
| **Information** | Consignée uniquement à titre d'information. Elle ne rejette ni ne bloque le document. |

Suite : [Gravité des règles](validation-rule-severities.md) et [Validation pour chaque type de document](validation-per-document-type.md).
