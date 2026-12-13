# Règles de validation personnalisées

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/custom-validation-rules/v1/fr.mp4" %}

## Vue d'ensemble

Les règles de validation personnalisées permettent à un administrateur de définir **ses propres contrôles** sur les données que DocBits extrait d'un document, sans écrire de script et sans attendre une évolution du produit.

Une règle répond à trois questions :

1. **Où** le problème est-il affiché ? Sur un champ d'en-tête ou sur une cellule d'une ligne de tableau.
2. **Quand** la règle s'applique-t-elle ? Toujours, ou uniquement pour les documents (ou les lignes) qui remplissent une condition. Voir [Conditions de règle (Applies when)](rule-conditions-applies-when.md).
3. **Qu'est-ce qui doit être vrai ?** Un champ doit être renseigné, respecter un format, se situer dans une plage, correspondre à une liste, se comparer correctement à un autre champ, ou s'additionner correctement.

Lorsque le contrôle échoue, DocBits marque le champ ou la cellule sur l'**écran de validation** et affiche votre message, exactement comme pour un contrôle intégré. Avec la gravité **Erreur**, le document ne peut pas être validé tant que le problème n'est pas corrigé. Avec **Avertissement**, le document est également retenu, mais l'utilisateur peut le lever en confirmant le message sur le champ, sans modifier la valeur — voir [Confirmer un avertissement sur l'écran de validation](#acknowledge).

Les règles sont définies par **type de document** et s'exécutent sur chaque document de ce type : pendant le traitement et à chaque enregistrement du document.

Toute personne pouvant ouvrir les paramètres peut lire les règles et les tester. Créer, modifier, activer, importer et supprimer des règles exige un **administrateur de l'organisation** ; les autres utilisateurs reçoivent l'erreur « organization administrator required ».

### Problèmes qu'elles résolvent

| Exigence métier | Sans règles personnalisées | Avec une règle personnalisée |
| --- | --- | --- |
| Les factures allemandes de plus de 250 EUR doivent indiquer le numéro fiscal du fournisseur | un script, ou les utilisateurs doivent y penser | **Required** sur Supplier Tax ID, *applies when* l'origine est DE et le montant total est supérieur à 250 |
| Les numéros de facture d'un fournisseur ressemblent toujours à `INV-123456` | les fautes de frappe arrivent jusqu'à l'ERP | **Modèle** `^INV-\d{6}$` sur Invoice Number pour ce fournisseur |
| Chaque ligne d'article doit avoir une quantité supérieure à zéro | des lignes avec une quantité de 0 sont exportées | **Gamme** (minimum 0.01) sur la colonne Quantity |
| La date d'échéance ne doit pas précéder la date de facture | exécutions de paiement erronées | **Comparer les champs** : Due Date égale ou postérieure à Invoice Date |
| Les lignes doivent s'additionner au montant net | seul le contrôle intégré fixe existe | **Formule** `sum(row.NET_AMOUNT) == header.total_net_amount` avec votre propre tolérance |
| Seules les devises connues de votre ERP sont autorisées | erreurs d'exportation dans l'ERP | **Liste des valeurs** sur Currency |
| Signaler des valeurs inhabituelles sans imposer de correction | un script, ou les utilisateurs doivent y penser | toute règle avec la gravité **Avertissement** — l'utilisateur confirme la valeur avec **Reconnaître** |

## Activer les règles de validation personnalisées

Les règles de validation personnalisées s'activent **par type de document**. Il n'existe pas de commutateur à l'échelle de l'organisation.

1. Accédez à **Settings → Document Processing → Document Types**.
2. Sur la carte du type de document, cliquez sur l'icône **Settings** (engrenage).
3. Ouvrez la section **Règles de validation personnalisées** et activez le bouton.
4. Cliquez sur **Gérer les règles de validation** pour ouvrir la liste des règles.

<figure><img src="../../../../.gitbook/assets/doc-type-rule-toggles-20261207-fr.png" alt="Les boutons de règles dans les paramètres supplémentaires d'un type de document : Gérer les mises en page, Règles de validation personnalisées et Règles de transformation"><figcaption><p>Les boutons pour Manage Layouts, Custom Validation Rules et Transformation Rules</p></figcaption></figure>

Désormais, la carte du type de document affiche aussi un lien **Validation Rules**.

<figure><img src="../../../../.gitbook/assets/validation-cvr-card-links.png" alt="La carte du type de document avec le lien Validation Rules"><figcaption><p>Les liens sur la carte du type de document</p></figcaption></figure>

{% hint style="warning" %}
**Le bouton modifie la manière dont les contrôles de montants s'exécutent.** Tant que les règles de validation personnalisées sont activées pour un type de document, les contrôles de montants sont exécutés par des règles : le contrôle des totaux (« montant total = montant net + montant de la taxe ») revient sous la forme d'une **règle système par défaut active** (`totals_sum_check_us` / `totals_sum_check_eu`) ; vous n'avez donc pas besoin de la recréer. Les contrôles du montant des lignes et des remises (`line_total_math*`) sont des règles système par défaut **inactives** par défaut ; activez celle qui convient à vos documents si vous vous y fiez. Voir [Règles système par défaut](custom-validation-rules.md#catalogue-des-regles-systeme-par-defaut). Toutes les autres validations de champs (champs obligatoires, formats, données de base) continuent de s'exécuter.
{% endhint %}

## La liste des règles

**Document Types → (type de document) → Validation Rules** répertorie toutes les règles du type de document.

<figure><img src="../../../../.gitbook/assets/validation-rules-list-20261207-fr.png" alt="La liste des règles de validation personnalisées avec les filtres de niveau et d'état, les boutons Exporter et Importer et le menu ouvert d'une règle"><figcaption><p>La liste des règles : filtre par niveau et par état, Exporter et Importer dans la barre d'outils, et le menu de ligne avec Éditer, Duplicata, Exporter et Supprimer.</p></figcaption></figure>

Chaque carte affiche le nom et la description de la règle, ainsi que les badges de son **niveau** (Header / Line / Table / Field group), de sa **gravité** (Error / Warning), du **champ** auquel l'erreur est rattachée et de sa **source**. Utilisez l'interrupteur à droite pour activer ou désactiver une règle, et le menu **⋮** pour la modifier, la dupliquer, l'exporter ou la supprimer. Filtrez la liste par niveau (**All / Header / Line / Table / Field group**) et par état (**All / Active / Inactive**), ou effectuez une recherche. Chaque carte indique aussi qui a modifié la règle en dernier et quand. L'interrupteur est enregistré immédiatement.

La barre d'outils comporte les boutons **Import** et **Export**. Export écrit les règles du type de document dans un fichier ; Import lit un tel fichier dans le même type de document ou dans un autre type de document ou une autre organisation. Le menu **⋮** d'une règle propose aussi **Export** pour cette seule règle. Vérifiez les règles importées avec **Test rule** avant de vous y fier.

### Règles System default, Customized et Custom

| Source | De quoi s'agit-il | Ce que vous pouvez faire |
| --- | --- | --- |
| **Valeurs par défaut du système** | Une règle livrée avec DocBits pour toutes les organisations. | Elle ne peut pas être modifiée directement : le générateur affiche « This is a system default rule and cannot be edited. » Cliquez sur **Customize** pour créer votre propre copie modifiable, ou désactivez-la pour l'arrêter dans votre organisation. |
| **Personnalisé** | Une règle système par défaut que votre organisation a modifiée ou désactivée. | Modifiez-la comme votre propre règle. **Réinitialiser par défaut** supprime votre copie et rétablit l'original. |
| **Coutume** | Une règle créée par votre organisation. | Modifier, **Duplicate**, **Delete**. |

Les modifications apportées aux règles système par défaut n'affectent jamais les autres organisations.

### Catalogue des règles système par défaut

DocBits fournit ces règles système par défaut pour le type de document Facture (plusieurs sont également fournies pour d'autres types de documents, comme les notes de crédit). Activez celles dont vous avez besoin ; Active signifie que la règle s'exécute sans aucune action de votre part.

| Clé de règle | Contrôle | État par défaut |
| --- | --- | --- |
| `totals_sum_check_us`, `totals_sum_check_eu` | Montant total = montant net + montant de la taxe (tolérance 0.05 / 0.10 ; ignoré pour les documents électroniques) | **Active** |
| `line_total_math`, `line_total_math_discount`, `line_total_math_discount_percent`, `line_total_math_discount_per_unit` | Total de la ligne = quantité × prix unitaire, avec les variantes de remise | Inactive |
| `lines_sum_matches_net` | Les lignes s'additionnent au montant net (Avertissement) | Inactive |
| `de_vat_id_format`, `iban_format_sepa`, `tax_rate_allowed_de` | Format du numéro de TVA allemand, format IBAN SEPA, taux de taxe allemands autorisés | Inactive |
| `invoice_date_not_future`, `due_date_after_invoice_date` | Plausibilité des dates | Inactive |
| `line_quantity_positive` | Quantité supérieure à zéro sur les lignes | Inactive |

## Créer une règle

Cliquez sur **New rule**. Le générateur comporte trois étapes. **Test rule** et **Save** se trouvent en haut à droite. **Save** enregistre la règle et l'active immédiatement ; désactivez-la dans la liste si elle ne doit pas encore s'exécuter.

### Étape 1 : Nom et portée (Name & scope)

<figure><img src="../../../../.gitbook/assets/validation-rule-step1-20261207-fr.png" alt="Étape 1 du générateur de règles de validation avec les quatre niveaux de règle : Champ d'en-tête, Ligne du tableau, Table entière et Groupe de terrain"><figcaption><p>Étape 1 pour une règle sur un champ d'en-tête. Les quatre boutons de niveau déterminent ce que la règle voit et où l'erreur s'affiche.</p></figcaption></figure>

| Paramètre | Ce qu'il fait |
| --- | --- |
| **Niveau de règle** | Ce que la règle examine et où l'erreur est affichée. Voir [Niveaux de règle](#niveaux-de-regle). |
| **Gravité** | **Erreur** marque le champ comme invalide et bloque la validation jusqu'à ce que la valeur soit corrigée. **Avertissement** retient aussi le document, mais l'utilisateur peut le lever avec **Reconnaître** sur l'écran de validation, sans modifier la valeur. |
| **Rule Name** | Affiché dans la liste, dans les journaux et aux administrateurs. Faites-en une description de la règle (« Numéro fiscal du fournisseur obligatoire pour les factures allemandes »). |
| **Clé de règle** | Une clé technique générée à partir du nom. Elle reste identique si vous renommez la règle par la suite. Cliquez sur le crayon pour choisir votre propre clé avant le premier enregistrement ; ensuite, elle est figée. |
| **Description** | Explication facultative pour les autres administrateurs. |
| **Nom de la table** | *Table line uniquement.* Le tableau dont les lignes sont contrôlées, par exemple `INVOICE_TABLE`. |
| **Attach error to field / column** | Le champ (ou, pour les lignes de tableau, la colonne) qui affiche l'erreur sur l'écran de validation. |
| **Log execution** | Écrit une entrée de journal par évaluation, avec la raison pour laquelle la règle s'est appliquée ou non. Voir [Journaux d'exécution des règles](rule-execution-logs.md). |

#### Niveaux de règle

| Niveau | S'exécute | L'erreur est affichée sur | Peut lire | Règle typique |
| --- | --- | --- | --- | --- |
| **Champ d'en-tête** | une fois par document | un champ d'en-tête | `header.*`, `doc.*` | « Le numéro fiscal du fournisseur est obligatoire pour les factures allemandes » |
| **Ligne du tableau** | une fois pour chaque ligne du tableau sélectionné | la cellule de la ligne en échec | `row.*` (la ligne courante), `header.*`, `doc.*` | « La quantité doit être supérieure à zéro » |
| **Table entière** | une fois par document, en considérant toutes les lignes ensemble | un champ d'en-tête | totaux sur les lignes (`sum()`, `count()`, `min()`, `max()`), `header.*`, `doc.*` | « Les montants nets des lignes doivent s'additionner au montant net » |
| **Groupe de champs** | une fois pour chaque instance d'un groupe de champs | l'instance du groupe de champs | les champs du groupe (`group.*`), `header.*`, `doc.*` | un contrôle qui s'applique à chaque instance d'un groupe de champs répété |

Les règles **Table entière** ne proposent que le contrôle **Formula** ; les autres contrôles ne sont pas disponibles à ce niveau. Pour une règle **Groupe de champs**, l'étape 1 affiche un sélecteur **Groupe de champs** (la règle apparaît dans la liste avec le badge *Field group · nom*).

<figure><img src="../../../../.gitbook/assets/validation-rule-field-group-20261207-fr.png" alt="Étape 1 d'une règle de groupe de terrain avec le sélecteur de groupe de terrain à côté du nom et de la clé de la règle"><figcaption><p>Étape 1 d'une règle de groupe de terrain : le sélecteur de groupe de terrain remplace le champ cible. Le sélecteur est vide si aucune mise en page n'a de groupe répétable.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-step1-20261207-fr.png" alt="Étape 1 pour une règle sur une ligne de tableau avec le nom du tableau et la colonne qui affiche l'erreur"><figcaption><p>Une règle sur une ligne de tableau : le tableau et la colonne qui affiche l'erreur</p></figcaption></figure>

### Étape 2 : Applies when

Décidez si la règle s'exécute pour chaque document ou seulement pour certains. Laissez vide pour contrôler tous les documents. Sinon, ajoutez des lignes de condition, par exemple « Document Origin is Deutsch » et « Total Amount greater than 250 », et combinez-les avec **Tous** / **N'IMPORTE LEQUEL** et des groupes imbriqués.

<figure><img src="../../../../.gitbook/assets/validation-cvr-applies-when.png" alt="Une condition Applies when"><figcaption><p>Le contrôle ne s'exécute que pour les documents allemands supérieurs à 250 avec EUR ou sans devise</p></figcaption></figure>

Pour les règles sur les lignes de tableau, la condition peut aussi utiliser les colonnes de la ligne courante, et elle est évaluée **ligne par ligne** : les lignes qui ne correspondent pas ne sont tout simplement pas contrôlées.

<figure><img src="../../../../.gitbook/assets/validation-cvr-row-condition.png" alt="Une condition de ligne"><figcaption><p>Seules les lignes d'article (lignes avec un numéro d'article) sont contrôlées</p></figcaption></figure>

