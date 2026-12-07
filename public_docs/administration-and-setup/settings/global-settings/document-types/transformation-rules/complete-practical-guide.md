# Règles de transformation : exemples pratiques

Cette page complète [Règles de transformation](README.md). L'aperçu explique ce que sont les règles, comment les créer et quand elles s'exécutent. Vous trouvez ici, étape par étape, ce que chaque transformation fait à une valeur concrète, quels contre-exemples tester et où un résultat peut surprendre. Neuf courtes vidéos parcourent les mêmes sujets dans l'éditeur.

**Un aperçu n'est qu'un premier contrôle.** Il ne prouve ni qu'un document a été correctement enregistré, ni qu'une commande d'achat a été rapprochée, ni qu'un ERP a reçu une exportation. Testez toujours aussi le résultat enregistré, avec une valeur correspondante, une valeur non correspondante, une valeur vide et une valeur déjà traitée.

## Tester une règle en toute sécurité

1. Définissez le résultat dont vous avez besoin, le champ cible et le format attendu par votre système cible.
2. Construisez la règle dans l'aperçu en direct et vérifiez chaque valeur intermédiaire.
3. Enregistrez la règle, rouvrez-la et vérifiez la source, la cible, les conditions et les étapes.
4. Testez sur une copie d'un document ou sur un type de document qui n'est pas utilisé en production. Enregistrez le document, rechargez-le et comparez la valeur enregistrée avec la valeur affichée. Pour les tableaux, vérifiez aussi le nombre de lignes et les colonnes.
5. Enregistrez à nouveau. Les valeurs ne doivent pas continuer à changer et les lignes ne doivent pas se multiplier.
6. Si le processus en dépend, vérifiez séparément le rapprochement de la commande d'achat et la réception par l'ERP. Un journal de transformation ne prouve ni l'un ni l'autre.

**Run only once per document** ne compte une règle comme appliquée qu'après son exécution effective ; un passage où la condition ne correspond pas ne la consomme pas. Testez à la fois la source et le pipeline, car l'exécution unique ne protège ni contre une mauvaise source ni contre une mauvaise étape.

<figure><img src="../../../../../.gitbook/assets/transformation-document-persisted-fr-20261028.png" alt="Un document après enregistrement : la valeur d'origine est conservée dans le champ source et la valeur transformée INV-4711 est enregistrée dans le champ de sortie"><figcaption><p>Après enregistrement et rechargement, le champ source conserve la valeur d'origine et le champ de sortie contient la valeur transformée.</p></figcaption></figure>

## Exemples et contre-exemples par étape

Les entrées et résultats ci-dessous ont été vérifiés avec le test côté serveur de l'éditeur de règles. Un tel test ne modifie pas les documents enregistrés.

### Change case, Trim et Sanitise

| Étape | Entrée | Résultat | À surveiller |
| --- | --- | --- | --- |
| Change case : UPPERCASE | `inv-4711` | `INV-4711` | Une entrée déjà en majuscules reste inchangée. |
| Change case : lowercase | `INFO@BEISPIEL.DE` | `info@beispiel.de` | |
| Change case : Title Case | `acme gmbh` | `Acme Gmbh` | Les abréviations et les noms propres changent plus que prévu. |
| Change case : Capitalise first | `aCME GMBH` | `Acme gmbh` | Les autres lettres passent en minuscules. |
| Trim, des deux côtés | `··4711··` | `4711` | Les espaces à l'intérieur d'une valeur restent : `47 11` reste `47 11`. |
| Trim, à gauche, caractère `0` | `004711` | `4711` | Les caractères forment un ensemble, pas un préfixe : `000` devient vide. |
| Sanitise : garder lettres et chiffres | `DE 123.456.789` | `DE123456789` | La ponctuation peut porter un sens ; ne la supprimez que si le système cible l'attend. |
| Sanitise : garder les lettres | `DE-123` | `DE` | |
| Sanitise : garder les chiffres | `DE-123` | `123` | |
| Sanitise : garder lettres, chiffres et espaces | `ACME GmbH!` | `ACME GmbH` | |
| Sanitise : supprimer les caractères indiqués | `ab-12/3.` | `ab123` | L'entrée est une classe de caractères ; placez un tiret à la fin de la classe pour qu'il reste littéral, par exemple `.-`. |

`·` représente un espace. Saisissez de vrais espaces dans DocBits.

Vidéo : nettoyer le texte

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-02-text-cleaning-preview-admin/v1/fr.mp4" %}
Case, Trim et Sanitise avec des exemples et des contre-exemples.
{% endembed %}

### Pad, Truncate, Prefix et Suffix

