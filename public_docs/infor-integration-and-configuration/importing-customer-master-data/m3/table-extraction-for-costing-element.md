# Importer les éléments de coût M3 pour l'extraction de tableaux

Si DocBits signale **« Costing elements are not properly configured »** à l'ouverture d'un document, demandez à un administrateur de vérifier à la fois les données importées des éléments de coût et le paramètre d'extraction de tableaux. Ce guide montre où préparer les données et où les vérifier dans DocBits.

## 1. Préparer l'export M3

1. Dans votre environnement M3, ouvrez **PPS280** et sélectionnez les lignes d'éléments de coût dont votre organisation a besoin. Les menus et les lignes disponibles dépendent de votre tenant M3 et de vos autorisations.
2. Si votre écran M3 propose **Tools → Export to Excel**, exportez les lignes sélectionnées ou toutes les lignes nécessaires. Vérifiez la portée avant d'exporter : la boîte de dialogue historique présentée ci-dessous a un nombre maximal de lignes.
3. Conservez l'export d'origine. Travaillez sur une copie afin de pouvoir vérifier chaque colonne mappée par rapport à sa source M3.

<figure><img src="../../../.gitbook/assets/image (431).png" alt="Exemple historique de M3 PPS280 avec le menu Tools ouvert pour un export Excel"><figcaption><p>Exemple M3 historique : repérez l'action d'export dans votre propre tenant.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (432).png" alt="Boîte de dialogue historique M3 Export to Excel avec les options lignes sélectionnées, toutes les lignes et format des données"><figcaption><p>Exemple M3 historique : choisissez délibérément les lignes et le format.</p></figcaption></figure>

## 2. Préparer un CSV pour DocBits

Mappez l'export sur ces noms de colonnes avant de l'enregistrer en CSV. Vérifiez avec votre administrateur M3 la signification de chaque colonne source ; les positions des lettres dans un export Excel ne constituent pas une interface stable.

| Colonne DocBits | Valeur à vérifier dans l'export M3 |
| --- | --- |
| `costing_element` | Code de l'élément de coût |
| `description` | Nom lisible de l'élément |
| `charge_operator` | Opérateur de frais |
| `charge_type` | Type de frais |
| `distribution_method` | Méthode de répartition |
| `distribution_type` | Type de répartition |
| `charge_sequence_number` | Numéro de séquence, lorsque votre configuration le fournit |

Supprimez de la copie CSV les colonnes sans rapport. Contrôlez quelques lignes, y compris les caractères spéciaux et les valeurs vides, avant l'import. La capture ci-dessous est un **ancien exemple de feuille de calcul M3**, pas un modèle d'import DocBits.

<figure><img src="../../../.gitbook/assets/image (106).png" alt="Feuille de calcul M3 historique avec des codes d'éléments de coût, des noms et des colonnes sources supplémentaires avant le mappage"><figcaption><p>Utilisez la feuille de calcul uniquement pour identifier les données sources ; mappez ses colonnes selon leur signification.</p></figcaption></figure>

## 3. Importer dans DocBits

1. Ouvrez **Settings → Document Processing → Lookup Master Data**.
2. Dans **Imported**, sélectionnez le bouton **plus**. Cela ouvre **Upload CSV**.
3. Saisissez `costing_element` comme **Data Type** et sélectionnez votre CSV sous **File**.
4. Réglez **Delimiter** sur le séparateur utilisé par votre fichier. La boîte de dialogue actuelle peut afficher `;` au départ ; ne supposez pas que le fichier utilise une virgule.
5. Vérifiez **On Conflict**, **Replace All** et **Auto Generate Id** avec votre administrateur avant le téléversement. Ces choix peuvent modifier des données importées existantes. **Cancel** ferme la boîte de dialogue sans importer ; **Upload** lance l'import une fois le CSV et les options vérifiés.
6. Après l'import, ouvrez la nouvelle entrée sous **Imported** et vérifiez que les codes et descriptions d'éléments de coût attendus sont visibles.

<figure><img src="../../../.gitbook/assets/dbdc160-lookup-master-data-en.png" alt="Écran anglais actuel de DocBits Lookup Master Data avec le groupe Imported et son bouton plus"><figcaption><p><em>Illustration · anglais</em> — Le bouton plus à côté de Imported ouvre la boîte de dialogue de téléversement CSV.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc160-upload-csv-en.png" alt="Boîte de dialogue anglaise actuelle Upload CSV avec Data Type, File, Delimiter, On Conflict, Replace All et Auto Generate Id"><figcaption><p><em>Illustration · anglais</em> — Faites correspondre le séparateur à votre fichier et vérifiez les options de remplacement avant le téléversement.</p></figcaption></figure>

## 4. Vérifier le paramètre d'extraction

Ouvrez **Settings → Document Processing → Classification and Extraction → Extraction** et trouvez **Table extraction for costing element**. Vérifiez que le paramètre est configuré pour le type de document que vous testez. Rouvrez ensuite un document approprié et confirmez que l'erreur de configuration d'origine a disparu. Si elle persiste, communiquez à votre administrateur le type de document, le code de l'élément de coût et le texte exact de l'erreur.

<figure><img src="../../../.gitbook/assets/table-extraction-costing-element-20261207.png" alt="Écran actuel de DocBits Classification and Extraction, section Extraction, avec le paramètre Table extraction for costing element"><figcaption><p>Le paramètre se trouve dans la section Extraction de Classification and Extraction.</p></figcaption></figure>

Les captures d'écran de la Sandbox des boîtes de dialogue Lookup Master Data et Upload CSV montrent les commandes actuelles dans l'organisation synthétique **DocBits Documentation Test A**. Aucun export M3 ni CSV n'a été téléversé lors de la préparation de ce guide ; le résultat de l'import doit donc être vérifié dans votre propre environnement.

**Guides associés** · [M3](README.md) · [Mappage des champs](../field-mappings.md)