Les conditions sont expliquées en détail (chaque champ, opérateur et règle de comparaison, avec de nombreux exemples) sur la page [Conditions de règle (Applies when)](rule-conditions-applies-when.md).

### Étape 3 : Contrôle (Check) : ce qui doit être vrai

Choisissez un contrôle. Les paramètres sous les cartes changent selon le contrôle choisi.

<figure><img src="../../../../.gitbook/assets/validation-rule-step3-checks-20261207-fr.png" alt="Étape 3 du générateur avec les sept contrôles : Requis, Formule, Modèle, Gamme, Comparer les champs, Valeurs autorisées et Liste des valeurs"><figcaption><p>Les sept contrôles. Required ne nécessite aucun paramètre supplémentaire.</p></figcaption></figure>

#### Required : le champ doit avoir une valeur

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-required.png" alt="un contrôle Required"><figcaption><p>Un contrôle Required : aucune configuration supplémentaire</p></figcaption></figure>

Échoue lorsque le champ est vide (absent ou ne contenant que des espaces). Aucun paramètre supplémentaire.

Utilisez-le avec **S'applique lorsque** pour rendre un champ obligatoire **sous condition**. Un champ qui doit toujours être renseigné se configure plutôt comme champ obligatoire dans les paramètres du champ.

> *Supplier Tax ID est obligatoire* : applies when *Document Origin is Deutsch* et *Total Amount greater than 250*.

