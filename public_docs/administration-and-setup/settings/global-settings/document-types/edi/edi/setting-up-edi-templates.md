---
hidden: true
---

# Configurer les attributs EDI

Un modèle EDI dans DocBits se compose de quatre fichiers au plus pour un format E-Doc d’un type de document. Vous les gérez tous sous **Paramètres → Traitement des documents → Types de documents → E-Doc** : ouvrez le groupe de format (par exemple **EDI**), et chaque fichier est affiché sous forme de carte avec les pastilles **Default** ou **Custom**, son type (JSON ou XSLT), sa version et sa date.

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-list-fr.png" alt="Format EDI existant avec ses quatre attributs configurés."><figcaption><p>Les fichiers du modèle EDI d’un type de document sur la page de paramètres E-Doc.</p></figcaption></figure>

Cliquez sur une carte pour ouvrir son éditeur. La page de détail affiche une liste déroulante **Version** dans l’en-tête (la version utilisée est marquée **Active**), le sélecteur **Document d’exemple**, **Exécuter toutes les étapes**, l’éditeur et **Enregistrer**. Dans la vue code, vous pouvez réindenter le code avec **Format**. La modification d’un fichier par défaut (Default) crée d’abord la copie propre à votre organisation sous forme de brouillon ; activez une version depuis la liste déroulante des versions pour la mettre en service.

| Fichier | Type | Objectif | Détails |
| :--- | :--- | :--- | :--- |
| Descripteur de structure | JSON | Regroupe les segments EDI répétitifs ; DocBits crée ensuite un XML intermédiaire. | [Guide](edi-structure-descriptor-file-guide/README.md) |
| Transformation | XSLT | Met en correspondance le XML intermédiaire avec le XML structuré utilisé par DocBits. Ce n’est pas une opération directe de JSON vers XML. | [Guide](edi-transformation-file-guide.md) |
| Chemins d’extraction | JSON | Expressions XPath qui associent le XML obtenu aux champs et aux colonnes de tableau DocBits. | [Guide](edi-extraction-paths-file-guide.md) |
| Aperçu | XSLT | Affichage lisible du document ; configuré séparément. | [Guide](edi-preview-file-guide.md) |

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-transformation-fr.png" alt="Attribut TRANSFORMATION actif : code source XSLT pour transformer le XML intermédiaire."><figcaption><p>L’éditeur de transformation (XSLT).</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-extraction-paths-fr.png" alt="Attribut EXTRACTIONPATHS actif : configuration JSON contenant des expressions XPath d’extraction."><figcaption><p>L’éditeur des chemins d’extraction (JSON) avec les chemins de champs et de tableaux.</p></figcaption></figure>

## Tester avant d’activer

Ouvrez le modèle que vous souhaitez vérifier, choisissez un **Document d’exemple** et cliquez sur **Exécuter toutes les étapes**. Le résultat affiche la sortie de la version sélectionnée afin que vous puissiez la vérifier avec un message représentatif. Testez les champs, les lignes et les montants avec des exemples réels et validez un brouillon avant son activation. Voir la [vue d’ensemble des paramètres EDI](README.md) pour le tableau complet.
