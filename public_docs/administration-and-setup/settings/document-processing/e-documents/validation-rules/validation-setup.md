# Configuration de la validation et versions acceptées

Cette page explique l'assistant de configuration, les versions XRechnung acceptées et les profils acceptés de la page [Validation des factures électroniques](./). Seuls les administrateurs de l'organisation peuvent modifier ces paramètres.

## Configuration de la validation

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-fr-20261104.png" alt="Versions XRechnung acceptées"><figcaption><p>Versions XRechnung acceptées. Dans cette version, certains textes de l’interface peuvent encore être en anglais ou mal traduits. Le guide explique leur sens ; les captures montrent l’interface sans modification.</p></figcaption></figure>

La carte **Validation Setup** affiche votre profil de validation actuel : le résultat de l'assistant de configuration, par exemple *B2G — Public Sector Receiver* (factures de fournisseurs adressées à des autorités publiques). Cliquez sur **Edit answers** pour relancer l'assistant. L'assistant pose des questions sur votre situation, par exemple si vous recevez des factures en tant que client du secteur public ou d'entreprise, et définit à partir des réponses la norme par rapport à laquelle vos factures sont validées.

## Versions XRechnung acceptées

La liste **Accepted XRechnung versions** répertorie chaque version de XRechnung. Cochez les versions que vous acceptez. Une facture dont la version n'est pas cochée est rejetée avant toute autre vérification, avec le code de résultat `VAL-VERSION-NOT-ALLOWED`. Si aucune version n’est cochée, le filtre est désactivé et toutes les versions sont acceptées. Chaque version est étiquetée **current**, **deprecated** ou **EOL** avec sa date de publication.

## Profils acceptés

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-severity-fr-20261104.png" alt="Profils ZUGFeRD et Factur-X acceptés"><figcaption><p>Profils ZUGFeRD et Factur-X acceptés. Dans cette version, certains textes de l’interface peuvent encore être en anglais ou mal traduits. Le guide explique leur sens ; les captures montrent l’interface sans modification.</p></figcaption></figure>

Choisissez les **profils** que vous acceptez (BASIC WL, BASIC, EN 16931 / COMFORT, EXTENDED, XRECHNUNG (CIUS)) à l'aide de **Accept all** / **Clear**, puis **Save**.

Les profils décrivent la quantité de données que contient une facture électronique, du minimum (BASIC WL) à l'étendu (EXTENDED). Acceptez les profils que vos fournisseurs envoient réellement et que votre processus sait traiter, et décochez les autres.

## Gravités

Chaque règle de validation a une **gravité** qui détermine ce qui se passe lorsqu'elle se déclenche :

| Gravité | Effet |
|---------|-------|
| **FATAL** | L'erreur est si grave que les contrôles suivants sont impossibles ; DocBits arrête donc l’étape de validation en cours. Le blocage du traitement dépend aussi de **Blocking** pour le type de document. |
| **ERROR** | Une erreur de validation. Si **Blocking** est activé, le document passe au statut **Error**. Cela est distinct de l’action manuelle **Reject document**. |
| **WARNING** | Apparaît dans le rapport de validation, mais le document poursuit normalement le flux. |
| **INFO** | Une information dans le rapport de validation. Elle ne bloque pas le document. |

### Ce que modifie l'assistant

La carte **Validation Setup** ouvre le même assistant avec **Edit answers**. L'assistant **remplace l'ensemble des modifications de gravité des règles** de votre organisation, y compris chaque surcharge effectuée dans le [tableau des règles](validation-rule-severities.md). DocBits vous avertit avant l'enregistrement. Vérifiez attentivement l'étape **Review and apply** et notez d'abord vos surcharges si vous souhaitez pouvoir les rétablir.

Suite : [Gravité des règles](validation-rule-severities.md) et [Validation pour chaque type de document](validation-per-document-type.md).
