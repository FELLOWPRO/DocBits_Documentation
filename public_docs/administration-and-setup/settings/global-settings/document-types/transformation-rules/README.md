# Règles de transformation

## De la valeur extraite à la vérification en aval

<figure><img src="../../../../../.gitbook/assets/process-transformation-en-20261103.png" alt="How transformation rules work: An extracted value becomes a specifically processed value."><figcaption><p>Une valeur extraite devient une valeur traitée de manière spécifique. Le schéma est schématique ; les paramètres actifs de votre organisation déterminent le comportement réel.</p></figcaption></figure>

Une transformation modifie des données existantes ; elle n'exécute pas à nouveau l'OCR. Elle lit une entrée, vérifie sa condition, exécute les étapes configurées et réécrit le résultat. Si la condition n'est pas remplie, la règle est ignorée.

**Exemple :** Une cellule de tableau de données contient `STK`. Un mappage de valeurs qui s'applique au fournisseur écrit `PCE`. Le PO matching en aval utilise ensuite le code d'unité normalisé. Testez également une valeur déjà normalisée et une valeur à laquelle la règle ne doit pas s'appliquer.

1. **Déclencheur :** Pendant le traitement, les règles peuvent s'exécuter après l'extraction. Dans les versions plus récentes, **Run after lookup population (before PO match)** ajoute une passe après le lookup. Les règles à exécution unique qui utilisent cette option sont retenues pendant la passe après extraction. L'enregistrement de données d'extraction modifiées peut également réexécuter les règles.
2. **Ordre :** Au sein d'une exécution, les périmètres sont traités dans cet ordre : **Header field → Routing → Table rows → Table column**. Dans chaque périmètre, la priorité et la clé déterminent l'ordre.
3. **Effet :** Une règle de tableau de données peut modifier ou supprimer des lignes. Cela peut changer le nombre de lignes et les conditions préalables au rapprochement de commandes d'achat. Le remplacement de lignes déjà rapprochées peut supprimer une affectation existante.
4. **Contrôle :** Comparez l'entrée, l'aperçu et le résultat enregistré. Lorsque la journalisation d'exécution est activée, la trace de condition montre pourquoi une règle a été appliquée ou ignorée.

**Vérifier les répétitions :** Une règle ne doit pas modifier à chaque enregistrement la valeur qu'elle a déjà préparée. Utilisez des étapes idempotentes appropriées, une source inchangée ou l'exécution unique prévue. Les détails et les exemples suivent ci-dessous ; les [règles de PO matching](../more-settings/purchase-order/purchase-order-matching-rules.md) expliquent le mappage en aval.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules/v1/en.mp4" %}

## Exemple pratique

[Corriger une erreur OCR dans un numéro de commande](correct-po-number-ocr-error.md) : remplacez le préfixe `060` concerné par `06O`, conservez les caractères restants et vérifiez les valeurs non concernées.

## Vue d'ensemble

**Périmètre :** Une règle s'applique à l'un des éléments suivants :

* un **header field** (numéro de facture, devise, identifiant fiscal du fournisseur …),
* une **column** dans chaque ligne d'un tableau de données (unité, numéro d'article, base de prix …),
* les **rows** d'un tableau de données (les vider, ajouter une ligne),
* un **attribut du document** — aujourd'hui la sous-organisation à laquelle il appartient (**Routing**).

Chaque règle **lit** une valeur, la fait passer par un court **pipeline** d'étapes et **réécrit** le résultat. L'exécution dépend de l'étape configurée. Vérifiez la configuration de la règle et la trace d'exécution avant de vous fier à un ordre par rapport au lookup, à la validation ou aux scripts. L'option après lookup et son comportement d'exécution unique sont expliqués ci-dessous.

Les règles de transformation remplacent la plupart des petits scripts que les organisations écrivaient pour « toujours nettoyer ce champ », « mapper les codes d'unité de ce fournisseur », « ajouter le préfixe attendu par notre ERP » ou « fusionner les lignes de ce fournisseur en une seule ligne de total » — avec un formulaire, un aperçu en direct et sans code.

### Problèmes qu'elles résolvent