#### Formula : les montants doivent s'additionner

Une comparaison arithmétique. L'expression contient exactement **une** comparaison (`==`, `!=`, `>`, `>=`, `<`, `<=`) ; les deux côtés peuvent utiliser `+ - * /`, des nombres, des parenthèses et des références de champs.

<figure><img src="../../../../.gitbook/assets/validation-rule-formula-20261207-fr.png" alt="Une règle sur table entière avec le contrôle Formule, une tolérance et des espaces réservés dans le message d'erreur"><figcaption><p>Une formule sur tout le tableau avec une tolérance et des espaces réservés dans le message. Les règles sur table entière ne proposent que le contrôle Formule.</p></figcaption></figure>

* Cliquez sur les puces sous l'expression pour insérer des fonctions et des préfixes de champ : `sum()`, `count()`, `min()`, `max()`, `default()`, `coalesce()`, `header.`, `doc.`. Pendant que vous saisissez un nom de champ, une liste des champs correspondants s'ouvre.
* `sum(row.NET_AMOUNT)`, `count(row.ITEM_NUMBER)`, `min(...)`, `max(...)` fonctionnent sur toutes les lignes et ne sont disponibles qu'au niveau **Table entière**. `count()` compte les lignes dans lesquelles la colonne est renseignée.
* `default(header.discount, 0)` utilise `0` lorsque le champ est vide ; `coalesce(header.a, header.b, 0)` utilise la première valeur renseignée.
* **Tolérance** : pour `==` et `!=`, les écarts jusqu'à ce montant sont considérés comme égaux. Utilisez `0.01` ou `0.05` pour absorber les arrondis. Elle n'a aucun effet sur `<`, `>`, `<=` et `>=`.
* Les montants vides ou illisibles comptent pour `0`. Une division par zéro ignore la règle au lieu de provoquer une erreur.
* Dans le message d'erreur, `{actual}` est remplacé par le résultat du côté gauche et `{expected}` par le résultat du côté droit.

