# Company Brain pour le juridique et les contrats

Quels contrats une partie détient-elle, quand se terminent-ils, et que dit la clause 7 ? La réponse est accompagnée de l'endroit où figure l'information dans le contrat, et le service des contrats la vérifie à cet endroit.

{% hint style="info" %}
Les exemples de cette page utilisent des **données de démonstration inventées** : dix contrats fictifs. Les noms d'entreprises, les numéros de contrat et les dates sont inventés.
{% endhint %}

## Ce que le modèle fournit

Un administrateur active le modèle sous **Company Brain** → **Settings** → **Organisation** → **Industry templates**. Voir [Administration](../administration.md). La carte affiche alors « On · 3 agents · 3 knowledge bases ».

**Bases de connaissances** (vous y téléversez vos documents) :

* Contracts and amendments (allemand : Verträge und Nachträge) : contrats signés ou approuvés. Téléversez uniquement les versions finales, pas de projets. Cette base de connaissances construit le graphe de connaissances avec les parties au contrat, la durée et le délai de préavis.
* Notices and correspondence (allemand : Kündigungen und Schriftverkehr) : résiliations, rappels et courriers relatifs aux contrats. Indiquez le numéro de contrat, la date et l'expéditeur dans le nom du fichier ou à la première ligne.
* Contract templates and policies (allemand : Vertragsmuster und Richtlinien) : modèles, modules de clauses et directives internes, avec un numéro de version. Un modèle ne s'applique que lorsqu'un contrat y renvoie.

**Agents** (vous en choisissez un dans Chat) :

* Contract parties (allemand : Vertragsparteien-Auskunft) : qui est partie à quel contrat, et quels contrats une partie détient. Il utilise le graphe de connaissances et indique la source.
* Clause lookup (allemand : Klausel-Auskunft) : trouve des clauses dans les contrats et les modèles et les cite mot pour mot avec la section et le document. Le contrat prime sur le modèle. Il ne fournit aucune interprétation.
* Contract deadline watch (allemand : Fristenwächter Verträge) : indique la fin de la durée et le délai de préavis uniquement d'après le contrat. Chaque lundi à 07:00, il liste les contrats qui se terminent dans les 90 prochains jours et signale les contrats que la correspondance a déjà résiliés. L'automatisation est créée avec l'état **En pause**. Voir [Automatisations](../automations.md).

Les noms et les descriptions sont créés dans la langue de la personne qui active le modèle.

## Activer d'abord le graphe de connaissances

La base de connaissances **Contracts and amendments** construit un graphe de connaissances. Pour cela, un administrateur doit activer la fonction **Knowledge graph** sous **Company Brain** → **Settings** → **Organisation** → **Functions**. Voir [Graphe de connaissances](../knowledge-graph.md).

* Le graphe n'est construit qu'à partir des documents lus après l'activation de la fonction. Téléversez de nouveau les contrats déjà présents dans DocBits.
* Sans la fonction, l'agent **Contract parties** n'a aucun graphe à interroger. Activez la fonction avant de téléverser les contrats.
* Les dates sont enregistrées au format année-mois-jour, afin de pouvoir trier et filtrer les échéances.
* Un contrat sans date de fin n'a pas d'entrée « se termine le » dans le graphe.

## Exemples de questions issues du jeu de démonstration

Le modèle est fourni avec dix contrats fictifs (contrats de bail, de maintenance, de fourniture cadre, de licence logicielle, de prestation de services, de crédit-bail, de confidentialité, d'assurance, de coopération et de conseil) et un fichier de résultats attendus.

| Question | Réponse attendue |
| --- | --- |
| Quels contrats arrivent à échéance en 2027 ? (Contract deadline watch) | Cinq sur dix : les contrats de bail, de maintenance, de licence logicielle, d'assurance et de coopération. |
| Dans quels contrats Feldmark Getränke KG est-elle partie ? (Contract parties) | Cinq contrats : bail, maintenance, fourniture cadre, crédit-bail et assurance. |
| Qui sont les parties du contrat de coopération KV-2026-019 ? (Contract parties) | Trois : Nordlicht Lagerhaus GmbH, Rollgut Leasing AG et Spedition Wiesengrund GmbH. |
| Quand le contrat de conseil BV-2026-061 prend-il fin ? (Contract deadline watch) | Durée indéterminée. Les documents ne contiennent aucune date de fin. |

Les réponses sont les valeurs écrites dans les documents de test. Un test d'acceptation complet de ces questions n'est pas encore terminé.

<!-- Belegstand: Erwartungen aus docbits/templates/recht/testdocs/erwartungen.yaml (Fragen R1 bis R4). Abnahmelauf (Parteien-Recall >= 0,9, Enddatum exakt bei >= 8 von 9) steht aus (Gate G6 der Video-Skripte). Nach der Abnahme den letzten Satz ersetzen. -->

## Ce qui reste à votre charge

* **Vérifier :** chaque réponse indique sa source. Ouvrez-la et lisez la clause avant d'agir. Si une information ne figure pas dans vos documents, l'agent répond « pas dans les documents ».
* **Contrôler :** le modèle est désactivé tant que votre administrateur ne l'active pas. Le désactiver supprime les agents. Vos documents et vos bases de connaissances restent.
* **Séparer :** les documents et les réponses sont séparés par organisation.
* **Décider :** les agents consultent et comparent. Ils ne donnent **aucun conseil juridique**. La dernière date possible de résiliation n'est pas calculée : les agents indiquent la fin de la durée et le délai de préavis d'après le contrat et renvoient aux conditions du contrat. Le service juridique décide.
* **Liste des échéances :** la liste hebdomadaire est une présélection automatique, pas une liste complète des échéances.

## Non testé avec le jeu de démonstration

Seul un pilote avec vos propres contrats permettra d'évaluer le fonctionnement du modèle, par exemple avec de longs contrats, des numérisations, de l'écriture manuscrite ou des avenants à la formulation inhabituelle. Voir [Ce qu'il peut et ne peut pas faire](../what-it-can-and-cannot-do.md).
