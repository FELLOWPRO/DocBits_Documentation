---
hidden: true
---

# Configurer les attributs EDI

Un modèle EDI dans DocBits se compose de quatre fichiers au plus pour un format E-Doc d’un type de document. Vous les gérez tous sous **Paramètres → Traitement des documents → Types de documents → E-Doc** : ouvrez le groupe de format (par exemple **EDI**), et chaque fichier est affiché sous forme de carte avec les pastilles **Default** ou **Custom**, son type (JSON ou XSLT), sa version et sa date.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-fr.png" alt="Le format EDI déplié dans l'administration E-Doc avec les cartes Transformation, Chemins d'extraction et Aperçu reliées par des flèches et le descripteur de structure en dessous, chacun avec Par défaut et son type"><figcaption><p>Les trois étapes du format EDI et le descripteur de structure.</p></figcaption></figure>

Cliquez sur une carte pour ouvrir son éditeur. La page de détail affiche une liste déroulante **Version** dans l’en-tête (la version utilisée est marquée **Actif**), le sélecteur **Document d’exemple**, **Exécuter toutes les étapes**, l’éditeur et **Enregistrer**. Dans la vue code, vous pouvez réindenter le code avec **Format**. La modification d’un fichier par défaut (Default) crée d’abord la copie propre à votre organisation sous forme de brouillon ; activez une version depuis la liste déroulante des versions pour la mettre en service.

| Fichier | Type | Objectif | Détails |
| :--- | :--- | :--- | :--- |
| Descripteur de structure | JSON | Regroupe les segments EDI répétitifs ; DocBits crée ensuite un XML intermédiaire. | [Guide](edi-structure-descriptor-file-guide/README.md) |
| Transformation | XSLT | Met en correspondance le XML intermédiaire avec le XML structuré utilisé par DocBits. Ce n’est pas une opération directe de JSON vers XML. | [Guide](edi-transformation-file-guide.md) |
| Chemins d’extraction | JSON | Expressions XPath qui associent le XML obtenu aux champs et aux colonnes de tableau DocBits. | [Guide](edi-extraction-paths-file-guide.md) |
| Aperçu | XSLT | Affichage lisible du document ; configuré séparément. | [Guide](edi-preview-file-guide.md) |

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-transformation-code-20261207-fr.png" alt="Étape Transformation du format EDI dans l'onglet Code avec la liste des versions (v4 Actif), le bouton Éditer, le champ Document d'exemple et la feuille de style XSLT"><figcaption><p>L’éditeur de transformation (XSLT) avec la liste des versions dans l’en-tête.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-extraction-code-20261207-fr.png" alt="Étape Chemins d'extraction du format EDI dans l'onglet Code avec le mappage JSON des champs et des tableaux"><figcaption><p>L’éditeur des chemins d’extraction (JSON) avec les chemins de champs et de tableaux.</p></figcaption></figure>

## Tester avant d’activer

Ouvrez le modèle que vous souhaitez vérifier, choisissez un **Document d’exemple** et cliquez sur **Exécuter toutes les étapes**. Le résultat affiche la sortie de la version sélectionnée afin que vous puissiez la vérifier avec un message représentatif. Testez les champs, les lignes et les montants avec des exemples réels et validez un brouillon avant son activation. Voir la [vue d’ensemble des paramètres EDI](README.md) pour le tableau complet.
