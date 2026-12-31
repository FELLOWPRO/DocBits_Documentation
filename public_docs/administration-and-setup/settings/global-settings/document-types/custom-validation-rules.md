# Règles de validation personnalisées

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/custom-validation-rules/v1/fr.mp4" %}

## Vue d'ensemble

Les règles de validation personnalisées permettent à un administrateur de définir **ses propres contrôles** sur les données que DocBits extrait d'un document — sans écrire de script et sans attendre une évolution du produit.

Une règle répond à trois questions :

1. **Où** le problème est-il affiché ? Sur un champ d'en-tête ou sur une cellule d'une ligne de tableau.
2. **Quand** la règle s'applique-t-elle ? Toujours, ou uniquement pour les documents (ou les lignes) qui remplissent une condition — voir [Conditions de règle (Applies when)](rule-conditions-applies-when.md).
3. **Qu'est-ce qui doit être vrai ?** Un champ doit être renseigné, respecter un format, se situer dans une plage, correspondre à une liste, se comparer correctement à un autre champ ou s'additionner correctement.

Lorsque le contrôle échoue, DocBits marque le champ ou la cellule sur l'**écran de validation** et affiche votre message — exactement comme pour un contrôle intégré. Avec la sévérité **Error**, le document ne peut pas être validé tant que le problème n'est pas corrigé. Avec **Warning**, le document est lui aussi retenu, mais l'utilisateur peut le lever en confirmant le message sur le champ, sans modifier la valeur — voir [Confirmer un avertissement sur l'écran de validation](custom-validation-rules.md#confirmer-un-avertissement-sur-lecran-de-validation).

Les règles sont définies par **type de document** et s'exécutent sur chaque document de ce type : pendant le traitement et à chaque enregistrement du document.

Toute personne qui peut ouvrir les paramètres peut lire les règles et les tester. Créer, modifier, activer, importer et supprimer des règles exige un **administrateur de l'organisation** ; les autres utilisateurs reçoivent l'erreur « organization administrator required ».

### Problèmes qu'elles résolvent

| Exigence métier                                                            | Sans règles personnalisées             | Avec une règle personnalisée                                                                                                    |
| -------------------------------------------------------------------------- | -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| Les factures allemandes de plus de 250 EUR doivent afficher le numéro fiscal du fournisseur | un script, ou les utilisateurs doivent y penser | **Required** sur Supplier Tax ID, _applies when_ l'origine est DE et le montant total est supérieur à 250 |
| Les numéros de facture d'un fournisseur ressemblent toujours à `INV-123456` | les fautes de frappe arrivent jusqu'à l'ERP | **Pattern** `^INV-\d{6}$` sur Invoice Number pour ce fournisseur                                                     |
| Chaque ligne d'article a besoin d'une quantité supérieure à zéro           | des lignes avec une quantité de 0 sont exportées | **Range** (minimum 0.01) sur la colonne Quantity                                                                       |
| La date d'échéance ne doit pas précéder la date de facture                 | des exécutions de paiement erronées     | **Compare fields** : Due Date égale ou postérieure à Invoice Date                                                              |
| Les lignes doivent s'additionner au montant net                            | seul le contrôle intégré fixe existe    | **Formula** `sum(row.NET_AMOUNT) == header.total_net_amount` avec votre propre tolérance                                        |
| Seules les devises connues de votre ERP sont autorisées                    | erreurs d'exportation dans l'ERP        | **List of Values** sur Currency                                                                                                  |
| Signaler des valeurs inhabituelles sans imposer de correction              | un script, ou les utilisateurs doivent y penser | toute règle avec la sévérité **Warning** — l'utilisateur confirme la valeur avec **Acknowledge**                              |

## Activer les règles de validation personnalisées

Les règles de validation personnalisées s'activent **par type de document**. Il n'existe pas de commutateur à l'échelle de l'organisation.

1. Accédez à **Settings → Document Processing → Document Types**.
2. Sur la carte du type de document, cliquez sur l'icône **settings** (engrenage).
3. Ouvrez la section **Custom Validation Rules** et activez le bouton.
4. Cliquez sur **Manage validation rules** pour ouvrir la liste des règles.

<figure><img src="../../../../.gitbook/assets/doc-type-rule-toggles-20261207-fr.png" alt="Paramètres du type de document avec les règles de validation personnalisées activées"><figcaption><p>Activez les règles de validation personnalisées, puis sélectionnez « Gérer les règles de validation » pour ouvrir la liste.</p></figcaption></figure>

Désormais, la carte du type de document affiche aussi un lien **Validation Rules**, ainsi qu'un lien **Logs** pour les journaux d'exécution.

<figure><img src="../../../../.gitbook/assets/doc-types-rules-links.png" alt="The document type card with the Validation Rules link"><figcaption><p>Les liens sur la carte du type de document</p></figcaption></figure>

{% hint style="warning" %}
**Le bouton modifie la manière dont les contrôles de montants s'exécutent.** Tant que les règles de validation personnalisées sont activées pour un type de document, les contrôles de montants sont réalisés par des règles : le contrôle des totaux (« montant total = montant net + montant de la taxe ») revient sous la forme d'une **règle système par défaut active** (`totals_sum_check_us` / `totals_sum_check_eu`), vous n'avez donc pas besoin de la recréer. Les contrôles du montant des lignes et des remises (`line_total_math*`) sont des règles système par défaut **inactives** par défaut ; activez celle qui convient à vos documents si vous vous appuyez dessus. Voir [Règles système par défaut](custom-validation-rules.md#catalogue-des-regles-systeme-par-defaut). Toutes les autres validations de champs (champs obligatoires, formats, données de base) continuent de s'exécuter.
{% endhint %}

## La liste des règles

**Document Types → (document type) → Validation Rules** répertorie toutes les règles du type de document.

<figure><img src="../../../../.gitbook/assets/validation-rules-list-20261207.png" alt="The Custom Validation Rules list with the Field group level filter, the Import and Export buttons and the open row menu of a rule"><figcaption><p>La liste des règles : filtrer par niveau et par état, Import et Export dans la barre d'outils, et le menu de ligne avec Edit, Duplicate, Export et Delete.</p></figcaption></figure>

Chaque carte affiche le nom et la description de la règle, ainsi que les badges de son **niveau** (Header / Line / Table / Field group), de sa **gravité** (Error / Warning), du **champ** auquel l'erreur est rattachée et de sa **source**. Utilisez l'interrupteur à droite pour activer ou désactiver une règle, et le menu **⋮** pour la modifier, la dupliquer, l'exporter ou la supprimer. Filtrez la liste par niveau (**All / Header / Line / Table / Field group**) et par état (**All / Active / Inactive**), ou effectuez une recherche. Chaque carte indique aussi qui a modifié la règle en dernier et quand. L'interrupteur est enregistré immédiatement.

La barre d'outils comporte les boutons **Import** et **Export**. Export écrit les règles du type de document dans un fichier ; Import lit un tel fichier dans le même type de document ou dans un autre type de document ou une autre organisation. Le menu **⋮** d'une règle propose aussi **Export** pour cette seule règle. Vérifiez les règles importées avec **Test rule** avant de vous y fier.

### Règles System default, Customized et Custom

| Source             | De quoi s'agit-il                                                    | Ce que vous pouvez faire                                                                                                                                                                                                 |
| ------------------ | -------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **System default** | Une règle livrée avec DocBits pour toutes les organisations.         | Elle ne peut pas être modifiée directement — le générateur affiche « This is a system default rule and cannot be edited. » Cliquez sur **Customize** pour créer votre propre copie modifiable, ou désactivez-la pour l'arrêter pour votre organisation. |
| **Customized**     | Une règle système par défaut que votre organisation a modifiée ou désactivée. | Modifiez-la comme votre propre règle. **Reset to Default** supprime votre copie et rétablit l'original.                                                                                                                |
| **Custom**         | Une règle créée par votre organisation.                              | Modifiez, **Duplicate**, **Delete**.                                                                                                                                                                                |

Les modifications apportées aux règles système par défaut n'affectent jamais les autres organisations.

### Catalogue des règles système par défaut

DocBits fournit ces règles système par défaut pour le type de document Invoice (plusieurs sont aussi fournies pour d'autres types de document, comme les notes de crédit). Activez celles dont vous avez besoin ; Active signifie que la règle s'exécute sans aucune action de votre part.

| Clé de règle | Contrôles | État par défaut |
| --- | --- | --- |
| `totals_sum_check_us`, `totals_sum_check_eu` | Montant total = montant net + montant de la taxe (tolérance 0.05 / 0.10 ; ignoré pour les documents électroniques) | **Active** |
| `line_total_math`, `line_total_math_discount`, `line_total_math_discount_percent`, `line_total_math_discount_per_unit` | Total de la ligne = quantité × prix unitaire, avec les variantes de remise | Inactive |
| `lines_sum_matches_net` | Les lignes s'additionnent au montant net (Warning) | Inactive |
| `de_vat_id_format`, `iban_format_sepa`, `tax_rate_allowed_de` | Format du numéro de TVA allemand, format IBAN SEPA, taux de taxe allemands autorisés | Inactive |
| `invoice_date_not_future`, `due_date_after_invoice_date` | Vraisemblance des dates | Inactive |
| `line_quantity_positive` | Quantité supérieure à zéro sur les lignes | Inactive |

## Créer une règle

Cliquez sur **New rule**. Le générateur comporte trois étapes. **Test rule** et **Save** se trouvent en haut à droite. **Save** enregistre la règle et l'active immédiatement ; désactivez-la dans la liste si elle ne doit pas encore s'exécuter.

### Étape 1 — Nom et portée

<figure><img src="../../../../.gitbook/assets/validation-rule-step1-20261207.png" alt="Step 1 of the validation rule builder with the four rule levels Header field, Table line, Whole table and Field group"><figcaption><p>Étape 1 pour une règle de champ d'en-tête. Les quatre boutons de niveau déterminent ce que la règle peut voir et où l'erreur est affichée.</p></figcaption></figure>

| Paramètre                          | Ce qu'il fait                                                                                                                                                                    |
| ---------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Rule level**                     | Ce que la règle examine et où l'erreur est affichée — voir [Niveaux de règle](custom-validation-rules.md#niveaux-de-regle).                                                            |
| **Severity**                       | **Error** marque le champ comme invalide et bloque la validation jusqu'à ce que la valeur soit corrigée. **Warning** retient aussi le document, mais l'utilisateur peut le lever avec **Acknowledge** sur l'écran de validation sans modifier la valeur. |
| **Rule Name**                      | Affiché dans la liste, dans les journaux et pour les administrateurs. Faites-lui décrire la règle (« Numéro fiscal du fournisseur obligatoire pour les factures allemandes »).   |
| **Rule key**                       | Une clé technique générée à partir du nom. Elle reste la même si vous renommez la règle plus tard. Cliquez sur le crayon pour choisir votre propre clé avant le premier enregistrement ; ensuite elle est fixe. |
| **Description**                    | Explication facultative pour les autres administrateurs.                                                                                                                           |
| **Table name**                     | _Table line uniquement._ Le tableau dont les lignes sont contrôlées, par exemple `INVOICE_TABLE`.                                                                                 |
| **Attach error to field / column** | Le champ (ou, pour les lignes de tableau, la colonne) qui affiche l'erreur sur l'écran de validation.                                                                            |
| **Log execution**                  | Écrit une entrée de journal par évaluation, y compris pourquoi la règle s'est appliquée ou non. Voir [Journaux d'exécution des règles](rule-execution-logs.md).                     |

#### Niveaux de règle

| Niveau           | S'exécute                                       | L'erreur est affichée sur    | Peut lire                                                                        | Règle typique                                        |
| ---------------- | ----------------------------------------------- | ---------------------------- | -------------------------------------------------------------------------------- | ---------------------------------------------------- |
| **Header field** | une fois par document                           | un champ d'en-tête           | `header.*`, `doc.*`                                                              | « Le numéro fiscal du fournisseur est obligatoire pour les factures allemandes » |
| **Table line**   | une fois pour chaque ligne du tableau sélectionné | la cellule de la ligne en échec | `row.*` (la ligne courante), `header.*`, `doc.*`                                  | « La quantité doit être supérieure à zéro »          |
| **Whole table**  | une fois par document, en examinant toutes les lignes ensemble | un champ d'en-tête           | totaux sur les lignes (`sum()`, `count()`, `min()`, `max()`), `header.*`, `doc.*` | « Les montants nets des lignes doivent s'additionner au montant net » |
| **Field group**  | une fois pour chaque instance d'un groupe de champs | l'instance du groupe de champs | les champs du groupe (`group.*`), `header.*`, `doc.*`                            | un contrôle qui s'applique à chaque instance d'un groupe de champs répété |

Les règles **Whole table** ne proposent que le contrôle **Formula** ; les autres contrôles ne sont pas disponibles à ce niveau. Pour une règle **Field group**, l'étape 1 affiche un sélecteur **Field group** (la règle est listée avec le badge *Field group · name*).

<figure><img src="../../../../.gitbook/assets/validation-rule-field-group-20261207.png" alt="Step 1 of a Field group rule with the Field group picker next to the rule name and key"><figcaption><p>Étape 1 d'une règle Field group : le sélecteur Field group remplace le champ cible. Le sélecteur est vide lorsqu'aucune mise en page ne comporte de groupe répétable.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-step1-20261207.png" alt="Step 1 for a table line rule with the table name and the column that shows the error"><figcaption><p>Une règle de ligne de tableau : le tableau et la colonne qui affiche l'erreur</p></figcaption></figure>

### Étape 2 — Applies when

Décidez si la règle s'exécute pour tous les documents ou seulement pour certains. Laissez le champ vide pour contrôler tous les documents. Sinon, ajoutez des lignes de condition — par exemple « Document Origin est Deutsch » et « Total Amount supérieur à 250 » — et combinez-les avec **All** / **ANY** et des groupes imbriqués.

<figure><img src="../../../../.gitbook/assets/applies-when-nested-example.png" alt="An Applies when condition"><figcaption><p>Le contrôle ne s'exécute que pour les documents allemands supérieurs à 250 avec EUR ou sans devise</p></figcaption></figure>

Pour les règles de ligne de tableau, la condition peut aussi utiliser les colonnes de la ligne courante, et elle est évaluée **ligne par ligne** : les lignes qui ne correspondent pas ne sont tout simplement pas contrôlées.

<figure><img src="../../../../.gitbook/assets/applies-when-row-condition.png" alt="A row condition"><figcaption><p>Seules les lignes d'articles (lignes avec un numéro d'article) sont contrôlées</p></figcaption></figure>