Exemples :

| Objectif | Niveau | Expression | Tolérance |
| --- | --- | --- | --- |
| Les totaux d'en-tête sont cohérents | Header field | `header.total_amount == header.total_net_amount + header.total_tax_amount` | 0.01 |
| Les lignes s'additionnent au montant net | Whole table | `sum(row.NET_AMOUNT) == header.total_net_amount` | 0.05 |
| Montant de la ligne = quantité × prix unitaire | Table line | `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE` | 0.01 |
| Taxe non supérieure à 19 % du montant net | Header field | `header.total_tax_amount <= header.total_net_amount * 0.19` | – |
| Au moins une ligne | Whole table | `count(row.ITEM_NUMBER) >= 1` | 0 |

#### Pattern : correspondre à un format / une expression régulière

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-pattern.png" alt="un contrôle Pattern"><figcaption><p>Un contrôle Pattern avec une expression régulière</p></figcaption></figure>

La valeur doit correspondre à une **expression régulière**. L'expression recherche dans la valeur ; ancrez-la donc avec `^` (début) et `$` (fin) lorsque la valeur entière doit correspondre. Cochez **Correspondance insensible à la casse** si la casse n'a pas d'importance.

| Format | Expression régulière |
| --- | --- |
| `INV-` suivi de six chiffres | `^INV-\d{6}$` |
| Numéro de TVA allemand | `^DE\d{9}$` |
| Commande d'achat commençant par 45 et comportant 10 chiffres | `^45\d{8}$` |
| Uniquement des chiffres | `^\d+$` |
| IBAN (contrôle approximatif) | `^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$` |

