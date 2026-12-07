# Gravité des règles

> Dans cette version, certains textes de l’interface peuvent encore être en anglais ou mal traduits. Le guide explique leur sens ; les captures montrent l’interface sans modification.

Chaque règle de validation a une gravité. Vous pouvez modifier la gravité de chaque règle pour votre organisation. Cette page fait partie de [Validation des factures électroniques](./). Seuls les administrateurs de l'organisation peuvent modifier les gravités.

<figure><img src="../../../../../.gitbook/assets/einvoice-rule-table-fr.png" alt="Tableau des règles avec les libellés réels de l’interface. Dans cette version, certains textes de l’interface peuvent encore être en anglais ou mal traduits. Le guide explique leur sens ; les captures montrent l’interface sans modification."><figcaption><p>Tableau des règles avec les libellés réels de l’interface. Dans cette version, certains textes de l’interface peuvent encore être en anglais ou mal traduits. Le guide explique leur sens ; les captures montrent l’interface sans modification.</p></figcaption></figure>

Le tableau des règles répertorie toutes les règles de validation. Filtrez par **Layer** (le groupe de contrôles auquel appartient une règle), **Profile** (le profil de facture électronique) ou **Version**, ou recherchez par code ou champ. Pour chaque règle, vous pouvez remplacer la **Severity** dans le menu déroulant afin de l'adapter à la politique de votre organisation . Par exemple, rétrograder une règle de `ERROR` à `WARNING` signifie qu'un résultat de cette règle n'arrête plus le document ; il apparaît seulement dans le rapport de validation.

La signification de **FATAL**, **ERROR**, **WARNING** et **INFO** est expliquée sur [Configuration de la validation et versions acceptées](validation-setup.md#gravites). Une gravité modifiée apparaît aussi dans le [rapport de validation](validation-report.md) dans la colonne **Your organisation**.

{% hint style="warning" %}
Ne rétrogradez une règle que si vous êtes certain que le résultat est sans conséquence pour votre processus. Les règles proviennent des normes officielles. Si vous abaissez la gravité d'une règle, les factures qui enfreignent la norme sont acceptées, ce qui peut compter si la facture doit être juridiquement valable, par exemple à des fins fiscales.
{% endhint %}

Les gravités définies par les normes sont les valeurs par défaut. Les surcharges que vous définissez ne s'appliquent qu'à votre organisation, et chaque modification est consignée dans le [journal des modifications](validation-change-log.md).
