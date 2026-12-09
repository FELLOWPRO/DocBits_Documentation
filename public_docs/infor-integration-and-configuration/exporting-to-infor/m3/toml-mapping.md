# Exporter vers M3 avec un mapping TOML

Un mapping TOML indique à DocBits **quelles informations de facture transmettre à M3 et comment les préparer**. Vous pouvez associer le numéro de facture, la devise et les lignes de commande aux champs M3. Le fichier peut aussi définir des règles pour certaines différences entre une facture et sa commande d'achat.

Il contient des instructions ; il n'envoie pas de facture seul. DocBits l'utilise dans une configuration d'export active **Infor IDM + M3 (TOML)** applicable au document.

## Que puis-je faire avec TOML ?

| Votre objectif | Ce que vous configurez | Exemple |
| --- | --- | --- |
| Transmettre les informations de facture | Associer un champ DocBits à un champ d'en-tête M3. | Numéro de facture dans `SINO`. |
| Transmettre les informations de commande | Associer les valeurs de chaque ligne de réception préparée. | Numéro de commande de la ligne dans `PUNO`. |
| Transmettre les montants et lignes supplémentaires | Mapper les lignes de taxe, coût et frais présentes. | Montant d'un coût dans une ligne M3. |
| Traiter les écarts avec la commande | Définir critères et actions pour les cas pris en charge par votre processus. | Déterminer le traitement d'un prix hors tolérance. |
| Traiter les notes de débit ou de crédit | Configurer leurs mappings distincts lorsque le processus les génère. | En-tête et lignes de la note produite. |

Les champs requis dépendent de votre configuration M3. Convenez des règles et conséquences comptables avec les responsables M3 et financiers. Toutes les factures ne génèrent pas tous les types de ligne.

## Suivre une facture dans l'export

Imaginez une facture de test **INV-1001** avec une ligne de commande :

1. DocBits lit la facture et ses champs extraits.
2. Si elle est rapprochée d'une commande, les règles configurées participent à la préparation des lignes et valeurs.
3. TOML place ces valeurs dans les champs M3 : dans cet exemple, le numéro de facture dans `SINO` et le numéro de commande de chaque réception dans `PUNO`.
4. La configuration TOML active transmet les données à la destination configurée. Vérifiez le résultat dans DocBits, puis la réception et la comptabilisation dans M3.

Un aperçu ou une configuration active ne prouvent pas à eux seuls la réception ou la comptabilisation. Cet exemple ne signifie pas que chaque export crée des lignes de commande ou comptabilise automatiquement.

## Étape 1 : Préparer un test sûr

1. Identifiez l'organisation, le type de document et, le cas échéant, la sous-organisation.
2. Obtenez un modèle TOML approuvé ainsi que les bons fichiers de connexion Infor et de mapping IDM. Le fichier de connexion peut contenir des identifiants ; conservez-le de manière sécurisée.
3. Conservez une copie du mapping fonctionnel. Préparez une facture représentative et une destination M3 de **test**, avec les cas de commande et d'écart utiles à votre processus.

## Étape 2 : Choisir les informations destinées à M3

Ouvrez **Paramètres → Traitement des documents → Recherche de données de référence → Gestion des règles**, puis le jeu de règles concerné. Dupliquez d'abord un modèle **Default** en lecture seule. Le panneau du fichier TOML affiche le mapping ; la liste des règles indique ce qui peut modifier les données préparées.

Recherchez le mapping de l'en-tête et des lignes de réception. Ce fragment illustre le principe ; **ce n'est pas un fichier complet** :

```toml
[export_configuration.header.fields]
SINO = "[invoice_id]"

[export_configuration.receipt_lines.fields]
PUNO = "[[purchase_order]]"
```

Lisez `SINO = "[invoice_id]"` ainsi :

1. `SINO` est le champ cible dans M3.
2. `[invoice_id]` est le champ du document DocBits à lire.
3. S'il contient `INV-1001`, la valeur attendue pour `SINO` est `INV-1001`.

`[[purchase_order]]` lit la commande de la **ligne courante**. Dans ces exemples, des crochets simples à l'intérieur des guillemets indiquent un champ du document, des crochets doubles une valeur de ligne. Du texte sans crochets est une valeur fixe. Les crochets du titre d'une section délimitent une partie du fichier et ont une autre fonction.

Confirmez les identifiants source et cible avec votre responsable d'intégration. Conservez guillemets et crochets lors des modifications, puis enregistrez le jeu de règles. Un TOML valide peut produire une valeur incorrecte si le champ ou le type de ligne est erroné.