#### Range : entre un minimum et un maximum

Les bornes se saisissent comme des nombres simples : un signe facultatif et des chiffres, la virgule étant acceptée comme séparateur décimal (`0,5`). Les séparateurs de milliers, les exposants et les mots sont refusés à l'enregistrement, avec un message indiquant que la borne n'est pas un nombre. Saisissez au moins une borne, car une plage sans minimum ni maximum n'est pas enregistrée, et gardez le minimum inférieur ou égal au maximum.

<figure><img src="../../../../.gitbook/assets/validation-rule-line-range-20261207-fr.png" alt="Une règle sur ligne de tableau avec le contrôle Gamme et un minimum de 0,01"><figcaption><p>Range avec un minimum uniquement : les quantités doivent être d'au moins 0.01</p></figcaption></figure>

La valeur doit être un nombre compris entre **Minimum** et **Maximum** (inclus). Renseignez l'un des deux ou les deux. Une valeur qui n'est pas un nombre échoue. Les montants formatés tels que `1.234,56` sont compris.

#### Compare fields : par exemple, date d'échéance ≥ date de facture

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-compare.png" alt="un contrôle Compare fields"><figcaption><p>Compare fields : comparer un champ avec un autre champ, avec aujourd'hui ou une valeur fixe</p></figcaption></figure>

Compare la valeur d'un champ avec un autre champ, avec **aujourd'hui** ou avec une valeur fixe, à l'aide de *equal to*, *not equal to*, *greater than*, *less than*, *on or after (≥)* ou *on or before (≤)*. Les nombres sont comparés comme des nombres et les dates comme des dates.

* Date d'échéance **à compter de (≥)** Date de facture
* Invoice Date **on or before (≤)** aujourd'hui : aucune facture datée dans le futur
* Discount **moins que** 100