| Exigence                                                                                     | Règle                                                                                              |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| Un fournisseur imprime le numéro de facture sans le préfixe `INV-` attendu par notre ERP      | Champ d'en-tête _Invoice Number_, uniquement pour ce fournisseur : Trim → UPPERCASE → Affix : ajouter le préfixe `INV-` |
| Les fournisseurs envoient des codes d'unité allemands (`STK`, `Std`), l'ERP attend des codes UN/ECE (`PCE`, `HUR`) | Colonne de tableau de données _UNIT_ : Map values `STK → PCE`, `KG → KGM`, `Std → HUR`             |
| Les numéros d'article arrivent avec un préfixe tel que `Art.-Nr. 4711`                        | Colonne _ITEM\_NUMBER_ : Affix : supprimer le préfixe `Art.-Nr.`                                   |
| Les identifiants fiscaux contiennent des espaces et des points                               | Champ d'en-tête _Supplier Tax ID_ : Sanitise, conserver l'alphanumérique                           |
| Un fournisseur est rapproché sur le total, pas sur les lignes                                | Table rows : Clear all rows → Add a row avec le montant net                                        |
| Tous les documents de certains fournisseurs appartiennent à une sous-organisation            | Routing : définir la sous-organisation lorsque _Supplier ID is one of …_                           |
| Les dates doivent être écrites dans un format fixe dans un champ de texte libre              | Champ d'en-tête : Reformat date `%d.%m.%Y`                                                          |
| Le numéro de commande se trouve dans le mauvais champ (par exemple dans _Invoice Number_)    | Champ d'en-tête _Purchase Order_ : lire depuis _Invoice Number_, uniquement lorsque _Purchase Order is empty_ |
| Le numéro de commande comporte des zéros initiaux ou un préfixe que la commande d'achat n'a pas | Champ d'en-tête _Purchase Order_ : Trim `0` à gauche, ou Affix : supprimer le préfixe              |
| Les numéros d'article diffèrent des lignes de commande d'achat par la casse, les espaces ou les préfixes | Colonne _ITEM\_NUMBER_ : Affix : supprimer le préfixe → Sanitise → UPPERCASE                       |

## Activer les règles de transformation

Les règles de transformation sont activées **par type de document** par un **administrateur de l'organisation**.

1. Accédez à **Settings → Document Processing → Document Types**.
2. Cliquez sur l'icône **settings** (engrenage) sur la carte du type de document.
3. Ouvrez **Transformation Rules** et activez le commutateur. Cliquez sur **Manage transformation rules** pour ouvrir la liste.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-rule-toggles.png" alt="The Transformation Rules toggle"><figcaption><p>Le commutateur Transformation Rules dans les paramètres supplémentaires d'un type de document</p></figcaption></figure>

La carte du type de document affiche désormais un lien **Transformation Rules**, ainsi qu'un lien **Logs** pour les journaux d'exécution.

## La liste des règles

La liste affiche toutes les règles du type de document dans l'ordre où elles s'exécutent, chacune avec un résumé d'une phrase (« When invoice\_id is abcd, take invoice\_id, make it UPPERCASE, and save it back. »), son périmètre (**Header**, **Table**, **Column**, **Routing**), le nombre d'étapes, sa source et si **Log execution** est activé. Filtrez par périmètre et par **Active / Inactive**, effectuez une recherche et utilisez le menu **⋮** pour dupliquer ou supprimer une règle.