### Les autres parties du fichier

| Section | Rôle |
| --- | --- |
| `metadata` | Décrit le fichier et sa version ; n'active pas l'export. |
| `export_configuration.header.fields` | Mappe les données de l'ensemble de la facture. |
| `export_configuration.receipt_lines.fields` | Mappe chaque ligne de réception préparée. |
| `tax_lines`, `cost_lines`, `order_header_charges`, `order_line_charges` | Mappent les taxes, coûts et frais présents. |
| `debit_note`, `credit_note` | Mappings distincts des notes générées par le processus. |
| `conflict_resolution.rule` | Règles avec indicateur actif, critères et actions. |
| `enums` | Options nommées ; ne les active pas automatiquement comme règles. |

La [Gestion des règles](../../../administration-and-setup/settings/document-processing/rule-manager/README.md) explique les critères et actions. Testez un cas qui remplit la condition et un autre qui ne la remplit pas ; le résultat attendu dépend de la règle convenue.

## Étape 3 : Affecter TOML à l'export

<figure><img src="../../../.gitbook/assets/prior-u024-fr.png" alt="Configuration d'exportation Infor IDM + M3 avec TOML"><figcaption><p>Configuration d'exportation Infor IDM + M3 avec TOML</p></figcaption></figure>

1. Ouvrez **Paramètres → Exportation** dans la bonne organisation. Créez ou ouvrez une configuration que vous êtes autorisé à gérer.
2. Choisissez le **Type de document** et, si nécessaire, la **Sous-organisation**.
3. Pour l'export, sélectionnez **Infor**, puis **Infor IDM + M3 (TOML)** comme type Infor. Dans la capture, la marque apparaît sous **Informations** et le sous-type sous **Type d’information**.
4. Ajoutez les fichiers de connexion et de mapping IDM requis. Dans le champ du mapping TOML, chargez le fichier approuvé ou choisissez le jeu enregistré avec la sélection TOML. Dans la capture, le bouton est **Sélectionner l’échantillon Toml** ; d’autres versions utilisent **Select Toml Sample** ou **Select TOML**. Le mapping `.properties` de l'autre variante M3 est un fichier différent.
5. Vérifiez type, périmètre et fichiers avant d'enregistrer. Rouvrez la configuration pour contrôler le TOML affecté. Suivez votre procédure d'approbation pour l'activation ou les modifications.

## Étape 4 : Vérifier l'export TOML actif

Dans la liste des exports, trouvez la ligne du bon type de document et de la bonne sous-organisation :

1. Elle doit être **active**, avec un indicateur vert.
2. La **Méthode d'exportation** doit être `infor-m3-toml-cloud`. `infor-m3-cloud` correspond à l'autre variante de mapping M3.
3. Ouvrez la configuration et confirmez le fichier ou jeu TOML prévu. Le titre est libre et ne suffit pas à identifier la méthode.

Cela montre la configuration actuelle ; cela ne prouve ni le fichier utilisé par un ancien export, ni la réception d'une facture par M3.

## Étape 5 : Tester les valeurs et la transmission

1. Hors production, enregistrez le jeu de règles et affectez-le à la configuration appropriée. Dans Gestion des règles, ouvrez **Test Export Json**, saisissez l'ID du document de test et choisissez **Test**. Le test utilise la configuration enregistrée et affectée, pas les modifications non enregistrées.
2. Comparez numéro de facture, fournisseur, devise, dates et total au document. Vérifiez ensuite chaque ligne de réception, taxe, coût et frais applicable. Dans l'exemple, `SINO` doit contenir `INV-1001`.
3. Testez les cas de commande et d'écart pertinents. Un en-tête correct ne valide pas à lui seul les lignes ou les règles.
4. Exécutez le test complet vers une destination autorisée. Vérifiez DocBits et faites confirmer par le responsable M3 **la réception et la comptabilisation séparément**. Une requête acceptée ne confirme pas une comptabilisation.

## Si le résultat est inattendu

| Observation | À vérifier d'abord |
| --- | --- |
| Champ vide ou incorrect | Identifiant DocBits, crochets, type de ligne et TOML enregistré affecté à la configuration active. |
| Ligne absente ou montant différent | Document source, lignes préparées et résultat des règles avant de modifier le mapping. |
| Rejet de M3 | Réponse, exigences des champs cibles et connexion. Avant un nouvel envoi, vérifiez si le document a déjà été reçu. |

Voir aussi l'[intégration M3](README.md).
