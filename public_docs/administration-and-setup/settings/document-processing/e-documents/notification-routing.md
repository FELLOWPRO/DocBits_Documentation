# Routage des notifications

<figure><img src="../../../../.gitbook/assets/einvoice-notification-routing-fr.png" alt="Routes de notification"><figcaption><p>Association des résultats de validation aux agents</p></figcaption></figure>

Lorsqu'une facture électronique entrante échoue à la validation, DocBits peut informer le fournisseur du problème. Le **Routage des notifications** vous permet de décider quel agent de notification (un agent AI Workforce qui prépare le message) traite quel type de résultat, afin que, par exemple, les problèmes de données bancaires et de numéro de TVA reçoivent chacun un message adapté.

Ouvrez-le sous **Paramètres** → **Traitement des documents** → **Documents électroniques** → **Routage des notifications**. Il ne prend effet que si **Valider les factures électroniques entrantes** est activé dans les [paramètres Documents électroniques](README.md).

Chaque résultat bloquant déclenche exactement un agent : celui dont le préfixe du code de résultat correspond le plus précisément (le préfixe correspondant le plus long). Par exemple, un code de résultat qui commence par un préfixe de règle métier allemande est traité par la route **Règles métier allemandes**. Un résultat qui ne correspond à aucune route va à l'agent de notification au fournisseur par défaut.

## Routes de notification

Choisissez qui gère chaque type de problème de facture. Tout ce qui n'est pas répertorié va à l'agent par défaut :

| Route | Résultats couverts |
|-------|--------------------|
| **Règles métier colombiennes** | Résultats des règles métier propres à la Colombie. |
| **Règles métier allemandes** | Résultats des règles métier propres à l'Allemagne. |
| **Vérifications IBAN / compte bancaire** | Résultats sur les données de paiement (somme de contrôle IBAN, longueur, pays). |
| **Vérifications du numéro de TVA** | Résultats sur le format du numéro de TVA. |
| **Tout le reste** | Le recours par défaut pour tout ce qui n'est pas associé ci-dessus. |

Pour chaque route, choisissez l'agent responsable dans le menu déroulant. **Avancé (règles de code personnalisées)** permet d'acheminer selon un code de résultat exact lorsque vous avez besoin d'un contrôle plus fin que les routes ci-dessus.

{% hint style="warning" %}
Vérifiez l'affectation avant de la modifier : si une route pointe vers le mauvais agent, les fournisseurs reçoivent un message qui ne correspond pas au problème.
{% endhint %}

## Agents disponibles

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-fr.png" alt="Registre des agents disponibles"><figcaption><p>Registre en lecture seule des agents AI Workforce</p></figcaption></figure>

La section **Agents disponibles** est un registre en lecture seule des agents AI Workforce fournis avec votre déploiement, par exemple :

| Agent | Rôle |
|-------|------|
| **Notification fournisseur par défaut** | E-mail générique de notification au fournisseur ; l'agent fourre-tout lorsqu'aucun agent plus spécifique ne correspond. |
| **Banking Bot** | Modèle spécialisé pour les résultats de données de paiement (corrections IBAN/BIC). |
| **Tax Bot** | Notification au fournisseur spécifique au numéro de TVA. |
| **Compliance Bot** | Agent de notification pour les résultats liés à la conformité. |

Chaque agent affiche aussi les préfixes de code de résultat qu'il gère par défaut.