Les règles proviennent de trois sources, comme pour les règles de validation : les règles **System default** fournies avec DocBits (cliquez sur **Customize** pour en obtenir une copie modifiable), les règles système **Customized** (**Reset to Default** restaure l'original) et les règles **Custom** que vous avez créées.

## Créer une règle

Cliquez sur **New rule**. L'éditeur comporte trois étapes à gauche et un aperçu **Live preview** à droite. En haut, il résume la règle en une phrase pendant que vous la construisez.

<figure><img src="../../../../../.gitbook/assets/s150-transformation-rule-scope.png" alt="Transformation scopes: header field, table rows, table column and routing."><figcaption><p>Périmètres de transformation : champ d'en-tête, lignes de tableau de données, colonne de tableau de données et routing.</p></figcaption></figure>

### Étape 1 — Quoi et où

**Que modifie cette règle ?** — le périmètre :

| Périmètre        | Modifications                                              | Cible                                               | S'exécute         |
| ---------------- | --------------------------------------------------------- | --------------------------------------------------- | ----------------- |
| **Header field** | une valeur par document                                    | un champ d'en-tête, par ex. _Invoice Number_         | une fois par document |
| **Table rows**   | des lignes entières — les vider ou ajouter des lignes      | un tableau de données, par ex. `INVOICE_TABLE`      | une fois par document |
| **Table column** | une valeur dans chaque ligne de ligne                      | un tableau de données et une colonne, par ex. `INVOICE_TABLE` / `UNIT` | une fois par ligne |
| **Routing**      | un attribut du document — aujourd'hui la sous-organisation | _sous-organisation_                                 | une fois par document |

Saisissez ensuite le **Rule Name** (le **Rule key** est généré à partir de celui-ci), choisissez le **Target field** / **Table name** / **Target column**, et éventuellement une **Description**. **Log execution** écrit une entrée de journal par application — utile pendant que vous ajustez une règle.

### Étape 2 — Quand elle s'exécute

* **Always** — la règle s'exécute sur chaque document du type.
* **Only when…** — la règle ne s'exécute que si une condition est vraie, par exemple _Supplier ID is HP0000278_. Pour les règles **Table column**, la condition peut utiliser les colonnes de la ligne courante et est vérifiée ligne par ligne. Voir [Rule Conditions (Applies when)](../rule-conditions-applies-when.md) pour tous les champs, opérateurs et exemples. Une condition peut aussi examiner le texte du document lui-même (champs **Document text** tels que _Document Content_ et _First Page Content_, marqués **Slower**) — voir [Document text](../rule-conditions-applies-when.md#document-text-doc).

Deux options contrôlent la fréquence d'application de la règle :

| Option                                            | Effet                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Run only once per document**                    | Normalement, les règles s'exécutent à nouveau à chaque enregistrement. Activée, la règle s'applique **au plus une fois** à un document et en a ensuite terminé avec lui. Une passe où les conditions ne correspondent pas ne compte pas, la règle peut donc encore s'appliquer lors d'un enregistrement ultérieur. Nécessaire pour les étapes qui modifieraient à nouveau la valeur à chaque enregistrement (voir [Idempotence](./#run-once-and-idempotency)) et pour les règles de tableau de données qui ne doivent pas reconstruire les lignes. |
| **Run after lookup population (before PO match)** | _(versions plus récentes)_ Exécute la règle dans une passe supplémentaire, après le remplissage des données de lookup (par exemple les données de base fournisseur) et avant le rapprochement de commandes d'achat. À utiliser lorsque la règle a besoin d'une valeur fournie par un lookup. La règle s'exécute aussi aux étapes habituelles. Une règle à exécution unique avec cette option est retenue pendant la passe après extraction ; si le lookup est ignoré, une passe ultérieure peut encore l'appliquer.      |

### Étape 3 — Le pipeline

<figure><img src="../../../../../.gitbook/assets/s150-transformation-rule-pipeline.png" alt="Processing steps of a transformation rule in the English editor."><figcaption><p>Étapes de traitement d'une règle de transformation dans l'éditeur en anglais.</p></figcaption></figure>

* **Read from** — **le champ (ou la colonne) lui-même**, ou **un autre champ**. Lire depuis un autre champ permet de remplir un champ à partir d'un autre, par exemple copier le numéro de commande d'achat depuis un champ de texte libre.
* **Steps** — la valeur traverse les étapes **de haut en bas** ; la sortie d'une étape est l'entrée de la suivante. Ajoutez des étapes avec **+ Add a step**, réorganisez-les avec les flèches, supprimez-les avec **✕**. Chaque étape affiche à sa droite la valeur intermédiaire de l'échantillon.
* **Write to** — la cible de l'étape 1. DocBits écrit la valeur stockée et actualise ensuite automatiquement la valeur affichée.

### Les étapes

Dans les exemples ci-dessous, `·` marque un espace afin que les espaces de début, de fin et répétés restent visibles. Saisissez un espace réel dans DocBits, pas le symbole `·`.

<figure><img src="../../../../../.gitbook/assets/transformation-step-menu.png" alt="The step menu"><figcaption><p>Toutes les étapes, regroupées par objectif</p></figcaption></figure>

| Étape              | Paramètres                                                                                | Exemple d'entrée → sortie                                                                  |
| ------------------ | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| **Change case**    | UPPERCASE, lowercase, Title Case, Capitalise first                                        | `inv-4711` → `INV-4711`                                                                    |
| **Trim**           | côté (both, left, right) ; caractères (vide = espaces)                                    | `··4711·` → `4711` ; avec les caractères `0` et le côté left : `004711` → `4711`           |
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

Table rows **INVOICE\_TABLE** · uniquement lorsque _Supplier ID is HP0000278_ · Clear all rows → Add a row avec `POSITION` = valeur `001`, `QUANTITY` = valeur `1`, `NET_AMOUNT` = champ _Total Net Amount_.

<figure><img src="../../../../../.gitbook/assets/s150-transformation-add-row-columns.png" alt="Unsaved transformation step to add a table row."><figcaption><p>Étape de transformation non enregistrée pour ajouter une ligne à un tableau de données.</p></figcaption></figure>

L'ordre compte : **Clear all rows** doit venir **avant** **Add a row**. L'éditeur vous avertit dans le cas contraire (« Clear all rows runs after Add a row … »), et il avertit aussi si une étape **Add a row** n'est pas précédée de **Clear all rows**, car la règle ajouterait alors une autre copie de la ligne à chaque enregistrement. Associez cette règle à une règle de rapprochement de commandes d'achat sur le total qui est active pour les documents à une seule ligne.

### Remplir la commande d'achat depuis le champ du numéro de facture

Champ d'en-tête **Purchase Order** · uniquement lorsque _Purchase Order is empty_ · **Read from** _Invoice Number_ → Trim → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-po-from-invoice-number.png" alt="The rule builder for the rule that fills Purchase Order from Invoice Number, with the live preview"><figcaption><p>La règle et son aperçu en direct : <code>po-4711</code> devient <code>PO-4711</code> dans <code>purchase_order</code>. Règle d'exemple sur un type de document de test.</p></figcaption></figure>

Certains fournisseurs impriment le numéro de commande là où l'extraction attend le numéro de facture. **Invoice Number** contient alors le numéro de PO et **Purchase Order** est vide, et le matcher de commandes d'achat ne trouve rien à rapprocher. Cette règle copie la valeur avant le début du rapprochement. Lors d'un test sur un système de développement, un document présentant exactement ce problème est passé de _not matched_ à _fully matched_ (2 of 2 lines) lors de son enregistrement avec la règle. La règle ne s'exécute que tant que **Purchase Order** est vide, elle n'écrase donc jamais un numéro extrait correctement.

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

* **Pendant le traitement**, après l'extraction, avec une passe supplémentaire après lookup pour les règles configurées pour l'utiliser dans les versions plus récentes. Une règle à exécution unique avec cette option est retenue pendant la passe après extraction ; si le lookup est ignoré, une passe ultérieure peut encore l'appliquer. L'ordre relatif des scripts dépend de leur déclencheur.
* À **chaque enregistrement** du document lorsque les données extraites ont changé. Les règles sans **Run only once per document** sont appliquées à chaque fois.
* Au sein d'une passe, les règles s'exécutent périmètre par périmètre dans cet ordre : **Header → Routing → Table rows → Table column**. Une règle de colonne s'applique donc aussi aux lignes qu'une règle de tableau de données vient d'ajouter. Dans un périmètre, les règles s'exécutent par priorité, puis par clé.

### Exécution unique et idempotence

La plupart des étapes donnent le même résultat lorsqu'elles s'exécutent sur leur propre sortie — nettoyer une valeur déjà nettoyée, mapper à nouveau `PCE`, ajouter un préfixe déjà présent. Ces règles peuvent s'exécuter sans risque à chaque enregistrement.

L'éditeur actuel traite **Take a slice**, **Extract** et **Find & replace** comme des étapes dépendantes de la position et exige **Read from another field**, afin que leur entrée reste séparée de la cible. **Run only once per document** ne supprime pas cette restriction. Lorsque le besoin est un remplacement conditionnel de préfixe, utilisez les [deux étapes Affix du tutoriel sur le préfixe PO](./#video-tutorial-correct-an-ocr-error-in-a-po-prefix).

## Règles de transformation et rapprochement de commandes d'achat

Les règles s'exécutent **avant** le rapprochement de commandes d'achat, elles peuvent donc préparer exactement ce que lit le matcher :

| Le matcher lit                          | Une règle peut                                                                        | Exemple                                                                                                           |
| --------------------------------------- | ------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Le numéro de commande d'achat dans l'en-tête | le copier depuis un autre champ, l'extraire d'un texte, supprimer les préfixes et les zéros initiaux | [Remplir la commande d'achat depuis le champ du numéro de facture](./#fill-the-purchase-order-from-the-invoice-number-field) |
| Les numéros d'article des lignes        | supprimer les préfixes, retirer les caractères spéciaux, unifier la casse            | [Rendre les numéros d'article comparables](./#make-item-numbers-comparable-for-purchase-order-matching)          |
| Les codes d'unité                       | mapper les codes du fournisseur sur les vôtres                                        | [Mapper les codes d'unité](./#map-unit-codes)                                                                      |
| Le nombre de lignes                     | fusionner les lignes en une seule ligne de total                                      | [Une seule ligne de total](./#one-total-line-for-a-supplier-matched-on-the-total)                                 |

Les règles de tableau de données et les règles de colonne modifient ce que voit le matcher de PO :

* Une règle de tableau de données qui **reconstruit** les lignes (par exemple vider toutes les lignes et ajouter une ligne de total) conserve un rapprochement de commande d'achat existant tant qu'elle produit **les mêmes lignes** — les valeurs sont comparées par leur sens, ainsi `1.0` et `1.00` sont la même ligne. Les lignes conservent leur identité et le rapprochement survit à chaque enregistrement.
* Si une règle **remplace ou supprime des lignes qui étaient rapprochées**, le rapprochement ne peut pas être conservé. Le document enregistre alors quelle règle l'a supprimé, l'écran Purchase Order Matching l'affiche comme motif (« _The PO match could not be saved: the transformation rule "…" rebuilt the table_ ») et les administrateurs reçoivent un lien vers la règle. L'**historique de rapprochement** du document affiche une étape _Transformation rules_ avant la première étape de rapprochement, avec les règles qui se sont exécutées.
* Le nombre de lignes après les règles est ce que comptent les [conditions d'activation](../more-settings/purchase-order/purchase-order-matching-rules.md#activation-conditions) des règles de rapprochement. Une règle qui fusionne une facture en **une** seule ligne n'a de sens qu'avec une règle de rapprochement sur le total qui est active pour les documents à une ligne (`[[count(table_lines)]] >= 1`).

## Journaux

Avec **Log execution** activé, chaque application de la règle est écrite dans **Document Types → (document type) → Logs**, avec le résultat (appliquée, sans changement, ignorée), le document et — pour les règles ignorées — la trace de condition qui explique pourquoi. Voir [Lire la trace de condition](../rule-conditions-applies-when.md#read-the-condition-trace-in-the-logs).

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
| La règle a besoin d'une valeur issue des données de base fournisseur, mais celle-ci est encore vide | Activez **Run after lookup population (before PO match)**.                                                                                                                                                                         |
| Une date n'est pas reformatée                                           | Reformat date attend `YYYY-MM-DD` en entrée.                                                                                                                                                                                        |

## Voir aussi

* [Rule Conditions (Applies when)](../rule-conditions-applies-when.md) — les conditions en détail
* [Custom Validation Rules](../custom-validation-rules.md) — vérifier les valeurs transformées
* [Layout Selection Rules](../layout-manager/layout-selection-rules.md) — choisir la mise en page qu'utilise un document
* [Purchase Order Matching Rules](../more-settings/purchase-order/purchase-order-matching-rules.md)

## Formation pratique détaillée

[Vue d'ensemble pratique complète et neuf tutoriels pour administrateurs](complete-practical-guide.md) couvrent toutes les opérations de transformation examinées, des exemples testés, des contre-exemples et les limites actuelles de l'aperçu.
