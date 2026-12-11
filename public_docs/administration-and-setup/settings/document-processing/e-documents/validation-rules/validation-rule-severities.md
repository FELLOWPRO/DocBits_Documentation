# Gravité des règles

Chaque règle de validation a une gravité. Vous pouvez modifier la gravité de chaque règle pour votre organisation, par exemple pour tolérer un défaut de mise en forme mineur d'un bon fournisseur. Cette page fait partie de [Validation des factures électroniques](./). Seuls les administrateurs de l'organisation peuvent modifier les gravités.

<figure><img src="../../../../../.gitbook/assets/einvoice-severity-legend-20261207-fr.png" alt="La carte Que signifient ces niveaux de gravité suivie du tableau des règles avec les filtres, le lien de réinitialisation et la liste Gravité par règle"><figcaption><p>L'explication des niveaux de gravité et le tableau des règles avec une liste Gravité par règle.</p></figcaption></figure>

## Le tableau des règles

Le tableau des règles, en bas de l'onglet **Règles et politique**, répertorie toutes les règles de validation (plus de 1 600). Limitez-le avec les filtres :

| Filtre | Utilisation |
| --- | --- |
| **Niveau de vérification** | Le groupe de contrôles auquel appartient une règle, par exemple _Format PDF L0_. |
| **Profil** | Le profil de facture électronique auquel la règle s'applique. |
| **Version** | La version de la norme à laquelle la règle s'applique. |
| **Code ou champ de recherche** | Trouver une règle par son code ou par le champ de facture qu'elle contrôle. |

Chaque ligne affiche **Niveau De Vérification**, **Code**, **Profil**, **Version**, **Champ** et la **Gravité**. Ouvrez la flèche **Détails** au début de la ligne pour lire ce que la règle contrôle.

## Modifier une gravité

Sélectionnez une nouvelle valeur dans le menu déroulant **Gravité** de la règle. Les options sont **Erreur fatale**, **Erreur**, **Avertissement** et **Information**. Sous le menu déroulant, le tableau affiche la gravité **Default** de la règle, afin que vous voyiez toujours la valeur à laquelle vous reviendriez.

* **Objectif :** adapter la rigueur de règles individuelles à votre processus et à vos fournisseurs.
* **Effet :** la modification ne s'applique qu'à votre organisation et aux nouveaux contrôles. Par exemple, rétrograder une règle de **Erreur** à **Avertissement** signifie qu'un résultat de cette règle n'arrête plus le document ; il apparaît seulement dans le rapport de validation. Les rapports déjà enregistrés ne changent pas.
* **Niveau minimal :** certaines règles ne peuvent pas descendre sous **Erreur fatale** ou **Erreur**. Le tableau affiche alors l'indication « Niveau minimum Erreur fatale : un niveau inférieur permettrait à un nombre de documents non vérifiés d'être valide. ». Ces règles arrêtent le contrôle lui-même ; un niveau inférieur laisserait donc passer un document qui n'a pas été contrôlé.
* **Par défaut :** les gravités définies par les normes. Chaque règle modifiée est consignée dans le [journal des modifications](validation-change-log.md).

## Réinitialisation

Le lien rouge **Réinitialiser tous les réglages des règles (n)** au-dessus du tableau remet chaque règle modifiée à sa valeur par défaut. `n` est le nombre de règles que vous avez modifiées. Utilisez-le si les paramètres sont devenus confus. Les ajustements supprimés apparaissent dans le [journal des modifications](validation-change-log.md) avec l'action **Remplacement supprimé**.

{% hint style="warning" %}
Ne rétrogradez une règle que si vous êtes certain que le résultat est sans conséquence pour votre processus. Les règles proviennent des normes officielles. Si vous abaissez la gravité d'une règle, les factures qui enfreignent la norme sont acceptées, ce qui peut compter si la facture doit être juridiquement valable, par exemple à des fins fiscales.
{% endhint %}

## Signification des gravités

La signification de **Erreur fatale**, **Erreur**, **Avertissement** et **Information** est expliquée sur [Configuration de la validation et versions acceptées](validation-setup.md#gravites) et dans la carte **Que signifient ces niveaux de gravité ?** de la page. Une gravité modifiée apparaît aussi dans le [rapport de validation](validation-report.md) dans la colonne **Your organisation**.

L’assistant conserve les niveaux de gravité modifiés manuellement. Avant d’enregistrer, vérifiez les versions, les profils, le blocage et les notifications. Les rapports existants restent inchangés. [Configuration de la validation et versions acceptées](validation-setup.md)