Les conditions sont expliquées en détail — chaque champ, opérateur et règle de comparaison, avec de nombreux exemples — sur [Conditions de règle (Applies when)](rule-conditions-applies-when.md). Une condition sur l'en-tête ou sur l'ensemble du tableau peut aussi examiner le texte du document lui-même (champs **Document text** tels que _Document Content_ et _First Page Content_, marqués **Slower**) — voir [Document text](rule-conditions-applies-when.md#document-text-doc).

### Étape 3 — Check : ce qui doit être vrai

Choisissez un contrôle. Les paramètres situés sous les cartes changent selon le contrôle choisi.

<figure><img src="../../../../.gitbook/assets/validation-rule-step3-checks-20261207.png" alt="Step 3 of the rule builder with the seven checks Required, Formula, Pattern, Range, Compare fields, Allowed values and List of Values"><figcaption><p>Les sept contrôles. Required ne demande aucun paramètre supplémentaire.</p></figcaption></figure>

#### Required — le champ doit avoir une valeur

Échoue lorsque le champ est vide (absent, ou composé uniquement d'espaces). Aucun paramètre supplémentaire.

Utilisez-le avec **Applies when** pour rendre un champ obligatoire **sous condition**. Un champ qui doit toujours être renseigné est mieux configuré comme champ obligatoire dans les paramètres du champ.

> _Le numéro fiscal du fournisseur est obligatoire_ — s'applique lorsque _Document Origin est Deutsch_ et _Total Amount est supérieur à 250_.

#### Formula — les montants doivent s'additionner

Une comparaison arithmétique. L'expression contient exactement **une** comparaison (`==`, `!=`, `>`, `>=`, `<`, `<=`) ; les deux côtés peuvent utiliser `+ - * /`, des nombres, des parenthèses et des références de champs.

<figure><img src="../../../../.gitbook/assets/validation-rule-formula-20261207.png" alt="A Whole table rule with the Formula check, a tolerance and placeholders in the error message"><figcaption><p>Une formule Whole table avec une tolérance et des espaces réservés dans le message. Les règles Whole table ne proposent que le contrôle Formula.</p></figcaption></figure>

* Cliquez sur les puces sous l'expression pour insérer des fonctions et des préfixes de champ : `sum()`, `count()`, `min()`, `max()`, `default()`, `coalesce()`, `header.`, `doc.`. Pendant que vous saisissez un nom de champ, une liste de champs correspondants s'ouvre.
* `sum(row.NET_AMOUNT)`, `count(row.ITEM_NUMBER)`, `min(...)`, `max(...)` portent sur toutes les lignes et ne sont disponibles qu'au niveau **Whole table**. `count()` compte les lignes dans lesquelles la colonne est renseignée.
* `default(header.discount, 0)` utilise `0` lorsque le champ est vide ; `coalesce(header.a, header.b, 0)` utilise la première valeur renseignée.
* **Tolerance** : pour `==` et `!=`, les différences jusqu'à ce montant comptent comme égales. Utilisez `0.01` ou `0.05` pour absorber les arrondis. Sans effet sur `<`, `>`, `<=` et `>=`.
* Les montants vides ou illisibles comptent comme `0`. Une division par zéro ignore la règle au lieu de lever une erreur.
* Dans le message d'erreur, `{actual}` est remplacé par le résultat du côté gauche et `{expected}` par le résultat du côté droit.

Exemples :

| Objectif                                   | Niveau       | Expression                                                                 | Tolérance |
| ------------------------------------------ | ------------ | -------------------------------------------------------------------------- | --------- |
| Les totaux de l'en-tête sont cohérents    | Header field | `header.total_amount == header.total_net_amount + header.total_tax_amount` | 0.01      |
| Les lignes s'additionnent au montant net   | Whole table  | `sum(row.NET_AMOUNT) == header.total_net_amount`                           | 0.05      |
| Montant de la ligne = quantité × prix unitaire | Table line   | `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`                          | 0.01      |
| Taxe ne dépassant pas 19 % du montant net | Header field | `header.total_tax_amount <= header.total_net_amount * 0.19`                | –         |
| Au moins une ligne                         | Whole table  | `count(row.ITEM_NUMBER) >= 1`                                              | 0         |

#### Pattern — correspondre à un format / une regex

La valeur doit correspondre à une **expression régulière**. L'expression recherche dans la valeur, donc ancrez-la avec `^` (début) et `$` (fin) lorsque la valeur entière doit correspondre. Cochez **Case-insensitive match** si la casse n'a pas d'importance.

| Format                                             | Expression régulière             |
| -------------------------------------------------- | -------------------------------- |
| `INV-` suivi de six chiffres                       | `^INV-\d{6}$`                    |
| Numéro de TVA allemand                             | `^DE\d{9}$`                      |
| Bon de commande commençant par 45 et long de 10 chiffres | `^45\d{8}$`                      |
| Chiffres uniquement                                | `^\d+$`                          |
| IBAN (contrôle approximatif)                       | `^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$` |

#### Range — entre un minimum et un maximum

La valeur doit être un nombre compris entre **Minimum** et **Maximum** (bornes incluses). Renseignez l'une ou les deux. Une valeur qui n'est pas un nombre échoue. Les montants formatés tels que `1.234,56` sont reconnus.

Les bornes elles-mêmes se saisissent comme de simples nombres : un signe facultatif et des chiffres, la virgule étant acceptée comme séparateur décimal (`0,5`). Les séparateurs de milliers, les exposants et les mots sont refusés à l'enregistrement, avec un message indiquant que la borne n'est pas un nombre. Renseignez au moins une borne, car une plage sans minimum ni maximum n'est pas enregistrée, et gardez le minimum inférieur ou égal au maximum.

<figure><img src="../../../../.gitbook/assets/validation-rule-line-range-20261207.png" alt="A table line rule with the Range check and a minimum of 0.01"><figcaption><p>Range avec un minimum seulement : les quantités doivent être au moins égales à 0.01</p></figcaption></figure>

#### Compare fields — p. ex. date d'échéance ≥ date de facture

Compare la valeur d'un champ à un autre champ, à **aujourd'hui** ou à une valeur fixe, avec _equal to_, _not equal to_, _greater than_, _less than_, _on or after (≥)_ ou _on or before (≤)_. Les nombres sont comparés comme des nombres et les dates comme des dates.

* Due Date **on or after (≥)** Invoice Date
* Invoice Date **on or before (≤)** today — aucune facture datée dans le futur
* Discount **less than** 100

#### Allowed values — à partir d'une liste fixe

La valeur doit être l'une des valeurs que vous saisissez, **une valeur par ligne**. Insensible à la casse en option. Utile pour les listes courtes et stables (`EUR`, `CHF`, `USD`).

#### List of Values — à partir d'une LOV nommée

Comme _Allowed values_, mais les valeurs proviennent d'une **List of Values** partagée, gérée sous **Settings › List of Values**. Choisissez la liste au lieu de la ressaisir ; lorsque la liste change, la règle utilise les nouvelles valeurs (après un court délai de mise en cache). Seules les valeurs des entrées de la liste comptent, pas leurs libellés.

{% hint style="info" %}
À l'exception de **Required**, chaque contrôle **réussit lorsque la valeur est vide**. Une règle Pattern sur le Purchase Order ne se plaint pas des factures sans bon de commande. Si une valeur vide est aussi un problème, ajoutez une règle Required, ou limitez la règle avec _Applies when … is not empty_.
{% endhint %}

#### Message et code d'erreur

* **Error message shown to the processing user** — le texte affiché sur l'écran de validation. Indiquez ce qui ne va pas **et** ce qu'il faut faire : « Le numéro fiscal du fournisseur est manquant. Les factures allemandes de plus de 250 EUR doivent l'indiquer. »
* **Error code** — un court code technique, par exemple `REQUIRED_CONDITIONAL`, `FORMAT_MISMATCH`, `OUT_OF_RANGE`, `DATE_ORDER`, `LINES_HEADER_MISMATCH`, `VALUE_NOT_ALLOWED`. Il apparaît dans les exports et les journaux et permet de regrouper les erreurs.

#### Lorsqu'un enregistrement ignore un champ

Une règle de validation a besoin d'une position sur la page du document. Si un champ porte une valeur mais n'a pas de position sur la page, aucune règle ne peut y être rattachée — et l'enregistrement ne signale alors pas une simple réussite : DocBits nomme chaque champ ignoré et indique que la règle n'a pas été enregistrée pour lui.

Donnez une position au champ dans le modèle ou dans le mapping, puis enregistrez à nouveau la règle.

## Test rule

Cliquez sur **Test rule** pour exécuter la version actuelle de la règle — enregistrée ou non — sur un document. Saisissez un **Document ID**, ou basculez sur **By Document JSON** et collez les données extraites. **Nothing is saved**, et le document n'est pas modifié.

Le résultat est l'une de trois issues :

| Issue                               | Signification                                                                                                        |
| ------------------------------------ | -------------------------------------------------------------------------------------------------------------------- |
| **Rule failed — error raised**      | La condition correspondait et le contrôle a échoué. Le message est affiché exactement tel que l'utilisateur le verrait. |
| **Rule passed**                     | La condition correspondait et le contrôle a réussi. Les règles de ligne de tableau affichent le résultat par ligne (« 4 of 4 checked rows passed »). |
| **Rule skipped — scope not matched** | La condition _Applies when_ était fausse pour ce document ; rien n'a donc été contrôlé et aucune erreur n'a été levée. |

<figure><img src="../../../../.gitbook/assets/validation-rule-test-failed-20261207.png" alt="Test rule dialog showing Rule failed with the configured error message"><figcaption><p>Le document de test n'a pas de numéro de bon de commande : la règle échoue et affiche le message configuré.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-test-skipped-20261207.png" alt="Test rule dialog showing Rule skipped, scope not matched"><figcaption><p>La condition Applies when ne correspond pas au document de test : la règle est donc ignorée et aucune erreur n'est levée.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-test.png" alt="Test rule: per-row results"><figcaption><p>Une règle de ligne de tableau signale chaque ligne contrôlée</p></figcaption></figure>

Testez chaque nouvelle règle sur au moins un document qui doit échouer, un qui doit réussir et un qui doit être ignoré.

## Quand les règles s'exécutent

* **Pendant le traitement**, avec les autres validations, après l'extraction et les règles de transformation.
* **À chaque enregistrement** du document sur l'écran de validation.
* **Après une modification de règle**, les documents existants ne sont **pas** tous recontrôlés d'un seul coup. Chaque document est recontrôlé avec les nouvelles règles à son prochain enregistrement ou retraitement. Les documents déjà exportés ne sont pas concernés.
* Les règles de sévérité Error s'exécutent avant les règles de sévérité Warning ; au sein de chaque groupe, l'ordre est déterminé par la clé de règle. Il n'existe aucun réglage de priorité. Un champ n'affiche qu'**une** erreur : si deux règles échouent sur le même champ, la première l'emporte ; les suivantes ne l'écrasent pas.
* Les avertissements sont collectés séparément et ne masquent jamais une erreur : un champ qui échoue aussi à une règle bloquante n'affiche que l'erreur, et il n'y a rien à y confirmer.
* Si une règle ne peut pas être évaluée — par exemple une division par zéro dans une formule — elle est ignorée. Une règle défectueuse ne marque jamais un document comme invalide par erreur.

## Confirmer un avertissement sur l'écran de validation

Une règle en échec de sévérité **Warning** retient le document comme une erreur : tant que le champ n'est pas confirmé, le document ne peut pas être validé. La différence tient à ce que l'utilisateur doit faire.

Sur l'écran de validation, le message de la règle apparaît sous le champ, avec le bouton **Acknowledge**. Un clic confirme tous les avertissements de ce champ sans modifier sa valeur. Le message est alors remplacé par la note **Acknowledged. Changing the value asks again.**

La confirmation est liée à la valeur pour laquelle elle a été donnée. Si l'utilisateur modifie la valeur, la réextrait, ou si le champ est recontrôlé avec un résultat différent, l'avertissement revient et doit être confirmé de nouveau. Un champ qui affiche une erreur bloquante n'est pas confirmable : corrigez-y la valeur.

Sur un document en lecture seule, le bouton n'est pas affiché : un avertissement doit donc y être résolu par une personne qui peut modifier le champ.

Le bouton **Acknowledge** est proposé pour les champs d'en-tête.

## Logs

Activez **Log execution** dans une règle pour enregistrer ses évaluations. L'option est désactivée par défaut. Chaque évaluation apparaît alors sous **Document Types → (document type) → Logs**, avec l'issue (**passed**, **failed** ou **skipped**), le document et la trace de la condition qui explique pourquoi. La même page affiche les journaux des règles de transformation et de sélection de mise en page.

Recherchez par clé de règle, ID de règle ou document, et affinez la liste par type de règle, issue, exécution ou non de la règle et plage de dates. Voir [Journaux d'exécution des règles](rule-execution-logs.md) pour les filtres, les colonnes, le détail des entrées et les remarques sur la croissance des tables. Désactivez à nouveau **Log execution** lorsque vous avez terminé d'analyser la règle.

## Recettes

Copiez ces règles comme point de départ. Les clés de champs et de colonnes sont celles du type de document standard **Invoice** ; adaptez-les à vos types de document.

**1. Numéro fiscal du fournisseur pour les factures allemandes de plus de 250 EUR** Header field · Error · rattaché à _Supplier Tax ID_ · Applies when **All** : _Document Origin_ est _Deutsch_, _Total Amount_ supérieur à _250_ · Check **Required** · Message « Le numéro fiscal du fournisseur est manquant. Les factures allemandes de plus de 250 EUR doivent l'indiquer. » · Code `REQUIRED_CONDITIONAL`.

**2. Les totaux de l'en-tête s'additionnent** (variante plus stricte de la règle système par défaut active `totals_sum_check_*`) Header field · Error · rattaché à _Total Amount_ · toujours · **Formula** `header.total_amount == header.total_net_amount + header.total_tax_amount`, tolérance `0.01` · Message « Le total {actual} n'est pas égal au net plus la taxe ({expected}). »

**3. Les lignes s'additionnent au montant net** (similaire à la règle système par défaut inactive `lines_sum_matches_net`) Whole table · Error · rattaché à _Total Net Amount_ · toujours · **Formula** `sum(row.NET_AMOUNT) == header.total_net_amount`, tolérance `0.05` · Message « Les montants nets des lignes totalisent {actual}, mais le montant net de la facture est {expected}. » · Code `LINES_HEADER_MISMATCH`.

**4. La quantité doit être positive sur les lignes d'articles** Table line · Error · tableau `INVOICE_TABLE`, colonne `QUANTITY` · Applies when _row.ITEM\_NUMBER_ n'est pas vide · **Range** minimum `0.01` · Code `OUT_OF_RANGE`.

**5. Montant de la ligne = quantité × prix unitaire** Table line · Warning · colonne `NET_AMOUNT` · toujours · **Formula** `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`, tolérance `0.01`.

**6. Format du numéro de facture d'un fournisseur** Header field · Error · _Invoice Number_ · Applies when _Supplier ID_ est _20723_ · **Pattern** `^INV-\d{6}$`.

**7. Date d'échéance non antérieure à la date de facture** Header field · Error · _Due Date_ · toujours · **Compare fields** Due Date _on or after (≥)_ Invoice Date · Code `DATE_ORDER`.

**8. Aucune facture datée dans le futur** Header field · Error · _Invoice Date_ · toujours · **Compare fields** Invoice Date _on or before (≤)_ today.

**9. Uniquement les devises approuvées (confirmer au lieu de corriger)** Header field · **Warning** · _Currency_ · toujours · **List of Values** _approved\_currencies_ · Code `VALUE_NOT_ALLOWED`. L'utilisateur doit confirmer l'avertissement avant que le document puisse être validé.

**10. Bon de commande obligatoire au-dessus de 5,000** Header field · Error · _Purchase Order_ · Applies when _Total Amount_ supérieur à _5000_ · **Required**.

## Bonnes pratiques

* **Commencez par un avertissement.** Comme l'enregistrement active immédiatement une règle, choisissez la sévérité **Warning** pour une nouvelle règle, observez-la pendant quelques jours (Test rule, journaux), puis passez-la en **Error**. Les utilisateurs ne sont pas obligés de corriger la valeur, mais ils sont bloqués jusqu'à ce qu'ils aient confirmé chaque occurrence.
* **Une règle, un message.** Plusieurs petites règles aux messages clairs sont plus faciles à comprendre qu'une grande formule.
* **Utilisez Applies when plutôt que des copies.** Une règle avec une condition vaut mieux que cinq copies pour cinq fournisseurs.
* **Soyez tolérant avec les montants.** Donnez toujours une tolérance aux formules de montants.
* **Nommez les règles d'après la règle métier**, pas d'après la technique (« Date d'échéance non antérieure à la date de facture », et non « Règle de comparaison 3 »).
* **Désactivez Log execution** une fois qu'une règle fonctionne ; elle écrit une entrée à chaque enregistrement.

## Dépannage

| Symptôme                                    | Ce qu'il faut vérifier                                                                                                                                  |
| ------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| La règle ne lève jamais d'erreur            | La fonctionnalité est-elle activée pour le type de document et la règle **Active** ? Exécutez **Test rule** sur le document : « skipped » signifie que _Applies when_ était faux. |
| Un champ vide n'est pas signalé             | Seul **Required** signale les valeurs vides. Ajoutez une règle Required.                                                                                  |
| Les contrôles du montant des lignes ne s'exécutent pas | Les règles système par défaut `line_total_math*` sont inactives par défaut. Activez celle qui convient, ou créez une règle Formula (recette 5). Le contrôle des totaux est une règle système par défaut active. |
| Une règle modifiée n'a aucun effet sur un document | Les documents sont recontrôlés lors de leur prochain enregistrement. Enregistrez ou retraitez le document.                                          |
| Un Pattern correspond à des valeurs qu'il ne devrait pas | Les patterns recherchent à l'intérieur de la valeur. Ancrez avec `^` et `$`.                                                                          |
| Une seule des deux erreurs est affichée sur un champ | Un champ n'affiche que la première règle en échec (les erreurs avant les avertissements). Rattachez l'une des règles à un autre champ, ou fusionnez-les en une seule règle. |
| Les colonnes de tableau manquent dans _Applies when_ | Elles ne sont disponibles qu'au niveau **Table line**.                                                                                        |
| La règle système par défaut ne peut pas être modifiée | Cliquez sur **Customize** pour créer votre propre copie.                                                                                        |

## Voir aussi

* [Conditions de règle (Applies when)](rule-conditions-applies-when.md) — les conditions en détail
* [Transformation Rules](transformation-rules) — corriger les valeurs avant leur validation
* [Layout Selection Rules](layout-manager/layout-selection-rules.md) — choisir la mise en page utilisée par un document
* [Setting Validation and Match Score](fields/setting-validation-and-match-score.md) — paramètres de validation par champ

**Comment rendre le numéro de facture obligatoire ?** · [Fields and rules](../../../../practice/50-cases.md#set-3)
