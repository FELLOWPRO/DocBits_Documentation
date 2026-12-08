# Configuration de la validation et versions acceptées

Cette page explique l'assistant de configuration, les versions XRechnung acceptées et les profils ZUGFeRD / Factur-X acceptés de la page [Validation des factures électroniques](./) (**Paramètres → Traitement des documents → Documents électroniques → Validation des factures électroniques**, onglet **Règles et politique**). Seuls les administrateurs de l'organisation peuvent modifier ces paramètres.

Utilisez ces cartes pour décider **quelles factures électroniques vous acceptez** et **avec quelle rigueur DocBits les évalue**. Le faire une fois, au début, évite deux extrêmes : rejeter des factures de fournisseurs que vous voulez conserver, ou laisser passer des factures que votre processus ne sait pas traiter.

## Configuration de la validation

La carte **Configuration de la validation** affiche votre profil de validation actuel et son statut (par exemple **Enregistré** et _B2G — Récepteur du secteur public_). Cliquez sur **Modifier les réponses** pour lancer l'assistant de configuration. L'assistant comporte deux étapes : **Installation** et **Revoir**.

À l'étape **Installation**, vous choisissez l'un des cinq profils rapides :

| Profil rapide | Situation métier | Ce qu'il définit |
| --- | --- | --- |
| **B2G — Récepteur du secteur public** | Vous recevez des factures XRechnung en tant qu'organisme public allemand. | Contrôles les plus stricts, accepte les versions XRechnung 2.2 et plus récentes et uniquement le profil XRECHNUNG, bloque les factures non valides et notifie le fournisseur. |
| **B2B national — Standard allemand B2B** (par défaut) | Factures interentreprises normales en Allemagne. | Gravités standard (valeurs par défaut KoSIT), accepte XRechnung 2.x et plus récent ainsi que les profils conformes à EN 16931, ne bloque pas. |
| **B2B UE transfrontalière** | Factures de fournisseurs d'autres pays de l'UE. | Contrôles d'identification et de TVA plus stricts, contrôles bancaires assouplis (IBAN non allemands), ne bloque pas. |
| **Migration / Tests** | Vous débutez avec les factures électroniques et voulez que les fournisseurs s'adaptent sans perdre de factures. | Chaque infraction n'est qu'un avertissement, rien n'est bloqué. |
| **Personnalisation — répondez aux questions détaillées** | Aucun des profils ci-dessus ne convient. | Part de la base B2B national et vous guide à travers des questions détaillées (format du document, banque, TVA, identification, comportement). |

<figure><img src="../../../../../.gitbook/assets/einvoice-wizard-step1-20261207-fr.png" alt="Étape 1 Installation de l'assistant de validation avec les cinq profils rapides"><figcaption><p>Étape 1 de l'assistant : les cinq profils rapides.</p></figcaption></figure>

À l'étape **Revoir**, vous voyez ce que le validateur appliquera après l'enregistrement : les catégories de règles, les versions et profils acceptés, ainsi que le comportement de blocage et de notification. Sélectionnez **Save & apply** pour l'activer.

{% hint style="warning" %}
L'assistant ne fait pas que définir des gravités. Il **remplace aussi les versions et profils acceptés, le paramètre de blocage et le paramètre de notification du fournisseur**, et il **remplace chaque modification manuelle de gravité** que vous avez effectuée dans le [tableau des règles](validation-rule-severities.md). DocBits affiche un avertissement avant l'enregistrement. Notez d'abord vos modifications manuelles si vous souhaitez pouvoir les rétablir. Les [rapports de validation](validation-report.md) déjà enregistrés ne changent pas.
{% endhint %}

En cas de doute, commencez par **B2B national** (il ne bloque rien) et activez **Blocage** par type de document plus tard, voir [Validation pour chaque type de document](validation-per-document-type.md).

## Versions XRechnung acceptées

La carte **Versions XRechnung acceptées** répertorie les versions de XRechnung. Chaque version porte un badge **actuel**, **obsolète** ou **fin de vie**, sa date de publication et une remarque. Cochez les versions que vous acceptez et sélectionnez **Enregistrer**.

* **Objectif :** écarter les versions que votre processus ou votre ERP ne sait pas traiter, ou qui sont obsolètes.
* **Effet :** une facture dont la version n'est pas cochée est rejetée avant toute autre vérification, avec le code de résultat `VAL-VERSION-NOT-ALLOWED`. Ce contrôle s'applique au type de document Invoice.
* **Correspondance :** les versions sont comparées par numéro majeur et mineur (par exemple 3.0). Une facture XRechnung n'indique pas le numéro de correctif ; cocher `3.0.2` accepte donc aussi les factures de la famille 3.0.
* **Accepter tout :** accepte toutes les versions, y compris celles ajoutées plus tard. L'enregistrement est immédiat, sans **Enregistrer**. C'est la valeur par défaut si vous n'avez jamais configuré de politique.
* **Au moins une entrée :** vous ne pouvez pas enregistrer une sélection vide. Pour tout accepter, utilisez **Accepter tout**.
* **Les versions préliminaires** telles que 4.0 Preview sont listées mais non cochées. Ne les cochez que pour des tests avec des fournisseurs qui envoient déjà la nouvelle version.
* **Risque :** si vous retirez une version qu'un fournisseur envoie encore, ses factures sont rejetées. Vérifiez votre base de fournisseurs avant de décocher une version **current**.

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

Un document qui déclare un profil hors de votre sélection est rejeté avec `VAL-PROFILE-NOT-ALLOWED`. Les fichiers XRechnung UBL simples ne sont pas concernés. Sélectionnez **Accepter tout** ou cochez les profils puis sélectionnez **Enregistrer**. Acceptez les profils que vos fournisseurs envoient réellement et que votre processus sait traiter. Les profils marqués **non EN 16931** ne contiennent pas toutes les données de la norme européenne ; les documents de ces profils peuvent donc nécessiter un complément manuel.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-20261207-fr.png" alt="La carte Configuration de la validation et la carte Versions XRechnung acceptées avec les cases des versions"><figcaption><p>Versions XRechnung acceptées.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-20261207-fr.png" alt="La carte Profils ZUGFeRD / Factur-X acceptés avec les cases des profils"><figcaption><p>Profils ZUGFeRD et Factur-X acceptés.</p></figcaption></figure>

## Gravités

Chaque règle de validation a une **gravité** qui détermine ce qui se passe lorsqu'elle se déclenche. Les mêmes noms s'affichent dans la carte **Que signifient ces niveaux de gravité ?** de la page :

| Gravité | Effet |
| --- | --- |
| **Erreur fatale** | Arrête immédiatement la validation. Aucun autre contrôle ne s'exécute. Le blocage du document dépend aussi du paramètre **Blocage** du type de document. |
| **Erreur** | Le document est rejeté. Les autres résultats du même document sont tout de même affichés, et le fournisseur est notifié si cette option est activée. Avec **Blocage** désactivé pour le type de document, le document n'est pas arrêté. |
| **Avertissement** | Apparaît dans le rapport de validation, mais le document poursuit normalement le flux. |
| **Information** | Consignée uniquement à titre d'information. Elle ne rejette ni ne bloque le document. |

Suite : [Gravité des règles](validation-rule-severities.md) et [Validation pour chaque type de document](validation-per-document-type.md).
