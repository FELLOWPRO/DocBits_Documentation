# Routage des notifications

<figure><img src="../../../../.gitbook/assets/einvoice-notification-routing-fr.png" alt="Routes de notification"><figcaption><p>Association des résultats de validation aux agents</p></figcaption></figure>

Lorsqu'une facture électronique entrante échoue à la validation, DocBits peut informer le fournisseur du problème. Le **Routage des notifications** vous permet de décider quel agent de notification (un agent AI Workforce qui prépare le message) traite quel type de résultat, afin que, par exemple, les problèmes de données bancaires et de numéro de TVA reçoivent chacun un message adapté.

Ouvrez-le sous **Paramètres** → **Traitement des documents** → **Documents électroniques** → **Actes** (le titre de la page est **Routage des notifications**). Il ne prend effet que si **Valider les factures électroniques entrantes** et **Notifier le fournisseur en cas de rejet** sont activés dans les [paramètres Documents électroniques](README.md).

Chaque résultat bloquant (gravité erreur ou fatale) déclenche exactement un agent : celui dont le préfixe du code de résultat correspond le plus précisément (le préfixe correspondant le plus long). Par exemple, un résultat avec le code `BR-DE-15` est traité par la route **Règles métier allemandes** (préfixe `BR-DE-`). Un résultat qui ne correspond à aucune route va à l'agent de notification au fournisseur par défaut ; les organisations qui ne configurent rien conservent donc l'e-mail standard au fournisseur.

## Routes de notification

Choisissez qui gère chaque type de problème de facture. Tout ce qui n'est pas répertorié va à l'agent par défaut :

| Route | Préfixe de code | Résultats couverts |
| ----- | --------------- | ------------------ |
| **Règles métier colombiennes** | `BR-CO-` | Résultats de règles métier avec le préfixe `BR-CO-`. |
| **Règles métier allemandes** | `BR-DE-` | Résultats des règles métier allemandes de XRechnung. |
| **Vérifications IBAN / compte bancaire** | `VAL-IBAN-` | Résultats sur les données de paiement (somme de contrôle IBAN, longueur, pays). |
| **Vérifications du numéro de TVA** | `VAL-VAT-` | Résultats sur le format du numéro de TVA. |
| **Tout le reste** | `*` | Le recours par défaut pour tout ce qui n'est pas associé ci-dessus. |

Pour chaque route, choisissez l'agent responsable dans le menu déroulant.

* **Objectif :** le menu déroulant détermine quel message le fournisseur reçoit pour ce type de problème.
* **Quand le modifier :** lorsqu'une famille de résultats nécessite un message plus précis que le message générique, par exemple une demande de compte bancaire corrigé pour les résultats IBAN.
* **Enregistrement :** une modification est enregistrée immédiatement dès que vous sélectionnez un agent, et un message de confirmation s'affiche. Il n'y a pas de bouton d'enregistrement séparé.
* **Par défaut :** chaque route utilise la notification au fournisseur par défaut. Choisir **Standard (default agent)** supprime la route : les résultats retombent alors sur l'agent par défaut.
* **Risque :** si une route pointe vers le mauvais agent, les fournisseurs reçoivent un message qui ne correspond pas au problème.

## Avancé (règles de code personnalisées)

La section **Avancé (règles de code personnalisées)** est repliée par défaut. Utilisez-la lorsque les routes ci-dessus sont trop larges, par exemple pour envoyer une seule règle à un agent précis.

1. Dépliez **Avancé (règles de code personnalisées)**.
2. Cliquez sur **Add custom route**.
3. Sous **What does this route apply to?**, choisissez une famille de règles ou une règle unique. Ce n'est que si vous avez besoin d'un préfixe de code absent de la liste que vous activez **Enter custom prefix (expert)** et saisissez le préfixe.
4. Choisissez l'**Agent**.
5. Laissez **Active** activé pour que la route prenne effet. Désactivez-le pour conserver la route sans l'utiliser.
6. Cliquez sur **Save**.

Une route personnalisée s'applique à tous les résultats dont le code commence par la valeur choisie. Lorsque plusieurs routes correspondent, le préfixe le plus long l'emporte : une route pour une règle unique prévaut donc sur une route de famille. Un `*` final est ignoré, et le préfixe `*` seul correspond à tous les résultats. Sans route personnalisée, la section affiche « No custom routes. ». Les routes personnalisées peuvent être supprimées de la liste.

{% hint style="warning" %}
Vérifiez l'affectation avant de la modifier : si une route pointe vers le mauvais agent, les fournisseurs reçoivent un message qui ne correspond pas au problème.
{% endhint %}

## Agents disponibles

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-fr.png" alt="Registre des agents disponibles"><figcaption><p>Registre en lecture seule des agents AI Workforce</p></figcaption></figure>

La section **Agents disponibles** est un registre en lecture seule des agents AI Workforce fournis avec votre déploiement. Chaque carte affiche la description de l'agent, le nom technique de la tâche et les préfixes de code de résultat que l'agent gère par défaut :

| Agent | Rôle | Préfixes par défaut |
| ----- | ---- | ------------------- |
| **Default supplier notification** | E-mail générique de notification au fournisseur avec le code de la règle, le nom du champ et une courte justification ; l'agent fourre-tout. | `*` |
| **Banking Bot - IBAN/BIC corrections** | Modèle pour les résultats de données de paiement ; demande au fournisseur un compte bancaire corrigé avant que la facture puisse être payée. | `VAL-IBAN-` |
| **Tax Bot - VAT/tax-ID corrections** | Explique le format du numéro de TVA propre au pays et demande une correction au fournisseur. | `VAL-VAT-` |
| **Compliance Bot - KoSIT / B2G** | E-mail axé sur la conformité pour les rejets KoSIT XRechnung et EN 16931 Schematron ; renvoie à la règle concernée. | `BR-DE-`, `BR-CO-` |
