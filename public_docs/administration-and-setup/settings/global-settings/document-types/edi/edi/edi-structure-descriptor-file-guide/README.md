# EDI Structure Descriptor File Guide

## 1. Overview

Le **Structure Descriptor File** est un fichier **JSON** qui définit comment les segments EDI répétitifs (par exemple `N1`–`N4`) sont regroupés en une sortie structurée. Il constitue la première étape du traitement EDI :

* **Analyse précise** des segments liés en tant qu'unités uniques.
* **Sortie cohérente** pour la [Transformation](../edi-transformation-file-guide.md) et les systèmes en aval.

_Pour un exemple complet avec le détail des segments, consultez_ [_Structure Descriptor Example_](edi-structure-descriptor.md)_._

## 2. Access & Basic Editing

#### **Accéder au fichier**

1. Accédez à **Paramètres → Traitement des documents → Types de documents** et ouvrez **E-Doc** pour le type de document que vous souhaitez configurer (par exemple _Bon de commande_). Ces fichiers sont normalement gérés par des administrateurs.

    <!-- dbdc-139-edi-sd-list-en.png --><figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-139-edi-sd-list-en.png" alt="Ancienne vue de la page E-Doc avec le format EDI déplié et la ligne JSON STRUCTURE DESCRIPTOR listée au-dessus de TRANSFORMATION, PREVIEW et EXTRACTION PATHS"><figcaption><em>Illustration · anglais</em> — Ouvrez E-Doc pour votre type de document ; le format EDI liste ses fichiers de configuration.</figcaption></figure>

2. Dépliez le format **EDI**. Ses étapes sont affichées sous forme de cartes de pipeline, et le descripteur de structure est listé avec les autres attributs du format.
3. Sélectionnez le **descripteur de structure** (type JSON) pour l'ouvrir.

#### **Gestion des brouillons**

La liste déroulante **Version** de l'en-tête présente les versions du fichier. La version marquée **Active** est celle utilisée par DocBits.

* **Créer un brouillon** : cliquez sur **Modifier** (ou sur le crayon ✏️ de la liste déroulante) pour commencer la modification. Le fichier actif lui-même ne peut pas être modifié directement.
* **Supprimer des brouillons** : utilisez l'icône corbeille 🗑️ pour supprimer les brouillons inutilisés et inactifs.
* **Enregistrer** est désactivé tant que le JSON est invalide.
* **Activer les modifications** : cliquez sur l'icône de validation ✅ d'un brouillon pour approuver et publier vos modifications.
  * <mark style="color:red;">**Note**</mark> : l'activation d'une nouvelle version **désactive automatiquement** la précédente.

<!-- dbdc-139-edi-sd-detail-en.png --><figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-139-edi-sd-detail-en.png" alt="Ancienne vue de l'éditeur JSON Structure Descriptor avec la liste des versions à gauche, la version 1 marquée Active et une icône crayon permettant de créer un brouillon"><figcaption><em>Illustration · anglais</em> — Le fichier Structure Descriptor et sa liste des versions ; le crayon crée un brouillon que vous pouvez modifier.</figcaption></figure>

## 3. Tester avec un document d'exemple (sortie analysée)

Le sélecteur **Document d'exemple** et **Exécuter toutes les étapes** vous permettent de tester comment un fichier EDI importé est analysé avec le Structure Descriptor actuellement affiché, avant d'activer une quelconque modification.

#### Utilisation

* Importez un fichier EDI via le flux d'import standard.
* Ouvrez le fichier **Structure Descriptor** comme décrit ci-dessus.
* Sous **Document d'exemple**, choisissez le fichier importé dans la liste des derniers documents, ou collez son ID ou son URL.

    <div align="left"><!-- dbdc-139-edi-sd-preview-en.png --><figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-139-edi-sd-preview-en.png" alt="Ancienne vue de la page Structure Descriptor avec le panneau de test ouvert, montrant le champ de saisie Document Id et le bouton Test" width="560"><figcaption><em>Illustration · anglais</em> — Le panneau de test dans l'ancienne vue ; aujourd'hui, vous choisissez un document d'exemple et cliquez sur Exécuter toutes les étapes.</figcaption></figure></div>

* Cliquez sur **Exécuter toutes les étapes**.
* La **sortie structurée** obtenue s'affiche à côté de l'éditeur.

Cette fonction est particulièrement utile pour déboguer les mappages et valider les regroupements structurels en temps réel. Un document EDI représentatif de votre propre format est nécessaire ; le résultat affiché dépend du fichier importé.

## 4. Video Walkthrough

Un guide vidéo pour ce type de fichier est disponible sur la [page Videos.](../edi-videos.md)\
Utilisez-le pour suivre pas à pas la configuration, la modification et l'usage de Preview.

**Risque :** l'activation d'un brouillon remplace immédiatement la version active pour les nouveaux documents EDI. Validez les modifications dans un brouillon avec **Exécuter toutes les étapes** avant de l'activer.
