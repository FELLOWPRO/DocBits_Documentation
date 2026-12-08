# Configuration de la validation et versions acceptées

Cette page explique l'assistant de configuration, les versions XRechnung acceptées et les profils ZUGFeRD / Factur-X acceptés de la page [Validation des factures électroniques](./) (**Paramètres → Traitement des documents → Documents électroniques → E-Invoice Validation**, onglet **Règles et politique**). Seuls les administrateurs de l'organisation peuvent modifier ces paramètres.

Utilisez ces cartes pour décider **quelles factures électroniques vous acceptez** et **avec quelle rigueur DocBits les évalue**. Le faire une fois, au début, évite deux extrêmes : rejeter des factures de fournisseurs que vous voulez conserver, ou laisser passer des factures que votre processus ne sait pas traiter.

## Configuration de la validation

La carte **Configuration de la validation** affiche votre profil de validation actuel et son statut (par exemple **Saved** et _B2G — Public sector receiver_). Cliquez sur **Modifier les réponses** pour lancer l'assistant de configuration. L'assistant comporte deux étapes : **Setup** et **Review**.

À l'étape **Setup**, vous choisissez l'un des cinq profils rapides :

| Profil rapide | Situation métier | Ce qu'il définit |
| --- | --- | --- |
| **B2G — Public sector receiver** | Vous recevez des factures XRechnung en tant qu'organisme public allemand. | Contrôles les plus stricts, accepte les versions XRechnung 2.2 et plus récentes et uniquement le profil XRECHNUNG, bloque les factures non valides et notifie le fournisseur. |
| **B2B Domestic** (par défaut) | Factures interentreprises normales en Allemagne. | Gravités standard (valeurs par défaut KoSIT), accepte XRechnung 2.x et plus récent ainsi que les profils conformes à EN 16931, ne bloque pas. |
| **B2B EU Cross-border** | Factures de fournisseurs d'autres pays de l'UE. | Contrôles d'identification et de TVA plus stricts, contrôles bancaires assouplis (IBAN non allemands), ne bloque pas. |
| **Migration / Testing** | Vous débutez avec les factures électroniques et voulez que les fournisseurs s'adaptent sans perdre de factures. | Chaque infraction n'est qu'un avertissement, rien n'est bloqué. |
| **Custom** | Aucun des profils ci-dessus ne convient. | Part de la base B2B Domestic et vous guide à travers des questions détaillées (format du document, banque, TVA, identification, comportement). |

À l'étape **Review**, vous voyez ce que le validateur appliquera après l'enregistrement : les catégories de règles, les versions et profils acceptés, ainsi que le comportement de blocage et de notification. Sélectionnez **Save & apply** pour l'activer.

{% hint style="warning" %}
L'assistant ne fait pas que définir des gravités. Il **remplace aussi les versions et profils acceptés, le paramètre de blocage et le paramètre de notification du fournisseur**, et il **remplace chaque modification manuelle de gravité** que vous avez effectuée dans le [tableau des règles](validation-rule-severities.md). DocBits affiche un avertissement avant l'enregistrement. Notez d'abord vos modifications manuelles si vous souhaitez pouvoir les rétablir. Les [rapports de validation](validation-report.md) déjà enregistrés ne changent pas.
{% endhint %}

En cas de doute, commencez par **B2B Domestic** (il ne bloque rien) et activez **Blocking** par type de document plus tard, voir [Validation pour chaque type de document](validation-per-document-type.md).

## Versions XRechnung acceptées

La carte **Accepted XRechnung versions** répertorie les versions de XRechnung. Chaque version porte un badge **current**, **deprecated** ou **EOL** (fin de vie), sa date de publication et une remarque. Cochez les versions que vous acceptez et sélectionnez **Save**.

* **Objectif :** écarter les versions que votre processus ou votre ERP ne sait pas traiter, ou qui sont obsolètes.
* **Effet :** une facture dont la version n'est pas cochée est rejetée avant toute autre vérification, avec le code de résultat `VAL-VERSION-NOT-ALLOWED`. Ce contrôle s'applique au type de document Invoice.
* **Correspondance :** les versions sont comparées par numéro majeur et mineur (par exemple 3.0). Une facture XRechnung n'indique pas le numéro de correctif ; cocher `3.0.2` accepte donc aussi les factures de la famille 3.0.
* **Accept all :** accepte toutes les versions, y compris celles ajoutées plus tard. L'enregistrement est immédiat, sans **Save**. C'est la valeur par défaut si vous n'avez jamais configuré de politique.
* **Au moins une entrée :** vous ne pouvez pas enregistrer une sélection vide. Pour tout accepter, utilisez **Accept all**.
* **Les versions préliminaires** telles que 4.0 Preview sont listées mais non cochées. Ne les cochez que pour des tests avec des fournisseurs qui envoient déjà la nouvelle version.
* **Risque :** si vous retirez une version qu'un fournisseur envoie encore, ses factures sont rejetées. Vérifiez votre base de fournisseurs avant de décocher une version **current**.

## Profils ZUGFeRD / Factur-X acceptés

La carte **Accepted ZUGFeRD / Factur-X profiles** fonctionne comme la carte des versions. Les profils décrivent la quantité de données que contient une facture, du minimum à l'étendu :

| Profil | Signification |
| --- | --- |
| **MINIMUM** | Uniquement les données d'en-tête de base. Badge **not EN 16931**. |
| **BASIC WL** | Données d'en-tête sans lignes de facture. Badge **not EN 16931**. |
| **BASIC** | Données d'en-tête et lignes de facture. |
| **EN 16931 / COMFORT** | La norme européenne complète. |
| **EXTENDED** | La norme et des extensions. |
| **XRECHNUNG (CIUS)** | La variante allemande pour le secteur public. |

Un document qui déclare un profil hors de votre sélection est rejeté avec `VAL-PROFILE-NOT-ALLOWED`. Les fichiers XRechnung UBL simples ne sont pas concernés. Sélectionnez **Accept all** ou cochez les profils puis sélectionnez **Save**. Acceptez les profils que vos fournisseurs envoient réellement et que votre processus sait traiter. Les profils marqués **not EN 16931** ne contiennent pas toutes les données de la norme européenne ; les documents de ces profils peuvent donc nécessiter un complément manuel.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-fr-20261104.png" alt="Versions XRechnung acceptées"><figcaption><p>Versions XRechnung acceptées.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-severity-fr-20261104.png" alt="Profils ZUGFeRD et Factur-X acceptés"><figcaption><p>Profils ZUGFeRD et Factur-X acceptés.</p></figcaption></figure>

## Gravités

Chaque règle de validation a une **gravité** qui détermine ce qui se passe lorsqu'elle se déclenche. Les mêmes noms s'affichent dans la carte **What do these severities mean?** de la page :

| Gravité | Effet |
| --- | --- |
| **Fatal error** | Arrête immédiatement la validation. Aucun autre contrôle ne s'exécute. Le blocage du document dépend aussi du paramètre **Blocking** du type de document. |
| **Error** | Le document est rejeté. Les autres résultats du même document sont tout de même affichés, et le fournisseur est notifié si cette option est activée. Avec **Blocking** désactivé pour le type de document, le document n'est pas arrêté. |
| **Warning** | Apparaît dans le rapport de validation, mais le document poursuit normalement le flux. |
| **Information** | Consignée uniquement à titre d'information. Elle ne rejette ni ne bloque le document. |

Suite : [Gravité des règles](validation-rule-severities.md) et [Validation pour chaque type de document](validation-per-document-type.md).
