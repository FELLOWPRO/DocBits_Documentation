# FatturaPA : afficher un attribut sur les lignes de facture

FatturaPA est le format italien de facture électronique (voir le [guide Italie](supported-electronic-documents/italy.md) pour les formats pris en charge). Cette page explique où vérifier un attribut de ligne, tel qu'un numéro de bon de commande, avant de modifier son extraction ou l'aperçu de la facture. Utilisez-la lorsqu'une valeur du XML manque dans le tableau de facture de l'écran de validation, ou lorsqu'elle est extraite mais n'apparaît pas dans l'aperçu de la facture. **N'ajoutez pas une deuxième colonne `PURCHASE_ORDER` sans avoir d'abord vérifié le mappage actif :** le mappage standard en contient déjà une.

## Trouver les trois fichiers FatturaPA

Ouvrez **Paramètres → Traitement des documents → Types De Documents → Invoice → E-Doc**, puis développez **FATTURAPA**. La liste actuelle contient trois fichiers différents :

* **TRANSFORMATION (XSLT)** lit le XML FatturaPA source et produit les données de facture normalisées.
* **PREVIEW (XSLT)** construit l'aperçu visuel de la facture (style HTML/PDF) à partir de ces données.
* **EXTRACTION PATHS (JSON)** mappe les valeurs normalisées vers les champs DocBits et les colonnes de tableau.

<figure><img src="../../../../../.gitbook/assets/dbdc-627-fatturapa-list-fr.png" alt="Paramètres E-Doc en français montrant FATTURAPA avec Transformation, Preview et Extraction Paths"><figcaption><p>La liste des fichiers FATTURAPA dans les paramètres E-Doc.</p></figcaption></figure>

## Vérifier la valeur de ligne extraite

Ouvrez **EXTRACTION PATHS (JSON)**. Dans la version active, recherchez le tableau `tables` et ses `columns`. La version standard contient déjà `{"name": "PURCHASE_ORDER", "path": "PURCHASE_ORDER"}`. Vérifiez la valeur sur une vraie facture de test avant de la modifier. Si vous avez besoin d'un autre attribut, identifiez sa valeur dans les données normalisées, puis ajoutez un nom de colonne distinct et le chemin correspondant dans une version brouillon.

<figure><img src="../../../../../.gitbook/assets/dbdc-627-fatturapa-json-fr.png" alt="FATTURAPA Extraction Paths JSON avec la version active et une colonne de tableau PURCHASE_ORDER existante"><figcaption><p>Le mappage d'extraction JSON actif contient déjà une colonne bon de commande.</p></figcaption></figure>

## Ne modifier la transformation ou l'aperçu qu'en cas de besoin

Si la valeur normalisée manque, examinez **TRANSFORMATION (XSLT)** et le chemin XML source qui doit la produire. Une modification ici affecte les données utilisées par les étapes ultérieures de mappage et d'aperçu. Si la valeur est correctement extraite mais absente de la facture visuelle, examinez **PREVIEW (XSLT)** et la ligne de tableau correspondante dans ce modèle. Les deux fichiers XSLT ont des finalités différentes.

<figure><img src="../../../../../.gitbook/assets/dbdc-627-fatturapa-transformation-fr.png" alt="FATTURAPA Transformation XSLT active produisant des données INVOICE normalisées"><figcaption><p>La transformation lit le XML source et construit les champs de facture normalisés.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc-627-fatturapa-preview-fr.png" alt="FATTURAPA Preview XSLT actif avec sortie HTML et styles du tableau de facture"><figcaption><p>L'aperçu contrôle la sortie visuelle de la facture.</p></figcaption></figure>

Utilisez le crayon sur une carte de version pour préparer une modification. Vérifiez le brouillon et utilisez **Aperçu** avec une facture FatturaPA représentative avant de l'activer. L'activation d'un brouillon modifie le résultat pour toutes les futures factures FatturaPA de votre organisation ; testez donc d'abord.

Ne supposez pas un pays d'origine fixe pour tous les documents électroniques. Vérifiez le pays, la devise et le format numérique de la facture par rapport au document source et à la configuration de votre organisation.
