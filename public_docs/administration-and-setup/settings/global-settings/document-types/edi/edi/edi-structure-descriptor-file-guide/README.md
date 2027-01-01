# EDI Structure Descriptor File Guide

## 1. Overview

Le **Structure Descriptor File** est un fichier **JSON** qui définit comment les segments EDI répétitifs (par exemple `N1`–`N4`) sont regroupés en une sortie structurée. Il constitue la première étape du traitement EDI :

* **Analyse précise** des segments liés en tant qu'unités uniques.
* **Sortie cohérente** pour la [Transformation](../edi-transformation-file-guide.md) et les systèmes en aval.

_Pour un exemple complet avec le détail des segments, consultez_ [_Structure Descriptor Example_](edi-structure-descriptor.md)_._

## 2. Access & Basic Editing

#### **Accéder au fichier**

1. Dans les paramètres, ouvrez la liste des types de documents. Repérez le bon de commande (`PURCHASE_ORDER`) et ouvrez **E-Doc**.

    <figure><img src="../../../../../../../.gitbook/assets/edi-structure-list-20270101-fr.png" alt="Configuration EDI d’un bon de commande avec la carte JSON sous les trois étapes de traitement"><figcaption><p>Le descripteur se trouve en bas à gauche, sous la transformation.</p></figcaption></figure>

2. Développez **International et autres**, puis **EDI**.
3. Sous les trois étapes de traitement, ouvrez la carte JSON **Descripteur de structure**. Elle correspond au quatrième onglet de l’éditeur.

#### **Gestion des brouillons**

Ouvrez la liste des versions en haut de la page en cliquant sur **v1** dans cet exemple. DocBits utilise la version qui porte la mention **Actif**.

* Sélectionnez **Éditer** pour créer un brouillon. La version active reste inchangée.
* **Supprimer des brouillons** : utilisez l'icône corbeille 🗑️ pour supprimer les brouillons inutilisés et inactifs.
* **Enregistrer** est désactivé tant que le JSON est invalide.
* **Activer les modifications** : cliquez sur l'icône de validation ✅ d'un brouillon pour approuver et publier vos modifications.
  * <mark style="color:red;">**Opmerking**</mark> : l'activation d'une nouvelle version **désactive automatiquement** la précédente.

<figure><img src="../../../../../../../.gitbook/assets/edi-structure-detail-20270101-fr.png" alt="Éditeur JSON affichant la version active v1 et les champs du groupe N1"><figcaption><p>Dans cet exemple, les segments N1, N2, N3, N4 et PER font partie du même groupe.</p></figcaption></figure>

## 3. Tester avec un document d'exemple (sortie analysée)

Avant d’activer vos modifications, vérifiez comment DocBits regroupe les segments du bon de commande.

#### Utilisation

1. Dans **Document d'exemple**, choisissez le bon de commande `Beispielbestellung EDI` (`edi_purchase_order.edi`). Pour tester vos propres données, importez un fichier EDI du même type et sélectionnez-le ici.
2. Cliquez sur **Exécuter toutes les étapes** et attendez la fin du traitement.
3. Ouvrez **Flux**, puis sélectionnez **XML source** tout à gauche.

<figure><img src="../../../../../../../.gitbook/assets/edi-structure-preview-20270101-fr.png" alt="Flux avec le nœud XML source sélectionné et les premières lignes du fichier EDI analysé sous le diagramme"><figcaption><p>Le XML source présente les groupes avant la transformation. Le XML DocBits montre le résultat de la transformation.</p></figcaption></figure>

Recherchez `N1` dans le XML source. Si la commande comporte plusieurs adresses, vérifiez que les segments `N2`, `N3` et `N4` se rapportent à la bonne adresse.

## 4. Video Walkthrough

Un guide vidéo pour ce type de fichier est disponible sur la [page Videos.](../edi-videos.md)\
Utilisez-le pour suivre pas à pas la configuration, la modification et l'usage de Preview.

**Risque :** l'activation d'un brouillon remplace immédiatement la version active pour les nouveaux documents EDI. Validez les modifications dans un brouillon avec **Exécuter toutes les étapes** avant de l'activer.