| Étape | Entrée | Résultat | À surveiller |
| --- | --- | --- | --- |
| Pad : longueur 10, `0`, à gauche | `4711` | `0000004711` | |
| Pad : longueur 10, `0`, à gauche | `12345678901` | `12345678901` | Le remplissage ne raccourcit jamais une valeur. |
| Pad : longueur 6, `_`, à droite | `ABC` | `ABC___` | |
| Truncate : 10 | `ABCDEFGHIJKL` | `ABCDEFGHIJ` | La partie supprimée est perdue ; des références différentes peuvent devenir identiques. |
| Affix : ajouter le préfixe `INV-` | `4711` | `INV-4711` | |
| Affix : ajouter le préfixe `INV-` | `INV-4711` | `INV-4711` | Un préfixe exact déjà présent n'est pas ajouté deux fois. |
| Affix : ajouter le suffixe `-DE` | `4711` | `4711-DE` | |
| Affix : supprimer le préfixe `Art.-Nr. ` | `Art.-Nr. 4711` | `4711` | La correspondance est sensible à la casse : `ART.-NR. 4711` reste inchangé. |
| Affix : supprimer le préfixe `Art.-Nr. ` | `Art.-Nr. Art.-Nr. 4711` | `Art.-Nr. 4711` | Une occurrence est supprimée par exécution ; des enregistrements répétés peuvent donc continuer à raccourcir une valeur. Testez une seconde exécution. |
| Affix : supprimer le suffixe ` EUR` | `123 EUR` | `123` | N'agit qu'à l'extrémité correspondante : `123 EUR netto` reste inchangé. |

Vidéo : Pad, Truncate, Prefix et Suffix

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-03-numbers-and-affixes-preview-admin/v1/fr.mp4" %}
Pad, Truncate, Prefix et Suffix avec des exemples et des contre-exemples.
{% endembed %}

### Take a slice, Extract et Find & replace

Ces trois étapes doivent lire depuis **un autre champ** que celui dans lequel elles écrivent. L'éditeur exige une source séparée, et **Run only once per document** ne lève pas cette exigence.

| Étape | Entrée | Résultat | À surveiller |
| --- | --- | --- | --- |
| Take a slice : début 0, longueur 4 | `2026-10-28` | `2026` | Le comptage commence à 0 ; une valeur plus courte que la tranche reste telle quelle. |
| Take a slice : début 3, fin 7 | `DE-4711-X` | `4711` | La position de fin est exclue. |
| Take a slice : début -4 | `INV-4711` | `4711` | Les positions négatives comptent à partir de la fin. |
| Extract : motif `PO[- ]?(\d+)`, groupe 1 | `Order PO-45001234` | `45001234` | Le groupe 0 renvoie la correspondance entière. |
| Extract : même motif | `Invoice 4711` | vide | Aucune correspondance produit une valeur vide ; seule la première correspondance est utilisée. |
| Find & replace : `\s+` par un espace | `ACME····GmbH` | `ACME·GmbH` | Sans correspondance, l'entrée reste inchangée. |
| Find & replace : `-` par `/`, nombre 1 | `AB-CD-EF` | `AB/CD-EF` | Un nombre de 0 remplace chaque correspondance. |

Vidéo : sous-chaînes et motifs

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-04-substrings-and-patterns-preview-admin/v1/fr.mp4" %}
Couper, extraire et remplacer avec des exemples et des contre-exemples.
{% endembed %}

### Map values (par ligne de tableau)

| Cas | Entrée | Résultat | À surveiller |
| --- | --- | --- | --- |
| `STK → PCE`, sans tenir compte de la casse | `stk` | `PCE` | |
| `STK → PCE` | `PCE` | `PCE` | Une valeur déjà normalisée reste inchangée. |
| `STK → PCE`, sans valeur de repli | `BOX` | `BOX` | Avec une valeur « sans correspondance » vide, l'entrée est conservée. |
| `STK → PCE`, valeur de repli `C62` | `BOX` | `C62` | Une valeur de repli écrase toute valeur sans paire. |
| Supprimer le préfixe, garder l'alphanumérique, UPPERCASE | `Art.-Nr. ab-12/3` | `AB123` | À n'utiliser que si vos commandes d'achat emploient exactement cette forme. |

Les espaces ne sont pas supprimés automatiquement ; ajoutez d'abord **Trim** si nécessaire. Des paires comme `A → B` et `B → C` peuvent transformer `A` en `C` en deux exécutions. Testez à nouveau chaque code de sortie comme entrée.

Vidéo : mappages de valeurs

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-05-value-mapping-preview-admin/v1/fr.mp4" %}
Mappages de valeurs et règles par ligne de tableau.
{% endembed %}

### Reformat date et Format number

| Étape | Entrée | Résultat | À surveiller |
| --- | --- | --- | --- |
| Reformat date : `%d.%m.%Y` | `2026-10-28` | `28.10.2026` | L'entrée doit être dans la forme enregistrée `YYYY-MM-DD`. |
| Reformat date : `%d.%m.%Y` | texte sans date | inchangé | Un texte illisible reste inchangé. |
| Format number : `de_DE`, 2 décimales | `1234.5` | `1234,50` | Pas de séparateur de milliers ; il s'agit d'une mise en forme, pas d'une conversion. |
| Format number : `en_US`, 2 décimales | `1234.5` | `1234.50` | |

Pour un champ de date, la valeur enregistrée peut rester au format ISO pendant que le format affiché change. Vérifiez séparément les valeurs enregistrées et affichées.

