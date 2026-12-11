# Routage des notifications

<figure><img src="../../../../.gitbook/assets/edoc-notification-routing-20261207-fr.png" alt="Page des voies de notification avec les cinq routes, la section Avancé repliée et les cartes des agents disponibles"><figcaption><p>Voies de notification : les routes, la section Avancé et les agents disponibles.</p></figcaption></figure>

Lorsqu'une facture électronique entrante échoue à la validation, DocBits peut informer le fournisseur du problème. Le **Routage des notifications** vous permet de décider quel agent de notification (un agent AI Workforce qui prépare le message) traite quel type de résultat, afin que, par exemple, les problèmes de données bancaires et de numéro de TVA reçoivent chacun un message adapté.

Ouvrez-le sous **Paramètres** → **Traitement des documents** → **Documents électroniques** → **Actes** (le titre de la page est **Agents de notification de AI Workforce**). Il ne prend effet que si **Valider les factures électroniques entrantes** et **Notifier le fournisseur en cas de rejet** sont activés dans les [paramètres Documents électroniques](README.md).

DocBits retient le préfixe le plus long. Ainsi, `BR-DE-15` prime sur `BR-DE-`. Sans correspondance, l’agent par défaut prend le relais. Trois erreurs d’IBAN confiées au même agent donnent lieu à une seule tâche par validation. Une erreur de TVA confiée à un autre agent crée une tâche distincte.

Le rejet active le blocage. Si vous poursuivez, le rapport conserve les erreurs. La journalisation seule les transforme en avertissements sauf si le contrôle a dû s’arrêter. Elle ne bloque aucune facture et n’avertit pas le fournisseur.

Le rejet manuel enregistre le motif sans envoyer de courriel. Avant de contacter le fournisseur, vérifiez si la validation automatique a déjà déclenché une notification. [Étape suivante et rejet d'un document](validation-rules/validation-next-step-and-reject.md)

## Voies de notification

Choisissez qui gère chaque type de problème de facture. Tout ce qui n'est pas répertorié va à l'agent par défaut :

| Route | Préfixe de code | Résultats couverts |
| ----- | --------------- | ------------------ |
| **Règles métier EN 16931** | `BR-CO-` | Identification du vendeur ([BR-CO-26](https://docs.peppol.eu/poacc/billing/3.0/rules/ubl-tc434/BR-CO-26/)) |
| **Règles commerciales allemandes** | `BR-DE-` | Résultats des règles métier allemandes de XRechnung. |
| **IBAN / chèques de compte bancaire** | `VAL-IBAN-` | Résultats sur les données de paiement (somme de contrôle IBAN, longueur, pays). |
| **TVA** | `VAL-VAT-` | Inclut aussi les restrictions sur les catégories de TVA. |
| **Tout le reste** | `*` | Le recours par défaut pour tout ce qui n'est pas associé ci-dessus. |

Pour chaque route, choisissez l'agent responsable dans le menu déroulant.

* **Objectif :** le menu déroulant détermine quel message le fournisseur reçoit pour ce type de problème.
* **Quand le modifier :** lorsqu'une famille de résultats nécessite un message plus précis que le message générique, par exemple une demande de compte bancaire corrigé pour les résultats IBAN.
* **Enregistrement :** une modification est enregistrée immédiatement dès que vous sélectionnez un agent, et un message de confirmation s'affiche. Il n'y a pas de bouton d'enregistrement séparé.
* **Par défaut :** chaque route utilise la notification au fournisseur par défaut. Choisir **Standard (agent par défaut)** supprime la route : les résultats retombent alors sur l'agent par défaut.
* **Risque :** si une route pointe vers le mauvais agent, les fournisseurs reçoivent un message qui ne correspond pas au problème.

## Avancé (règles de code personnalisées)

La section **Avancé (règles de code personnalisées)** est repliée par défaut. Utilisez-la lorsque les routes ci-dessus sont trop larges, par exemple pour envoyer une seule règle à un agent précis.

1. Dépliez **Avancé (règles de code personnalisées)**.
2. Cliquez sur **Ajouter un itinéraire personnalisé**. La boîte de dialogue **Ajouter un itinéraire** s'ouvre.
3. Sous **S’appliquer à quelles conclusions ?**, choisissez une famille de règles ou une règle unique. Ce n'est que si vous avez besoin d'un préfixe de code absent de la liste que vous activez **Saisissez un préfixe personnalisé (expert)** et saisissez le préfixe.
4. Choisissez l'**Agent**.
5. Laissez **Activé** activé pour que la route prenne effet. Désactivez-le pour conserver la route sans l'utiliser.
6. Cliquez sur **Enregistrer**. Avec **Annuler**, la boîte de dialogue se ferme sans rien enregistrer.

<figure><img src="../../../../.gitbook/assets/edoc-notification-add-route-20261207-fr.png" alt="La boîte de dialogue Ajouter un itinéraire avec S’appliquer à quelles conclusions, l'interrupteur du préfixe personnalisé, Agent et Activé"><figcaption><p>La boîte de dialogue Ajouter un itinéraire, ouverte depuis Avancé (règles de code personnalisées).</p></figcaption></figure>

Une route personnalisée s'applique à tous les résultats dont le code commence par la valeur choisie. Lorsque plusieurs routes correspondent, le préfixe le plus long l'emporte : une route pour une règle unique prévaut donc sur une route de famille. Un `*` final est ignoré, et le préfixe `*` seul correspond à tous les résultats. Sans route personnalisée, la section affiche « Pas d'itinéraires personnalisés. ». Les routes personnalisées peuvent être supprimées de la liste.

{% hint style="warning" %}
Vérifiez l'affectation avant de la modifier : si une route pointe vers le mauvais agent, les fournisseurs reçoivent un message qui ne correspond pas au problème.
{% endhint %}

## Agents disponibles

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-fr.png" alt="Registre des agents disponibles"><figcaption><p>Registre en lecture seule des agents AI Workforce</p></figcaption></figure>

La section **Agents disponibles** est un registre en lecture seule des agents AI Workforce fournis avec votre déploiement. Chaque carte affiche la description de l'agent, le nom technique de la tâche et les préfixes de code de résultat que l'agent gère par défaut :

| Agent | Rôle | Préfixes par défaut |
| ----- | ---- | ------------------- |
| **notification du fournisseur par défaut** | E-mail générique de notification au fournisseur avec le code de la règle, le nom du champ et une courte justification ; l'agent fourre-tout. | `*` |
| **Bot bancaire — Corrections IBAN/BIC** | Modèle pour les résultats de données de paiement ; demande au fournisseur un compte bancaire corrigé avant que la facture puisse être payée. | `VAL-IBAN-` |
| **Bot fiscal — Corrections de TVA/numéro d'identification fiscale** | Explique le format du numéro de TVA propre au pays et demande une correction au fournisseur. | `VAL-VAT-` |
| **Robot de conformité — KoSIT / B2G** | E-mail axé sur la conformité pour les rejets KoSIT XRechnung et EN 16931 Schematron ; renvoie à la règle concernée. | `BR-DE-`, `BR-CO-` |
