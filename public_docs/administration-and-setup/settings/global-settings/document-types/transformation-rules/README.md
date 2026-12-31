# Règles de transformation

## De la valeur extraite à la vérification en aval

<figure><img src="../../../../../.gitbook/assets/process-transformation-en-20261103.png" alt="How transformation rules work: An extracted value becomes a specifically processed value."><figcaption><p><em>Illustration · anglais</em> — Une valeur extraite devient une valeur traitée de manière spécifique. Le schéma est schématique ; les paramètres actifs de votre organisation déterminent le comportement réel.</p></figcaption></figure>

Une transformation modifie des données existantes ; elle n'exécute pas à nouveau l'OCR. Elle lit une entrée, vérifie sa condition, exécute les étapes configurées et réécrit le résultat. Si la condition n'est pas remplie, la règle est ignorée.

**Exemple :** Une cellule de tableau de données contient `STK`. Un mappage de valeurs qui s'applique au fournisseur écrit `PCE`. Le PO matching en aval utilise ensuite le code d'unité normalisé. Testez également une valeur déjà normalisée et une valeur à laquelle la règle ne doit pas s'appliquer.

1. **Déclencheur :** Les règles s'exécutent après l'extraction, puis de nouveau chaque fois que le document est enregistré avec des données d'extraction modifiées. L'option **Also run after master data lookup** ajoute une passe supplémentaire après le lookup des données de base et avant le rapprochement des commandes d'achat.
2. **Ordre :** Au sein d'une exécution, les périmètres sont traités dans cet ordre : règles **Header field** et **Field group** ensemble (par priorité) → **Routing** → **Table rows** → **Table column**. Dans un périmètre, la priorité et la clé de règle déterminent l'ordre. Toutes les règles correspondantes s'exécutent, l'une après l'autre ; il n'y a pas de « première correspondance gagnante » (voir [Quand plusieurs règles écrivent la même cible](#quand-plusieurs-regles-ecrivent-la-meme-cible)).
3. **Effet :** Une règle de tableau de données peut modifier ou supprimer des lignes. Cela peut changer le nombre de lignes et les conditions préalables au rapprochement de commandes d'achat. Le remplacement de lignes déjà rapprochées peut supprimer une affectation existante.
4. **Contrôle :** Comparez l'entrée, l'aperçu et le résultat enregistré. Lorsque la journalisation d'exécution est activée, la trace de condition montre pourquoi une règle a été appliquée ou ignorée.

**Vérifier les répétitions :** Une règle ne doit pas modifier à chaque enregistrement la valeur qu'elle a déjà préparée. Utilisez des étapes idempotentes appropriées, une source inchangée ou l'exécution unique prévue. Les détails et les exemples suivent ci-dessous ; les [règles de PO matching](../more-settings/purchase-order/purchase-order-matching-rules.md) expliquent le mappage en aval.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules/v1/fr.mp4" %}

## Exemple pratique

[Corriger une erreur OCR dans un numéro de commande](correct-po-number-ocr-error.md) : remplacez le préfixe `060` concerné par `06O`, conservez les caractères restants et vérifiez les valeurs non concernées.

## Vue d'ensemble

**Périmètre :** Une règle s'applique à l'un des éléments suivants :

* un **header field** (numéro de facture, devise, identifiant fiscal du fournisseur …),
* un **field group** : un champ dans un groupe répétable de la mise en page, traité une fois par copie du groupe,
* une **column** dans chaque ligne d'un tableau de données (unité, numéro d'article, base de prix …),
* les **rows** d'un tableau de données (les vider, ajouter une ligne),
* un **attribut du document** — aujourd'hui la sous-organisation à laquelle il appartient (**Routing**).

Chaque règle **lit** une valeur, la fait passer par un court **pipeline** d'étapes et **réécrit** le résultat. Les règles s'exécutent avant le rapprochement des commandes d'achat ; voir [Quand les règles s'exécutent](#quand-les-regles-sexecutent) pour les passes exactes. Si une règle doit s'exécuter dans un ordre fixe par rapport à la validation ou aux scripts, consultez d'abord le journal d'exécution.

Les règles de transformation remplacent la plupart des petits scripts que les organisations écrivaient pour « toujours nettoyer ce champ », « mapper les codes d'unité de ce fournisseur », « ajouter le préfixe attendu par notre ERP » ou « fusionner les lignes de ce fournisseur en une seule ligne de total » — avec un formulaire, un aperçu en direct et sans code.

### Problèmes qu'elles résolvent

| Exigence                                                                                     | Règle                                                                                              |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| Un fournisseur imprime le numéro de facture sans le préfixe `INV-` attendu par notre ERP      | Champ d'en-tête _Invoice Number_, uniquement pour ce fournisseur : Trim → UPPERCASE → Affix : ajouter le préfixe `INV-` |
| Les fournisseurs envoient des codes d'unité allemands (`STK`, `Std`), l'ERP attend des codes UN/ECE (`PCE`, `HUR`) | Colonne de tableau de données _UNIT_ : Map values `STK → PCE`, `KG → KGM`, `Std → HUR`             |
| Les numéros d'article arrivent avec un préfixe tel que `Art.-Nr. 4711`                        | Colonne _ITEM\_NUMBER_ : Affix : supprimer le préfixe `Art.-Nr.`                                   |
| Les identifiants fiscaux contiennent des espaces et des points                               | Champ d'en-tête _Supplier Tax ID_ : Sanitise, conserver l'alphanumérique                           |
| Un fournisseur est rapproché sur le total, pas sur les lignes                                | Table rows : Clear all rows → Add a row with le montant net                                        |
| Tous les documents de certains fournisseurs appartiennent à une sous-organisation            | Routing : définir la sous-organisation lorsque _Supplier ID is one of …_                           |
| Les dates doivent être écrites dans un format fixe dans un champ de texte libre              | Champ d'en-tête : Reformat date `%d.%m.%Y`                                                          |
| Le numéro de commande se trouve dans le mauvais champ (par exemple dans _Invoice Number_)    | Champ d'en-tête _Purchase Order_ : lire depuis _Invoice Number_, uniquement lorsque _Purchase Order is empty_ |
| Le numéro de commande comporte des zéros initiaux ou un préfixe que la commande d'achat n'a pas | Champ d'en-tête _Purchase Order_ : Trim `0` à gauche, ou Affix : supprimer le préfixe              |
| Les numéros d'article diffèrent des lignes de commande d'achat par la casse, les espaces ou les préfixes | Colonne _ITEM\_NUMBER_ : Affix : supprimer le préfixe → Sanitise → UPPERCASE                       |

## Activer les règles de transformation

Les règles de transformation sont activées **par type de document** par un **administrateur de l'organisation**. Le commutateur est **désactivé par défaut** : tant qu'il est désactivé pour un type de document, aucune de ses règles ne s'exécute, même si des règles existent.

1. Accédez à **Settings → Document Processing → Document Types**.
2. Cliquez sur l'icône **settings** (engrenage) sur la carte du type de document.
3. Ouvrez **Transformation Rules** et activez le commutateur (il est désactivé tant que vous ne l'avez pas fait). Cliquez sur **Manage transformation rules** pour ouvrir la liste.

<figure><img src="../../../../../.gitbook/assets/doc-type-rule-toggles-20261207-fr.png" alt="Les boutons de règles dans les paramètres supplémentaires d'un type de document, dont Règles de transformation"><figcaption><p>Le commutateur Transformation Rules dans les paramètres supplémentaires d'un type de document</p></figcaption></figure>

La carte du type de document affiche désormais un lien **Transformation Rules**, ainsi qu'un lien **Logs** pour les journaux d'exécution.

## La liste des règles

La liste affiche toutes les règles du type de document, triées par **priorité** puis par nom. Ce n'est **pas** l'ordre dans lequel les règles s'exécutent : lorsqu'un document est traité, le périmètre passe en premier (voir [Quand les règles s'exécutent](#quand-les-regles-sexecutent)) ; la priorité ne détermine que l'ordre à l'intérieur d'un périmètre.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-list-20261207-fr.png" alt="La liste des règles de transformation avec les numéros de rang, les filtres de périmètre, les boutons Exporter et Importer et le menu ouvert d'une règle"><figcaption><p>La liste des règles : rang, filtres de périmètre en haut, Exporter et Importer dans la barre d'outils et menu de ligne d'une règle.</p></figcaption></figure>

### Ce qu'affiche une carte de règle

* **Numéro de rang et poignée de déplacement** à gauche (voir [Modifier l'ordre](#modifier-lordre)).
* Le **nom** de la règle et le résumé d'une phrase de ce qu'elle fait.
* Des **pastilles** : le périmètre (**Header**, **Table rows**, **Table column**, **Field group**, **Routing**), le nombre d'étapes, **once per doc** (Run only once per document), **after lookup** (Also run after master data lookup), la source de la règle (voir ci-dessous), **created via assistant/MCP** (la règle a été créée par l'assistant de paramètres ou via l'interface MCP, et non dans l'éditeur) et **Log execution** lorsque la journalisation est activée.
* Qui a modifié la règle et quand.
* Un commutateur **Active**. Désactiver une règle la conserve mais l'empêche de s'exécuter. Activer ou désactiver une règle **System default** crée votre propre copie de celle-ci.
* Un menu **⋮** avec **Customize** (règles System default), **Duplicate**, **Reset to default** (règles système personnalisées) et **Delete**.

Au-dessus de la liste, vous pouvez rechercher, filtrer par périmètre (**All**, **Header**, **Table**, **Column**, **Group**, **Routing**) et par **Active / Inactive**, et utiliser **Export**, **Import** et **New rule**.

Les règles proviennent de trois sources, comme pour les règles de validation, affichées en trois couleurs avec une légende : les règles **System default** fournies avec DocBits (utilisez **Customize** pour en obtenir une copie modifiable), les règles système **Customized** (**Reset to default** restaure l'original) et les règles **Custom** que vous avez créées.

### Modifier l'ordre

Glissez une carte de règle par sa poignée vers une nouvelle position. DocBits enregistre le nouvel ordre comme **priorité** des règles (0, 1, 2 …) ; les règles dont le numéro est plus bas s'exécutent plus tôt dans leur périmètre. Seules les règles dont la position a changé sont enregistrées. Le glisser-déposer n'est disponible que tant qu'aucune recherche ou aucun filtre n'est actif. Si vous déplacez une règle **System default**, DocBits crée d'abord votre propre copie de celle-ci.

Utilisez l'ordre de façon réfléchie lorsque deux règles écrivent la même cible (voir ci-dessous).

### Exporter et importer des règles

**Export** ouvre un sélecteur dans lequel vous choisissez les règles à exporter ; DocBits les télécharge dans un fichier JSON (`transformation_rules_<type de document>_<date>.json`). **Import** accepte un tel fichier par glisser-déposer ou par sélection de fichier. Si une règle portant la même clé existe déjà, vous choisissez comment traiter le conflit :

* **Skip** : conserver la règle existante et ignorer la règle importée.
* **Rename** : importer la règle sous une nouvelle clé à côté de la règle existante.

À la fin de l'import, une liste de résultats indique pour chaque règle si elle a été **created**, **revived**, **renamed**, **skipped** ou **failed**. Utilisez l'export et l'import pour déplacer des règles entre des types de documents ou des environnements. Vérifiez les règles importées dans l'aperçu en direct avant de vous y fier.

<figure><img src="../../../../../.gitbook/assets/transformation-export-picker-20261207-fr.png" alt="Le sélecteur d'exportation de la liste des règles de transformation pour choisir les règles à exporter"><figcaption><p>Le sélecteur d'exportation : choisissez les règles qui vont dans le fichier JSON.</p></figcaption></figure>

## Créer une règle

Cliquez sur **New rule**. L'éditeur comporte trois étapes à gauche et un aperçu **Live preview** à droite. En haut, il résume la règle en une phrase pendant que vous la construisez.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-scope-20261207-fr.png" alt="Les cartes de périmètre de l'éditeur de règles : Champ d'en-tête, Lignes du tableau, Colonne du tableau, Groupe de terrain et Routage"><figcaption><p>Les cinq cartes de périmètre de l'éditeur de règles : Header field, Table rows, Table column, Field group et Routing.</p></figcaption></figure>

### Étape 1 — Quoi et où

**Que modifie cette règle ?** — le périmètre :

| Périmètre        | Modifications                                              | Cible                                               | S'exécute         |
| ---------------- | --------------------------------------------------------- | --------------------------------------------------- | ----------------- |
| **Header field** | une valeur par document                                    | un champ d'en-tête, par ex. _Invoice Number_         | une fois par document |
| **Table rows**   | des lignes entières — les vider ou ajouter des lignes      | un tableau de données, par ex. `INVOICE_TABLE`      | une fois par document |
| **Table column** | une valeur dans chaque ligne de ligne                      | un tableau de données et une colonne, par ex. `INVOICE_TABLE` / `UNIT` | une fois par ligne |
| **Field group**  | un champ dans un groupe répétable de la mise en page (sous-groupe) | un groupe de champs et le champ qu'il contient ; la source peut être un autre champ du même groupe | une fois par copie du groupe |
| **Routing**      | un attribut du document — aujourd'hui la sous-organisation | _sous-organisation_                                 | une fois par document |

Avec **Field group**, vous choisissez aussi le groupe sous **Field group** ; le sélecteur est vide si aucune mise en page du type de document n'a de groupe répétable. Saisissez ensuite le **Rule Name** (le **Rule key** est généré à partir de celui-ci), choisissez le **Target field** / **Table name** / **Target column**, et éventuellement une **Description**. **Log execution** écrit une entrée de journal par application — utile pendant que vous ajustez une règle.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-field-group-20261207-fr.png" alt="Étape 1 d'une règle de transformation avec le périmètre Groupe de terrain sélectionné et le sélecteur de groupe de terrain"><figcaption><p>Étape 1 avec le périmètre Field group : choisissez le groupe, puis le champ cible à l'intérieur.</p></figcaption></figure>

### Étape 2 — Quand elle s'exécute

* **Always** — la règle s'exécute sur chaque document du type.
* **Only when…** — la règle ne s'exécute que si une condition est vraie, par exemple _Supplier ID is HP0000278_. Pour les règles **Table column**, la condition peut utiliser les colonnes de la ligne courante et est vérifiée ligne par ligne. Voir [Rule Conditions (Applies when)](../rule-conditions-applies-when.md) pour tous les champs, opérateurs et exemples. Une condition peut aussi examiner le texte du document lui-même (champs **Document text** tels que _Document Content_ et _First Page Content_, marqués **Slower**) — voir [Document text](../rule-conditions-applies-when.md#document-text-doc).

Deux options contrôlent la fréquence d'application de la règle :

| Option                                            | Effet                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Run only once per document**                    | Normalement, les règles s'exécutent à nouveau à chaque enregistrement. Activée, la règle s'applique **au plus une fois** à un document et en a ensuite terminé avec lui. Une passe où les conditions ne correspondent pas ne compte pas, la règle peut donc encore s'appliquer lors d'un enregistrement ultérieur. Nécessaire pour les étapes qui modifieraient à nouveau la valeur à chaque enregistrement (voir [Idempotence](.#execution-unique-et-idempotence)) et pour les règles de tableau de données qui ne doivent pas reconstruire les lignes. |
| **Also run after master data lookup**             | Exécute la règle dans une passe supplémentaire, après le remplissage des données de lookup (par exemple les données de base fournisseur) et avant le rapprochement de commandes d'achat. À utiliser lorsque la règle a besoin d'une valeur fournie par un lookup. La règle s'exécute aussi aux étapes habituelles. Une règle à exécution unique avec cette option est retenue pendant la passe après extraction ; si le lookup est ignoré, une passe ultérieure peut encore l'appliquer. |

### Étape 3 — Le pipeline

<figure><img src="../../../../../.gitbook/assets/s150-transformation-rule-pipeline-fr.png" alt="Étape Supprimer les espaces entre la lecture et l’écriture du champ"><figcaption><p>La règle lit la valeur du champ, retire les espaces au début et à la fin, puis écrit le résultat dans le champ cible.</p></figcaption></figure>

* **Read from** — **le champ (ou la colonne) lui-même**, ou **un autre champ**. Lire depuis un autre champ permet de remplir un champ à partir d'un autre, par exemple copier le numéro de commande d'achat depuis un champ de texte libre.
* **Steps** — la valeur traverse les étapes **de haut en bas** ; la sortie d'une étape est l'entrée de la suivante. Ajoutez des étapes avec **+ Add a step**, réorganisez-les avec les flèches, supprimez-les avec **✕**. Chaque étape affiche à sa droite la valeur intermédiaire de l'échantillon.
* **Write to** — la cible de l'étape 1. DocBits écrit la valeur stockée et actualise ensuite automatiquement la valeur affichée.

### Les étapes

Dans les exemples ci-dessous, `·` marque un espace afin que les espaces de début, de fin et répétés restent visibles. Saisissez un espace réel dans DocBits, pas le symbole `·`.

<figure><img src="../../../../../.gitbook/assets/transformation-step-menu-20261207-fr.png" alt="Le menu des étapes de l'éditeur de règles avec toutes les étapes regroupées par objectif"><figcaption><p>Toutes les étapes, regroupées par objectif</p></figcaption></figure>

| Étape              | Paramètres                                                                                | Exemple d'entrée → sortie                                                                  |
| ------------------ | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| **Change case**    | UPPERCASE, lowercase, Title Case, Capitalise first                                        | `inv-4711` → `INV-4711`                                                                    |
| **Trim**           | side (both, left, right) ; caractères (vide = espaces)                                    | `··4711·` → `4711` ; avec les caractères `0` et side left : `004711` → `4711`           |
| **Pad**            | longueur, caractère de remplissage, côté                                                  | longueur 10, `0`, left : `4711` → `0000004711`                                             |
| **Truncate**       | longueur maximale                                                                         | 10 : `ABCDEFGHIJKL` → `ABCDEFGHIJ`                                                         |
| **Affix**          | ajouter un préfixe, ajouter un suffixe, supprimer le préfixe, supprimer le suffixe ; texte | ajouter le préfixe `INV-` : `4711` → `INV-4711` ; supprimer le préfixe `Art.-Nr.` : `Art.-Nr. 4711` → `4711` |
| **Sanitise**       | conserver uniquement (alphanumérique, lettres, chiffres, alphanumérique + espace) ou supprimer des caractères donnés | conserver l'alphanumérique : `DE 123.456.789` → `DE123456789`                              |
| **Take a slice**   | début, longueur ou fin                                                                    | début 0, longueur 4 : `2026-09-29` → `2026`                                                 |
| **Extract**        | motif, groupe de capture                                                                  | motif `PO[- ]?(\d+)`, groupe 1 : `Order PO-45001234` → `45001234`                          |
| **Find & replace** | motif, remplacer par, nombre d'occurrences (0 = toutes)                                   | motif `\s+`, remplacer par un espace : `ACME····GmbH` → `ACME·GmbH`                         |
| **Map values**     | mappages (from → to), valeur en cas d'absence de correspondance (vide = conserver l'entrée), ignorer la casse | `STK → PCE` : `stk` → `PCE`                                                                |
| **Reformat date**  | motif de sortie (`%d.%m.%Y`, `%m/%d/%Y`, `%Y-%m-%d`, `%d %b %Y`)                          | `%d.%m.%Y` : `2026-09-29` → `29.09.2026`                                                   |
| **Format number**  | locale (de\_DE, en\_US, en\_GB, fr\_FR), décimales min. et max.                           | de\_DE, 2 décimales : `1234.5` → `1234,50`                                                 |
| **Fix value**      | la valeur                                                                                 | écrit toujours la valeur, quel que soit le contenu du champ                               |
| **Clear**          | –                                                                                         | vide le champ                                                                              |

**Capitalise first** transforme `hELLO wORLD` en `Hello world` ; **Title Case** le transforme en `Hello World`. Les deux modes passent les lettres restantes en minuscules.

Les règles **Table rows** utilisent deux étapes différentes, qui agissent sur les lignes et non sur les valeurs :

| Étape              | Effet                                                                                                                                                                                           |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Clear all rows** | supprime chaque ligne extraite. Les lignes ajoutées par une étape ultérieure subsistent.                                                                                                        |
| **Add a row**      | ajoute une ligne **après la dernière ligne** ou **avant la première ligne**. Pour chaque colonne, choisissez **Value** (une valeur fixe) ou **Field** (la valeur d'un champ d'en-tête). Les colonnes omises restent vides. |

{% hint style="info" %}
**Reformat date** attend la date telle que DocBits la stocke en interne (`YYYY-MM-DD`). Appliquez-la au champ lui-même, et non à un texte qui contient déjà une date formatée.
{% endhint %}

### Aperçu en direct

L'aperçu en direct exécute la règle sur un échantillon pendant que vous la construisez :

* **Sample input** — saisissez une valeur telle qu'elle proviendrait du document. Pour les règles de tableau de données, saisissez le nombre de lignes extraites (**Sample table**) et les valeurs des champs que lisent les nouvelles lignes (**Row source values**).
* **Condition values** — pour les règles avec condition, saisissez les valeurs des champs de condition. L'aperçu affiche **Conditions match — rule runs** ou **Conditions do not match — rule is skipped**.
* En dessous, vous voyez la valeur après **chaque étape** et le résultat final qui serait écrit (« invoice\_id → INV-230620-03A », ou « unchanged »).

**Espaces dans les valeurs d'échantillon :** le `·` ci-dessous représente un espace ordinaire. Les marqueurs rendent l'entrée lisible ; saisissez de vrais espaces dans **Sample input**.

| Étape                                | Sample input (espaces affichés comme `·`) | Résultat    |
| ------------------------------------ | ---------------------------------- | ----------- |
| Trim, both sides                     | `··4711·`                          | `4711`      |
| Find & replace : `\s+` avec un espace | `ACME····GmbH`                     | `ACME·GmbH` |

Trim supprime les espaces aux extrémités ; il ne réduit pas les espaces entre les mots. Pour Find & replace, saisissez un espace réel dans **Replace with**.

Rien n'est enregistré pendant que vous utilisez l'aperçu. Cliquez sur **Save** pour stocker la règle.

## Exemples

### Nettoyer le numéro de facture d'un fournisseur

Champ d'en-tête **Invoice Number** · uniquement lorsque _Supplier ID is HP0000278_ · Trim → Change case UPPERCASE → Affix ajouter le préfixe `INV-`. Échantillon `··230620-03a·` → `INV-230620-03A` (`·` = un espace). Voir la capture d'écran du pipeline ci-dessus.

### Mapper les codes d'unité

Colonne **INVOICE\_TABLE / UNIT** · toujours · Trim → Map values `STK → PCE`, `KG → KGM`, `Std → HUR`, **Ignore case when matching** activé, valeur sans correspondance vide (conserver l'entrée).

<figure><img src="../../../../../.gitbook/assets/s150-transformation-column-value-map.png" alt="Value mapping for a table column in the transformation editor."><figcaption><p>Mappage de valeurs pour une colonne de tableau de données dans l'éditeur de transformation.</p></figcaption></figure>

### Une seule ligne de total pour un fournisseur rapproché sur le total

Table rows **INVOICE\_TABLE** · uniquement lorsque _Supplier ID is HP0000278_ · Clear all rows → Add a row with `POSITION` = valeur `001`, `QUANTITY` = valeur `1`, `NET_AMOUNT` = champ _Total Net Amount_.

<figure><img src="../../../../../.gitbook/assets/s150-transformation-add-row-columns-fr.png" alt="Ajout d’une ligne dans INVOICE_TABLE avec une valeur pour la colonne CUSTOMER_DISCOUNT"><figcaption><p>Pour chaque colonne de la nouvelle ligne, choisissez un champ ou une valeur fixe. Les colonnes sans affectation restent vides.</p></figcaption></figure>

L'ordre compte : **Clear all rows** doit venir **avant** **Add a row**. L'éditeur vous avertit dans le cas contraire (« Clear all rows runs after Add a row … »), et il avertit aussi si une étape **Add a row** n'est pas précédée de **Clear all rows**, car la règle ajouterait alors une autre copie de la ligne à chaque enregistrement. Associez cette règle à une règle de rapprochement de commandes d'achat sur le total qui est active pour les documents à une seule ligne.

### Remplir la commande d'achat depuis le champ du numéro de facture

Champ d'en-tête **Purchase Order** · uniquement lorsque _Purchase Order is empty_ · **Read from** _Invoice Number_ → Trim → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-po-from-invoice-number.png" alt="The rule builder for the rule that fills Purchase Order from Invoice Number, with the live preview"><figcaption><p>La règle et son aperçu en direct : <code>po-4711</code> devient <code>PO-4711</code> dans <code>purchase_order</code>. Règle d'exemple avec une valeur d'exemple.</p></figcaption></figure>

Certains fournisseurs impriment le numéro de commande là où l'extraction attend le numéro de facture. **Invoice Number** contient alors le numéro de PO et **Purchase Order** est vide, et le matcher de commandes d'achat ne trouve rien à rapprocher. Cette règle copie la valeur avant le début du rapprochement. Un document présentant exactement ce problème peut passer de _not matched_ à _fully matched_ lorsqu'il est enregistré avec la règle. La règle ne s'exécute que tant que **Purchase Order** est vide, elle n'écrase donc jamais un numéro extrait correctement.

### Rendre les numéros d'article comparables pour le rapprochement de commandes d'achat

Colonne **INVOICE\_TABLE / ITEM\_NUMBER** · toujours · Affix : supprimer le préfixe `Art.-Nr.` → Sanitise : conserver l'alphanumérique → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-item-number-compare.png" alt="The rule builder for the item number rule with the live preview"><figcaption><p>L'aperçu en direct montre chaque étape : <code>Art.-Nr. ab-12/3</code> devient <code>AB123</code></p></figcaption></figure>

Si la facture indique `Art.-Nr. ab-12/3` et que la commande d'achat contient `AB123`, les lignes ne correspondent pas. La règle met la valeur de la facture sous la forme utilisée par la commande d'achat. Vérifiez la forme utilisée par vos commandes d'achat et adaptez les étapes.

### Autres exemples

| Objectif                                             | Périmètre                                            | Condition                                 | Étapes                                                   |
| ------------------------------------------------ | ------------------------------------------------ | ----------------------------------------- | ------------------------------------------------------- |
| Supprimer les espaces et les points de l'identifiant fiscal | En-tête _Supplier Tax ID_                        | toujours                                  | Sanitise : conserver l'alphanumérique                    |
| Supprimer le préfixe d'article                       | Colonne _ITEM\_NUMBER_                            | toujours                                  | Affix : supprimer le préfixe `Art.-Nr.`                  |
| Numéros de fournisseur à 10 chiffres                 | En-tête _Supplier ID_                             | toujours                                  | Trim → Pad longueur 10 avec `0`, left                    |
| Extraire le numéro de PO d'un texte de référence     | En-tête _Purchase Order_, lu depuis un autre champ | uniquement lorsque _Purchase Order is empty_ | Extract `PO[- ]?(\d+)`, groupe 1                     |
| Utiliser toujours une seule devise pour un fournisseur | En-tête _Currency_                             | uniquement lorsque _Supplier ID is 10040_ | Fix value `CHF`                                         |
| Supprimer une valeur extraite par erreur             | En-tête _Discount Term_                           | uniquement lorsque _Supplier ID is 20723_ | Clear                                                   |
| Base de prix par unité                               | Colonne _UNIT\_PRICE\_PER_                        | uniquement lorsque _row.UNIT\_PRICE\_PER is empty_ | Fix value `1`                                    |
| Router les fournisseurs vers une sous-organisation   | Routing                                          | _Supplier ID is one of_ `10040, 10041`    | assigner une sous-organisation fixe                     |
| Supprimer les zéros initiaux du numéro de PO         | En-tête _Purchase Order_                          | toujours                                  | Trim caractères `0`, côté left                          |
| Ne conserver que les chiffres du numéro de PO        | En-tête _Purchase Order_                          | toujours                                  | Sanitise : conserver uniquement les chiffres (`PO-45001234` → `45001234`) |
| Tronquer une référence de PO trop longue             | En-tête _Purchase Order_                          | uniquement lorsque _Supplier ID is 20723_ | Truncate à 10 caractères                                |
| Ajouter au numéro de PO le préfixe attendu par votre ERP | En-tête _Purchase Order_                      | uniquement lorsque _Supplier ID is 10040_ | Affix : ajouter le préfixe `4500`                       |
| Écrire les montants comme votre ERP les lit          | En-tête _Total Amount_                            | toujours                                  | Format number, locale `de_DE`, 2 décimales               |
| Supprimer les espaces à l'intérieur des numéros d'article | Colonne _ITEM\_NUMBER_                       | toujours                                  | Sanitise : supprimer les caractères (espace)            |
| Utiliser des majuscules pour les numéros d'article   | Colonne _ITEM\_NUMBER_                            | toujours                                  | Change case UPPERCASE                                   |
| Envoyer les PO d'une usine vers une sous-organisation | Routing                                         | _Purchase Order starts with_ `4500`       | assigner une sous-organisation fixe                     |

## Règles de Routing (sous-organisation)

Une règle **Routing** ne modifie pas un champ. Elle appose un attribut sur le document lorsque ses conditions correspondent — aujourd'hui la **sous-organisation**. Choisissez **Assign a fixed sub-organisation** et sélectionnez-la dans la liste, ou **Map from a field** pour mapper les valeurs d'un champ extrait vers des sous-organisations. Le document appartient alors à cette sous-organisation, avec ses utilisateurs, ses permissions et ses paramètres. Une valeur qui n'est pas une sous-organisation valide n'est jamais écrite.

## Quand les règles s'exécutent

* **Pendant le traitement**, après l'extraction, avec une passe supplémentaire après le lookup des données de base pour les règles dont **Also run after master data lookup** est activé. Une règle à exécution unique avec cette option est retenue pendant la passe après extraction ; si le lookup est ignoré, une passe ultérieure peut encore l'appliquer. L'ordre relatif des scripts dépend de leur déclencheur.
* À **chaque enregistrement** du document lorsque les données extraites ont changé. Les règles sans **Run only once per document** sont appliquées à chaque fois.
* Au sein d'une passe, les règles s'exécutent dans cet ordre : règles **Header** et **Field group** ensemble (par priorité) → **Routing** → **Table rows** → **Table column**. Une règle de colonne s'applique donc aussi aux lignes qu'une règle de tableau de données vient d'ajouter. Au sein d'un périmètre, les règles s'exécutent par priorité, puis par clé de règle. L'ordre de la liste dans la page des paramètres (priorité sur tous les périmètres) n'est donc pas l'ordre d'exécution entre périmètres.

### Quand plusieurs règles écrivent la même cible

DocBits ne s'arrête pas à la première règle correspondante. **Chaque règle dont la condition correspond s'exécute**, l'une après l'autre, et chacune écrit sa cible. Si deux règles écrivent le même champ, celle qui s'exécute plus tard écrase le résultat de la précédente. Préférez une règle par cible, ou réglez la priorité (glisser-déposer) pour que la règle qui doit l'emporter s'exécute en dernier.

### Erreurs

* Si la condition d'une règle ne peut pas être évaluée, la règle est considérée comme **non correspondante** et ignorée ; l'erreur est écrite dans les journaux.
* Si une expression régulière dans une étape **Extract** ou **Find & replace** prend trop de temps, DocBits l'arrête et laisse la valeur **inchangée**.

### Exécution unique et idempotence

La plupart des étapes donnent le même résultat lorsqu'elles s'exécutent sur leur propre sortie — nettoyer une valeur déjà nettoyée, mapper à nouveau `PCE`, ajouter un préfixe déjà présent. Ces règles peuvent s'exécuter sans risque à chaque enregistrement.

L'éditeur actuel traite **Take a slice**, **Extract** et **Find & replace** comme des étapes dépendantes de la position et exige **Read from another field**, afin que leur entrée reste séparée de la cible. **Run only once per document** ne supprime pas cette restriction. Lorsque le besoin est un remplacement conditionnel de préfixe, utilisez les [deux étapes Affix de l'exemple sur le préfixe PO](correct-po-number-ocr-error.md).

## Règles de transformation et rapprochement de commandes d'achat

Les règles s'exécutent **avant** le rapprochement de commandes d'achat, elles peuvent donc préparer exactement ce que lit le matcher :

| Le matcher lit                          | Une règle peut                                                                        | Exemple                                                                                                           |
| --------------------------------------- | ------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Le numéro de commande d'achat dans l'en-tête | le copier depuis un autre champ, l'extraire d'un texte, supprimer les préfixes et les zéros initiaux | [Remplir la commande d'achat depuis le champ du numéro de facture](.#remplir-la-commande-dachat-depuis-le-champ-du-numero-de-facture) |
| Les numéros d'article des lignes        | supprimer les préfixes, retirer les caractères spéciaux, unifier la casse            | [Rendre les numéros d'article comparables](.#rendre-les-numeros-darticle-comparables-pour-le-rapprochement-de-commandes-dachat)          |
| Les codes d'unité                       | mapper les codes du fournisseur sur les vôtres                                        | [Mapper les codes d'unité](.#mapper-les-codes-dunite)                                                                      |
| Le nombre de lignes                     | fusionner les lignes en une seule ligne de total                                      | [Une seule ligne de total](.#une-seule-ligne-de-total-pour-un-fournisseur-rapproche-sur-le-total)                                 |

Les règles de tableau de données et les règles de colonne modifient ce que voit le matcher de PO :

* Une règle de tableau de données qui **reconstruit** les lignes (par exemple vider toutes les lignes et ajouter une ligne de total) conserve un rapprochement de commande d'achat existant tant qu'elle produit **les mêmes lignes** — les valeurs sont comparées par leur sens, ainsi `1.0` et `1.00` sont la même ligne. Les lignes conservent leur identité et le rapprochement survit à chaque enregistrement.
* Si une règle **remplace ou supprime des lignes qui étaient rapprochées**, le rapprochement ne peut pas être conservé. Le document enregistre alors quelle règle l'a supprimé, l'écran Purchase Order Matching l'affiche comme motif (« _The PO match could not be saved: the transformation rule "…" rebuilt the table_ ») et les administrateurs reçoivent un lien vers la règle. L'**historique de rapprochement** du document affiche une étape _Transformation rules_ avant la première étape de rapprochement, avec les règles qui se sont exécutées.
* Le nombre de lignes après les règles est ce que comptent les [conditions d'activation](../more-settings/purchase-order/purchase-order-matching-rules.md#conditions-dactivation) des règles de rapprochement. Une règle qui fusionne une facture en **une** seule ligne n'a de sens qu'avec une règle de rapprochement sur le total qui est active pour les documents à une ligne (`[[count(table_lines)]] >= 1`).

## Journaux

Avec **Log execution** activé, chaque application de la règle est écrite dans **Document Types → (document type) → Logs**, avec le résultat (appliquée, sans changement, ignorée), le document et — pour les règles ignorées — la trace de condition qui explique pourquoi. Voir [Journaux d'exécution des règles](../rule-execution-logs.md) et [Lire la trace de condition](../rule-conditions-applies-when.md#lire-la-trace-de-la-condition-dans-les-journaux).

## Bonnes pratiques

* **Un seul objectif par règle.** « Nettoyer le numéro de facture » et « Mapper les codes d'unité » sont deux règles, pas une.
* **Construisez avec l'aperçu en direct**, en utilisant des valeurs réelles copiées de documents, y compris des cas particuliers (espaces, minuscules, préfixes).
* **Limitez les règles propres à un fournisseur par une condition** au lieu de les laisser s'exécuter sur tout.
* **Privilégiez les étapes idempotentes.** N'utilisez l'exécution unique que là où vous en avez besoin.
* **Surveillez le rapprochement de commandes d'achat** après avoir ajouté des règles de tableau de données ; vérifiez l'historique de rapprochement de quelques documents.
* **Désactivez Log execution** une fois que la règle fonctionne.

## Dépannage

| Symptôme                                                                 | À vérifier                                                                                                                                                                                                                        |
| ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| La règle n'a rien modifié                                               | Est-elle active, et la fonctionnalité est-elle activée pour le type de document ? La condition est-elle vraie pour ce document (valeur exacte, espaces et casse compris) ? Une règle **run once** a-t-elle déjà été appliquée au document ? Consultez la trace du journal. |
| La valeur change encore à chaque enregistrement                         | Vérifiez les étapes et leurs conditions. Les étapes dépendantes de la position exigent un champ source séparé dans l'éditeur actuel ; Run only once ne supprime pas cette restriction.                                            |
| Un tableau de données gagne une ligne de plus à chaque enregistrement    | Une étape **Add a row** sans **Clear all rows** avant elle. Ajoutez d'abord l'étape de suppression, ou activez run once.                                                                                                          |
| Le rapprochement de commande d'achat est perdu après l'enregistrement   | Une règle de tableau de données a remplacé les lignes rapprochées. Le motif indiqué sur le document nomme la règle ; faites en sorte que la règle reproduise les mêmes lignes, ou réglez-la sur exécution unique.                   |
| Une règle de rapprochement ne s'exécute jamais après la transformation  | La règle a modifié le nombre de lignes ; ajustez la condition d'activation de la règle de rapprochement.                                                                                                                          |
| La règle a besoin d'une valeur issue des données de base fournisseur, mais celle-ci est encore vide | Activez **Also run after master data lookup**. |
| Un champ a une autre valeur que celle que la règle devrait écrire | Une autre règle écrit peut-être la même cible plus tard. Vérifiez l'ordre dans la liste (numéro de rang) et l'ordre d'exécution par périmètre ; la dernière règle l'emporte. |
| Une date n'est pas reformatée                                           | Reformat date attend `YYYY-MM-DD` en entrée.                                                                                                                                                                                        |

## Voir aussi

* [Rule Conditions (Applies when)](../rule-conditions-applies-when.md) — les conditions en détail
* [Custom Validation Rules](../custom-validation-rules.md) — vérifier les valeurs transformées
* [Layout Selection Rules](../layout-manager/layout-selection-rules.md) — choisir la mise en page qu'utilise un document
* [Purchase Order Matching Rules](../more-settings/purchase-order/purchase-order-matching-rules.md)

## Formation pratique détaillée

[Règles de transformation : exemples pratiques](complete-practical-guide.md) rassemble des entrées et résultats testés par étape, des contre-exemples, les limites de l'aperçu et neuf courts tutoriels vidéo.