Vidéo : dates et nombres

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-06-dates-and-numbers-preview-admin/v1/fr.mp4" %}
Formater correctement les dates et les nombres.
{% endembed %}

### Copy from another field, Fix value et Clear

| Étape | Entrée | Résultat | À surveiller |
| --- | --- | --- | --- |
| Read from another field, Trim, UPPERCASE | `··po-4711··` | `PO-4711` | La source reste inchangée : c'est une copie avec traitement, pas un déplacement. |
| Fix value `EUR` | `USD` | `EUR` | Écrase la valeur existante et n'est pas une conversion de devise. Limitez-la avec une condition. |
| Fix value `EUR` | vide | `EUR` | |
| Clear | `Altwert` | vide | Vide la valeur ; le champ et le document subsistent. |

Pour ne remplir que des cibles vides, ajoutez la condition **target is empty** et utilisez **Fix value**. Une étape « valeur par défaut » distincte n'existe pas dans le menu des étapes de l'éditeur.

Vidéo : copier des champs, valeurs fixes, Clear

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-07-field-copy-and-defaults-preview-admin/v1/fr.mp4" %}
Reprendre des champs, valeurs fixes, Clear et valeurs par défaut.
{% endembed %}

### Reconstruire des lignes de tableau

**Clear all rows** supprime les lignes du tableau sélectionné ; **Add a row** ajoute une ligne avant la première ou après la dernière ligne, avec une valeur fixe ou un champ d'en-tête pour chaque colonne. Ce n'est pas une sommation automatique des lignes existantes.

* L'ordre compte. **Clear all rows**, puis **Add a row** donne la nouvelle ligne. L'ordre inverse supprime la ligne qui vient d'être ajoutée.
* Sans **Clear all rows** préalable, chaque enregistrement ajoute une ligne supplémentaire.
* La reconstruction des lignes peut modifier l'identité des lignes et supprimer une affectation de commande d'achat existante. Pour une facture rapprochée volontairement sur le total, vous avez en plus besoin d'une [règle de rapprochement des commandes d'achat](../more-settings/purchase-order/purchase-order-matching-rules.md) adaptée.
* Une règle de colonne s'exécute après les règles de tableau ; elle nettoie donc aussi les lignes nouvellement ajoutées.
* Vérifiez à nouveau le nombre de lignes, les valeurs des colonnes et le statut de rapprochement après un second enregistrement.

Vidéo : reconstruire des lignes de tableau

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-08-table-rows-preview-admin/v1/fr.mp4" %}
Reconstruire des lignes de tableau avec Clear all rows et Add a row.
{% endembed %}

### Routing, ordre, données de base et répétitions

**Routing** écrit la sous-organisation du document, soit comme sélection fixe, soit à partir d'une valeur source. Il n'accorde pas de droits d'utilisateur et ne prend pas de décisions d'approbation. Utilisez uniquement des sous-organisations existantes et testez le cas inverse.

Les périmètres s'exécutent dans l'ordre champ d'en-tête, routing, lignes de tableau, colonne de tableau. Une valeur d'en-tête nettoyée peut donc déjà être lue par une règle de routing. **Also run after master data lookup** ajoute une passe avant le rapprochement des commandes d'achat afin qu'une règle puisse utiliser des valeurs remplies à partir des données de base ; il ne déplace pas les autres passes à cet endroit. Avec **Run only once per document**, la règle attend cette passe pendant la première extraction. Vérifiez dans le journal d'exécution la condition, le résultat et la phase, et rechargez le document pour confirmer l'effet enregistré.

<figure><img src="../../../../../.gitbook/assets/transformation-routing-phases-fr-20261028.png" alt="Les options Run only once per document et Also run after master data lookup dans l'éditeur de règles de transformation"><figcaption><p>Les options d'exécution unique et de passe supplémentaire après le lookup des données de base (aperçu non enregistré).</p></figcaption></figure>

Vidéo : routing et exécution

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-09-routing-and-execution-preview-admin/v1/fr.mp4" %}
Routing, ordre, données de base et répétitions.
{% endembed %}

### Principes de base et périmètres

Vidéo : principes de base, périmètres et tests sûrs

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-01-foundations-preview-admin/v1/fr.mp4" %}
Choisir un périmètre, configurer la source et la cible et vérifier le résultat.
{% endembed %}

## Limites

Les règles de transformation n'exécutent pas à nouveau l'OCR, ne convertissent pas mathématiquement les unités ou les devises, n'agrègent pas des lignes de tableau arbitraires et ne terminent pas une comptabilisation dans l'ERP. Le routing se limite à la sous-organisation. Un aperçu, une valeur enregistrée, un rapprochement de commande d'achat et une réception par l'ERP sont des contrôles distincts.

## Document d'exercice

{% file src="../../../../../.gitbook/assets/transformation-training-invoice-fr-20261028.pdf" %}
Télécharger la facture d'exercice
{% endfile %}

La facture fictive contient deux lignes, différentes représentations d'unités et une référence de commande d'achat dans un texte libre. Utilisez-la pour essayer les exemples ci-dessus.