#### Valeurs autorisées : à partir d'une liste fixe

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-allowed.png" alt="un contrôle Allowed values"><figcaption><p>Allowed values : une valeur par ligne, éventuellement sans tenir compte de la casse</p></figcaption></figure>

La valeur doit être l'une des valeurs que vous saisissez, **une valeur par ligne**. Insensible à la casse en option. Idéal pour les listes courtes et stables (`EUR`, `CHF`, `USD`).

#### List of Values : à partir d'une LOV nommée

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-lov.png" alt="un contrôle List of Values"><figcaption><p>List of Values : les valeurs proviennent d'une liste nommée des paramètres</p></figcaption></figure>

Comme *Allowed values*, mais les valeurs proviennent d'une **Liste des valeurs** partagée, gérée sous **Settings › List of Values**. Choisissez la liste au lieu de la ressaisir ; lorsque la liste change, la règle utilise les nouvelles valeurs (après un court délai de mise en cache). Seules les valeurs des entrées de la liste comptent, pas leurs libellés.

{% hint style="info" %}
À l'exception de **Required**, chaque contrôle **réussit lorsque la valeur est vide**. Une règle Pattern sur le Purchase Order ne se plaint pas des factures sans commande d'achat. Si une valeur vide pose aussi problème, ajoutez une règle Required, ou limitez la règle avec *Applies when … is not empty*.
{% endhint %}

#### Message d'erreur et code d'erreur

* **Message d'erreur affiché à l'utilisateur en cours de traitement** : le texte affiché sur l'écran de validation. Indiquez ce qui ne va pas **et** ce qu'il faut faire : « Le numéro fiscal du fournisseur est manquant. Les factures allemandes de plus de 250 EUR doivent l'indiquer. »
* **Code d'erreur** : un court code technique, par exemple `REQUIRED_CONDITIONAL`, `FORMAT_MISMATCH`, `OUT_OF_RANGE`, `DATE_ORDER`, `LINES_HEADER_MISMATCH`, `VALUE_NOT_ALLOWED`. Il apparaît dans les exportations et les journaux et permet de regrouper les erreurs.

## Tester la règle

Cliquez sur **Test rule** pour exécuter la version actuelle de la règle (enregistrée ou non) sur un document. Saisissez un **ID du document**, ou passez à **Par document JSON** et collez des données extraites. **Rien n'est enregistré**, et le document n'est pas modifié.

Le résultat correspond à l'un des trois cas suivants :

| Résultat | Signification |
| --- | --- |
| **Règle non respectée — erreur signalée** | La condition correspondait et le contrôle a échoué. Le message est affiché exactement comme l'utilisateur le verrait. |
| **La règle a été adoptée.** | La condition correspondait et le contrôle a réussi. Les règles sur les lignes de tableau affichent le résultat par ligne (« 4 of 4 checked rows passed »). |
| **Règle ignorée — portée non correspondante** | La condition *Applies when* était fausse pour ce document ; rien n'a donc été contrôlé et aucune erreur n'a été levée. |

<figure><img src="../../../../.gitbook/assets/validation-cvr-test-dialog.png" alt="Test rule : règle en échec"><figcaption><p>La facture allemande n'a pas de numéro fiscal du fournisseur : la règle échoue avec le message configuré</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-test-skipped.png" alt="Test rule : règle ignorée"><figcaption><p>La même règle avec le seuil relevé à 1000 : la facture (469.18) n'entre pas dans la portée, la règle est donc ignorée</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-test.png" alt="Test rule : résultats par ligne"><figcaption><p>Une règle sur les lignes de tableau indique chaque ligne contrôlée</p></figcaption></figure>

Testez chaque nouvelle règle sur au moins un document qui doit échouer, un qui doit réussir et un qui doit être ignoré.

## Quand les règles s'exécutent

