# Configurer les délais de traitement des factures

Avec **Invoice processing times**, Company Brain peut expliquer, pour une seule facture, où le temps de traitement est passé : réception, création dans le système, extraction, validation, approbation, export et paiement, chacun avec son nombre de jours. Cette page s'adresse aux **administrateurs**. Vos utilisateurs trouvent des exemples de questions sous [Faire expliquer les délais de traitement des factures dans le chat](invoice-processing-times.md).

La fonction est un commutateur **par organisation** et **désactivée par défaut**.

{% hint style="info" %}
Nous avons mesuré le comportement décrit ici sur notre installation de test DocBits Local le 28 novembre 2026. Le comportement de la fonction avec vos factures et dans votre environnement n'est pas couvert par cette page.
{% endhint %}

## L'activer

1. Ouvrez **Company Brain** → **Settings** et choisissez l'onglet **Organisation**. Seuls les administrateurs voient cet onglet.
2. Faites défiler jusqu'à **Functions**.
3. Activez **Invoice processing times**.

Le paramètre s'applique à toute l'organisation. Dans l'interface allemande, le commutateur s'appelle **Rechnungs-Durchlaufzeiten**.

## Prérequis

* **Les données de facture et l'historique existent dans DocBits.** L'assistant calcule les délais à partir de l'historique du document, des données de la facture et de l'heure d'import. Les étapes pour lesquelles DocBits n'a aucune entrée sont affichées comme « not recorded ». Cela peut concerner l'approbation, l'export et le paiement pour certaines factures.
* **Pour les conditions contractuelles : des contrats dans une base de connaissances.** Une condition telle que le délai de paiement d'un contrat-cadre est **lue par l'assistant dans les contrats** d'une base de connaissances. Elle n'est pas enregistrée sous forme de champ structuré. Pour les factures sans contrat, l'assistant répond « no structured contract » et travaille uniquement avec les données de la facture. Si vos utilisateurs souhaitent comparer les échéances de l'ERP aux conditions contractuelles, téléversez d'abord les contrats dans une base de connaissances. Voir [Tâches et où les trouver](tasks-and-where-to-find-them.md).

## Qui voit quelles factures

La fonction suit la **vue de sous-organisation de l'utilisateur qui pose la question**. Les factures des autres sous-organisations ne sont pas trouvées : l'assistant répond « no invoice found » et n'indique pas si la facture existe. Un utilisateur qui signale « no invoice found » pour une facture existante travaille donc souvent dans une autre sous-organisation.

## Que vérifier après l'activation

1. Posez une question sur **une facture connue** par numéro de facture ou ID de document dans **Chat** avec l'agent **Smart Reasoning**.
2. Comparez chaque étape et ses jours avec l'historique de la facture dans DocBits.
3. Contrôlez une facture sans contrat : vous devriez voir « no structured contract ».
4. Contrôlez une facture avec contrat : si la condition contractuelle et l'échéance de l'ERP diffèrent, l'assistant signale la contradiction.
5. Vérifiez, en tant qu'utilisateur **d'une autre sous-organisation**, que la facture n'est pas trouvée.

## Protection des données

* L'assistant travaille avec les données de facture et l'historique de **votre organisation**, et uniquement pour les factures que l'utilisateur qui pose la question a le droit de voir.
* Les conditions contractuelles sont lues dans des contrats d'une base de connaissances. Vérifiez qui peut ouvrir cette base de connaissances avant d'y déposer des contrats.

## Limites de cette étape

* **Pas de montants.** La fonction explique des délais, pas des sommes. Le montant d'un escompte est absent ; un délai d'escompte manqué ne peut être reconnu qu'à travers les jours.
* **Une facture par question.** Une analyse portant sur de nombreuses factures est prévue et **n'est pas disponible**.
* **Les étapes non enregistrées** apparaissent comme « not recorded ».
* **L'approbateur en tant que personne n'est pas évalué.**
* **Jours calendaires**, arrondis : 8,83 jours d'approbation sont indiqués comme 9 jours.

Voir aussi : [Faire expliquer les délais de traitement des factures dans le chat](invoice-processing-times.md), [Tâches et où les trouver](tasks-and-where-to-find-them.md) et [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md).
