# Guide de fichier d'aperçu EDI

Le fichier **APERÇU** (PREVIEW) contrôle la manière dont un document EDI structuré est affiché pour être lu par une personne. Dans DocBits, il s’agit d’une configuration **XSLT**, distincte du mappage JSON des **CHEMINS D’EXTRACTION**. Utilisez ce guide si vous gérez les formats de documents électroniques de votre organisation.

## Trouver le fichier d’aperçu

1. Allez dans **Paramètres → Traitement des documents → Types de documents** et ouvrez **E-Doc** pour le type de document concerné.
2. Développez le format électronique, par exemple **EDI**.
3. Sélectionnez la carte **Aperçu** (type XSLT). Cette carte est le fichier de feuille de style ; pour le tester, utilisez **Document d’exemple** et **Exécuter toutes les étapes** sur la page de détail (voir ci-dessous).

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-list-fr.png" alt="Format EDI existant avec ses quatre attributs configurés."><figcaption><p>Choisissez l’étape Aperçu (XSLT) du format EDI.</p></figcaption></figure>

## Comprendre l’éditeur et les versions

L’en-tête de la page de détail affiche le format et une liste déroulante des versions. **Active** marque la version actuellement utilisée. L’éditeur contient une feuille de style XSLT. Son HTML et son CSS contrôlent la mise en page et l’apparence ; XSLT insère les valeurs du document structuré. **Format** met en forme la source pour la lecture et n’active pas de version.

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-preview-fr.png" alt="Attribut PREVIEW actif : code source XSLT dans l’éditeur ; cette vue ne montre pas l’aperçu rendu du document."><figcaption><p>La feuille de style APERÇU et ses versions.</p></figcaption></figure>

**Modifier** (ou le crayon dans la liste déroulante des versions) crée un **brouillon** pour les modifications. Après avoir vérifié vos changements, activez le brouillon avec sa coche dans la liste déroulante. Une version activée remplace la version précédemment active. Ne supprimez qu’un brouillon indésirable avec l’icône de corbeille. **Enregistrer** est désactivé tant que la feuille de style n’est pas un XML bien formé.

## Tester un aperçu

Sélectionnez un **Document d’exemple** et cliquez sur **Exécuter toutes les étapes**. Inspectez le document affiché pour vérifier si les libellés, les valeurs et les lignes de tableau sont lisibles.

Pour la correspondance champ-XML, utilisez le [guide des chemins d’extraction](edi-extraction-paths-file-guide.md). Pour l’étape de conversion de la source, voir le [guide de la transformation](edi-transformation-file-guide.md). Le [guide vidéo EDI](edi-videos.md) propose une présentation pas à pas.