* **Pendant le traitement**, avec les autres validations, après l'extraction et les règles de transformation.
* **À chaque enregistrement** du document sur l'écran de validation.
* **Après une modification de règle**, les documents existants ne sont **pas** tous recontrôlés d'un seul coup. Chaque document est recontrôlé avec les nouvelles règles à son prochain enregistrement ou retraitement. Les documents déjà exportés ne sont pas concernés.
* Les règles de gravité Erreur s'exécutent avant celles de gravité Avertissement ; au sein de chaque groupe, l'ordre est déterminé par la clé de règle. Il n'existe aucun réglage de priorité. Un champ n'affiche qu'**une** erreur : si deux règles échouent sur le même champ, la première l'emporte ; les suivantes ne l'écrasent pas.
* Les avertissements sont collectés séparément et ne masquent jamais une erreur : un champ qui échoue aussi à une règle bloquante n'affiche que l'erreur, et il n'y a rien à y reconnaître.
* Si une règle ne peut pas être évaluée (par exemple une division par zéro dans une formule), elle est ignorée. Une règle défectueuse ne marque jamais un document comme invalide par erreur.

## Confirmer un avertissement sur l'écran de validation <a id="acknowledge"></a>

Une règle en échec de gravité **Avertissement** retient le document comme une erreur : tant que le champ n'est pas reconnu, le document ne peut pas être validé. La différence tient à ce que l'utilisateur doit faire.

Sur l'écran de validation, le message de la règle apparaît sous le champ, avec le bouton **Reconnaître**. Un clic confirme tous les avertissements de ce champ sans modifier sa valeur. Le message est alors remplacé par la note **Compris. La modification de la valeur demande à nouveau confirmation.**

La confirmation est liée à la valeur pour laquelle elle a été donnée. Si l'utilisateur modifie la valeur, la réextrait, ou si le champ est recontrôlé avec un résultat différent, l'avertissement réapparaît et doit être confirmé de nouveau. Un champ qui affiche une erreur bloquante ne peut pas être reconnu : corrigez-y la valeur.

Sur un document en lecture seule, le bouton n'est pas affiché : un avertissement doit donc y être résolu par une personne qui peut modifier le champ.

Le bouton **Reconnaître** est proposé pour les champs d'en-tête.

## Journaux <a id="logs"></a>

Activez **Log execution** dans une règle pour enregistrer ses évaluations. L'option est désactivée par défaut. Chaque évaluation apparaît alors sous **Document Types → (type de document) → Logs**, avec le résultat (**passed**, **failed** ou **skipped**), le document et la trace de la condition qui explique pourquoi. La même page affiche les journaux des règles de transformation et de sélection de mise en page.

