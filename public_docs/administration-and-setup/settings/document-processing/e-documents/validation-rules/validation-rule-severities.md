# Gravité des règles

Chaque règle de validation a une gravité. Vous pouvez modifier la gravité de chaque règle pour votre organisation, par exemple pour tolérer un défaut de mise en forme mineur d'un bon fournisseur. Cette page fait partie de [Validation des factures électroniques](./). Seuls les administrateurs de l'organisation peuvent modifier les gravités.

<figure><img src="../../../../../.gitbook/assets/einvoice-rule-table-fr.png" alt="Le tableau complet des règles avec le réglage de gravité par règle"><figcaption><p>Le tableau complet des règles avec le réglage de gravité par règle</p></figcaption></figure>

## Le tableau des règles

Le tableau des règles, en bas de l'onglet **Règles et politique**, répertorie toutes les règles de validation (plus de 1 600). Limitez-le avec les filtres :

| Filtre | Utilisation |
| --- | --- |
| **Check level** | Le groupe de contrôles auquel appartient une règle, par exemple _PDF format L0_. |
| **Profile** | Le profil de facture électronique auquel la règle s'applique. |
| **Version** | La version de la norme à laquelle la règle s'applique. |
| **Search code or field** | Trouver une règle par son code ou par le champ de facture qu'elle contrôle. |

Chaque ligne affiche **Check Level**, **Code**, **Profile**, **Version**, **Field** et la **Severity**. Ouvrez la flèche **Details** au début de la ligne pour lire ce que la règle contrôle.

## Modifier une gravité

Sélectionnez une nouvelle valeur dans le menu déroulant **Severity** de la règle. Les options sont **Fatal error**, **Error**, **Warning** et **Information**. Sous le menu déroulant, le tableau affiche la gravité **Default** de la règle, afin que vous voyiez toujours la valeur à laquelle vous reviendriez.

* **Objectif :** adapter la rigueur de règles individuelles à votre processus et à vos fournisseurs.
* **Effet :** la modification ne s'applique qu'à votre organisation et aux nouveaux contrôles. Par exemple, rétrograder une règle de **Error** à **Warning** signifie qu'un résultat de cette règle n'arrête plus le document ; il apparaît seulement dans le rapport de validation. Les rapports déjà enregistrés ne changent pas.
* **Niveau minimal :** certaines règles ne peuvent pas descendre sous **Fatal error** ou **Error**. Le tableau affiche alors l'indication « Minimum level Fatal error/Error: a lower level would let an unchecked document count as valid. ». Ces règles arrêtent le contrôle lui-même ; un niveau inférieur laisserait donc passer un document qui n'a pas été contrôlé.
* **Par défaut :** les gravités définies par les normes. Chaque règle modifiée est consignée dans le [journal des modifications](validation-change-log.md).

## Réinitialisation

Le lien rouge **Reset all rule adjustments (n)** au-dessus du tableau remet chaque règle modifiée à sa valeur par défaut. `n` est le nombre de règles que vous avez modifiées. Utilisez-le si les paramètres sont devenus confus. Les ajustements supprimés apparaissent dans le [journal des modifications](validation-change-log.md) avec l'action **Override removed**.

{% hint style="warning" %}
Ne rétrogradez une règle que si vous êtes certain que le résultat est sans conséquence pour votre processus. Les règles proviennent des normes officielles. Si vous abaissez la gravité d'une règle, les factures qui enfreignent la norme sont acceptées, ce qui peut compter si la facture doit être juridiquement valable, par exemple à des fins fiscales.
{% endhint %}

## Signification des gravités

La signification de **Fatal error**, **Error**, **Warning** et **Information** est expliquée sur [Configuration de la validation et versions acceptées](validation-setup.md#gravites) et dans la carte **What do these severities mean?** de la page. Une gravité modifiée apparaît aussi dans le [rapport de validation](validation-report.md) dans la colonne **Your organisation**.

Remarque : relancer l'assistant de configuration [remplace toutes les modifications manuelles de gravité](validation-setup.md#configuration-de-la-validation).
