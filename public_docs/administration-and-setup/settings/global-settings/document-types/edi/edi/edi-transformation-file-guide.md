# Guide de fichier de transformation EDI

La configuration **TRANSFORMATION** convertit l’entrée EDI en XML structuré utilisé par DocBits. Il s’agit d’une feuille de style **XSLT**. Ce guide s’adresse aux personnes qui maintiennent un format de document électronique ; vous avez besoin d’un document EDI représentatif pour vérifier une modification.

## Ouvrir la transformation

1. Allez dans **Paramètres → Traitement des documents → Types de documents** et ouvrez **E-Doc** pour le type de document que vous souhaitez configurer.
2. Développez le format **EDI**. Ses étapes sont affichées sous forme de cartes de pipeline. Sélectionnez la carte **Transformation** (type XSLT). Les captures d’écran montrent un type de document **Bon de commande** ; les étapes sont identiques pour les autres types de documents.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-fr.png" alt="Le format EDI déplié dans l'administration E-Doc avec les cartes Transformation, Chemins d'extraction et Aperçu reliées par des flèches et le descripteur de structure en dessous, chacun avec Par défaut et son type"><figcaption><p>Les trois étapes du format EDI et le descripteur de structure.</p></figcaption></figure>

## Lire la feuille de style et la version

L’en-tête affiche le format et une liste déroulante de ses versions ; **Actif** marque la version actuellement utilisée. La feuille de style apparaît dans l’éditeur. L’exemple présenté utilise `xsl:value-of` pour copier des valeurs telles que le numéro de commande (`//BEG/BEG03`) et la date de commande de l’entrée EDI vers une structure XML `PURCHASE_ORDER`, avec un `ORDER_LINE` par ligne d’article `PO1`. Une transformation de facture fonctionne de la même manière, mais produit une structure de facture. Votre document peut utiliser d’autres chemins EDI. **Format** met en forme la source pour la lecture ; il n’active pas de version. Si vous modifiez une étape par défaut (Default), DocBits crée d’abord la copie propre à votre organisation.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-transformation-code-20261207-fr.png" alt="Étape Transformation du format EDI dans l'onglet Code avec la liste des versions (v4 Actif), le bouton Éditer, le champ Document d'exemple et la feuille de style XSLT"><figcaption><p>La transformation EDI active d’un bon de commande dans l’onglet Code.</p></figcaption></figure>

**Modifier** (ou le crayon dans la liste déroulante des versions) crée un **brouillon** pour les modifications. Vérifiez et testez le brouillon avant de l’activer avec sa coche dans la liste déroulante. Une version activée remplace la version précédemment active. L’icône de corbeille supprime un brouillon indésirable ; elle n’est proposée que pour les brouillons inactifs lorsqu’il existe plus d’une version.

## Tester avant l’activation

Sélectionnez un **Document d’exemple**, l’un des derniers documents de ce format ou un ID ou une URL de document collé, et cliquez sur **Exécuter toutes les étapes**. Comparez la sortie renvoyée avec le document d’origine et les champs XML attendus.

Après la transformation, DocBits utilise les [chemins d’extraction](edi-extraction-paths-file-guide.md) pour associer les valeurs XML aux champs. Le [fichier d’aperçu](edi-preview-file-guide.md) contrôle l’affichage lisible. Voir le [guide vidéo EDI](edi-videos.md) pour une présentation pas à pas.

## Type de document et activation

* Un fichier propre à l’organisation (Custom) prévaut sur le fichier par défaut (Default) pour le format de document électronique détecté.
* Vérifiez quel nœud du XML transformé fournit le type de document (`invoice_type`) ; le chemin dépend du format. Un Aperçu rendu ne prouve pas le type de document enregistré.
* **Enregistrer** stocke un brouillon ; activez-le avec la coche après les tests. Enregistrer est désactivé tant que le XSLT n’est pas un XML bien formé.

Pour les avoirs affichés comme factures (codes de type 381/261), voir le [guide de dépannage de la classification](../credit-note-recognized-as-invoice.md).