Recherchez par clé de règle, ID de règle ou document, et affinez la liste par type de règle, résultat, exécution ou non de la règle et plage de dates. Voir [Journaux d'exécution des règles](rule-execution-logs.md) pour les filtres, les colonnes, le détail des entrées et les remarques sur la croissance des tables. Désactivez à nouveau **Log execution** lorsque vous avez terminé d'analyser la règle.

## Recettes

Copiez ces règles comme point de départ. Les clés de champs et de colonnes sont celles du type de document standard **Invoice** ; adaptez-les à vos types de documents.

**1. Numéro fiscal du fournisseur pour les factures allemandes supérieures à 250 EUR**
Header field · Error · rattaché à *Supplier Tax ID* · Applies when **Tous** : *Document Origin* is *Deutsch*, *Total Amount* greater than *250* · Contrôle **Required** · Message « Le numéro fiscal du fournisseur est manquant. Les factures allemandes de plus de 250 EUR doivent l'indiquer. » · Code `REQUIRED_CONDITIONAL`.

**2. Les totaux d'en-tête s'additionnent** (variante plus stricte de la règle système par défaut active `totals_sum_check_*`)
Header field · Error · rattaché à *Total Amount* · toujours · **Formule** `header.total_amount == header.total_net_amount + header.total_tax_amount`, tolérance `0.01` · Message « Le total {actual} ne correspond pas au net plus la taxe ({expected}). »

**3. Les lignes s'additionnent au montant net** (similaire à la règle système par défaut inactive `lines_sum_matches_net`)
Whole table · Error · rattaché à *Total Net Amount* · toujours · **Formule** `sum(row.NET_AMOUNT) == header.total_net_amount`, tolérance `0.05` · Message « Les montants nets des lignes totalisent {actual}, mais le montant net de la facture est {expected}. » · Code `LINES_HEADER_MISMATCH`.

**4. La quantité doit être positive sur les lignes d'article**
Table line · Error · tableau `INVOICE_TABLE`, colonne `QUANTITY` · Applies when *row.ITEM_NUMBER* is not empty · **Gamme** minimum `0.01` · Code `OUT_OF_RANGE`.

**5. Montant de la ligne = quantité × prix unitaire**
Table line · Warning · colonne `NET_AMOUNT` · toujours · **Formule** `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`, tolérance `0.01`.

**6. Format du numéro de facture d'un fournisseur**
Header field · Error · *Invoice Number* · Applies when *Supplier ID* is *20723* · **Modèle** `^INV-\d{6}$`.

**7. Date d'échéance non antérieure à la date de facture**
Header field · Error · *Due Date* · toujours · **Comparer les champs** Due Date *on or after (≥)* Invoice Date · Code `DATE_ORDER`.

**8. Aucune facture datée dans le futur**
Header field · Error · *Invoice Date* · toujours · **Comparer les champs** Invoice Date *on or before (≤)* aujourd'hui.

**9. Uniquement les devises approuvées (confirmer au lieu de corriger)**
Header field · **Avertissement** · *Currency* · toujours · **Liste des valeurs** *approved_currencies* · Code `VALUE_NOT_ALLOWED`. L'utilisateur doit confirmer l'avertissement avant que le document puisse être validé.

**10. Commande d'achat obligatoire au-dessus de 5 000**
Champ d'en-tête · Erreur · *Bon de commande* · S'applique lorsque *Montant total* supérieur à *5000* · **Required**.

## Bonnes pratiques

* **Commencez par un avertissement.** Comme l'enregistrement active immédiatement une règle, choisissez la gravité **Avertissement** pour une nouvelle règle, observez-la pendant quelques jours (Test rule, journaux), puis passez-la en **Erreur**. Les utilisateurs ne sont pas obligés de corriger la valeur, mais ils sont bloqués jusqu'à ce qu'ils aient confirmé chaque occurrence.
* **Une règle, un message.** Plusieurs petites règles avec des messages clairs sont plus faciles à comprendre qu'une grande formule.
* **Utilisez Applies when plutôt que des copies.** Une règle avec une condition vaut mieux que cinq copies pour cinq fournisseurs.
* **Soyez tolérant avec les montants.** Donnez toujours une tolérance aux formules de montants.
* **Nommez les règles d'après la règle métier**, pas d'après la technique (« Date d'échéance non antérieure à la date de facture », et non « Règle de comparaison 3 »).

## Dépannage

| Symptôme | Ce qu'il faut vérifier |
| --- | --- |
| La règle ne lève jamais d'erreur | La fonctionnalité est-elle activée pour le type de document et la règle **Active** ? Exécutez **Test rule** sur le document : « skipped » signifie que *Applies when* était faux. |
| Un champ vide n'est pas signalé | Seul **Required** signale les valeurs vides. Ajoutez une règle Required. |
| Les contrôles du montant des lignes ne s'exécutent pas | Les règles système par défaut `line_total_math*` sont inactives par défaut. Activez celle qui convient, ou créez une règle Formula (recette 5). Le contrôle des totaux est une règle système par défaut active. |
| Une règle modifiée n'a aucun effet sur un document | Les documents sont recontrôlés à leur prochain enregistrement. Enregistrez ou retraitez le document. |
| Un Pattern correspond à des valeurs qu'il ne devrait pas | Les motifs recherchent à l'intérieur de la valeur. Ancrez avec `^` et `$`. |
| Une seule de deux erreurs est affichée sur un champ | Un champ n'affiche que la première règle en échec (les erreurs avant les avertissements). Rattachez l'une des règles à un autre champ, ou fusionnez-les en une seule règle. |
| Les colonnes de tableau manquent dans *Applies when* | Elles ne sont disponibles qu'au niveau **Ligne du tableau**. |
| La règle système par défaut ne peut pas être modifiée | Cliquez sur **Customize** pour créer votre propre copie. |

## Voir aussi

* [Conditions de règle (Applies when)](rule-conditions-applies-when.md) : les conditions en détail
* [Règles de transformation](transformation-rules/) : corrigez les valeurs avant leur validation
* [Règles de sélection de mise en page](layout-manager/layout-selection-rules.md) : choisissez la mise en page utilisée par un document
* [Paramétrage de la validation et du score de correspondance](fields/setting-validation-and-match-score.md) : paramètres de validation par champ

**Comment rendre le numéro de facture obligatoire ?** · [Champs et règles](../../../../practice/50-cases.md#set-3)
