# Types de documents

Un type de document indique à DocBits quelle sorte de document il traite (par exemple une facture ou une confirmation de commande) et comment : quels champs et colonnes de tableau sont extraits, comment les valeurs sont corrigées et contrôlées, quelle mise en page le vérificateur voit et quels scripts s’exécutent. Chaque type de document est configuré séparément.

**Où :** Paramètres → Traitement des documents → Types de documents (groupe **Traitement des documents** de la barre latérale). Un accès administrateur est nécessaire.

{% embed url="https://youtu.be/pFz_6tvNlU4" %}
Types de documents DocBits expliqués : créer, configurer et attribuer les paramètres de traitement
{% endembed %}

## Aperçu

La page Types de documents liste tous les types de documents reconnus et traités par DocBits. Elle est divisée en deux sections :

* **Types de documents par défaut** : types préconfigurés fournis par DocBits (par exemple Facture, Note de crédit, Bon de livraison, Confirmation de commande, Bon de commande et Contrat ; la liste exacte dépend de votre organisation). Chaque carte porte un badge **Standard**. Ces types ne peuvent pas être supprimés. Les types qui ne sont pas disponibles pour votre groupe d’utilisateurs ne sont pas affichés.
* **Types de documents personnalisés** : types que vous créez pour vos besoins métier spécifiques. Une carte personnalisée affiche en plus une icône de corbeille pour supprimer le type. Un type personnalisé ne peut plus être renommé après sa création.

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207-fr.png" alt="La page Types de documents avec la section Types de documents par défaut : les cartes Facture, Note de crédit, bon de Livraison, Confirmation de Commande, Contrat et Impôt total retenu à la source, chacune avec un badge Standard, les interrupteurs Activer et Extraction, un engrenage et les liens de configuration"><figcaption><p>La page Types de documents. Chaque carte porte les interrupteurs Activer et Extraction, l’engrenage Paramètres et les liens de configuration décrits ci-dessous.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/doctypes-custom-overview-20261207-fr.png" alt="La section Types de documents personnalisés avec le bouton Nouveau ; chaque carte personnalisée affiche les interrupteurs Activer et Extraction, l’engrenage et une icône de corbeille"><figcaption><p>La section Types de documents personnalisés. Contrairement aux types par défaut, chaque carte personnalisée porte une icône de corbeille.</p></figcaption></figure>

## Commandes par type de document

Chaque carte de type de document affiche :

| Commande | Description |
|---------|-------------|
| **Activer** | Commutateur qui active ou désactive ce type de document pour le traitement. Voir [Activer ou désactiver un type de document](activation.md). |
| **Extraction** | Commutateur qui sélectionne le mode d’extraction, **Flex** ou **Fix**. Il n’active ni ne désactive l’extraction. Le mode ne peut être modifié que pour les types de documents personnalisés ; pour les types par défaut, la modification est rejetée avec un message d’erreur. |
| **Paramètres** (icône d’engrenage) | Ouvre [Plus de paramètres](more-settings/README.md) pour ce type de document, par exemple Règles de validation personnalisées, Règles de transformation et Détection des doublons. |
| **Supprimer** (icône de corbeille, types personnalisés uniquement) | Supprime le type de document personnalisé après confirmation. Voir [Supprimer un type de document personnalisé](#supprimer-un-type-de-document-personnalise). |

## Liens de configuration

Sous les commutateurs Activer et Extraction, chaque carte propose des liens vers les zones de configuration de ce type de document. **Plans**, **Champs**, **Tables**, **Formation du modèle** et **Sous-types de documents** sont toujours affichés. **Règles de validation**, **Règles de transformation**, **Scénarios**, **E-Doc** et **Journaux** n’apparaissent que si la fonctionnalité correspondante est activée pour le type ou pour l’organisation ; une carte peut donc afficher moins de liens que la liste ci-dessous.

| Lien | Ce que vous configurez | Guide |
|------|--------------------|-------|
| **Plans** | L’emplacement des champs sur l’image du document dans la vue de validation. | [Gestionnaire de mise en page](layout-manager/README.md) |
| **Champs** | Les champs de données que DocBits extrait de ce type de document. | [Champs](fields/README.md) |
| **Tables** | Les colonnes du tableau des lignes d’articles. | [Colonnes de tableau](table-columns/README.md) |
| **Règles de validation** | Vos propres règles pour les valeurs qui doivent être correctes avant qu’un document puisse être exporté. | [Règles de validation personnalisées](custom-validation-rules.md) |
| **Règles de transformation** | Étapes qui corrigent les valeurs après l’extraction et avant la validation. | [Règles de transformation](transformation-rules/README.md) |
| **Scénarios** | Scripts qui s’exécutent pendant le traitement d’un document. | [Scripts](script/README.md) |
| **Formation du modèle** | Les données d’entraînement et le modèle de ce type de document. | [Entraînement du modèle](model-training/README.md) |
| **E-Doc** | Normes de documents électroniques telles que XRechnung, ZUGFeRD, EDI et FatturaPA. | [E-Docs](edi/README.md) |
| **Sous-types de documents** | Sous-catégories de ce type de document, par exemple une par modèle de fournisseur. | [Sous-types de documents](document-sub-types.md) |
| **Journaux** | Une entrée par évaluation d’une règle de validation, de transformation ou de sélection de mise en page, avec la trace des conditions. | [Journaux](custom-validation-rules.md#logs) |

## Règles de validation personnalisées

Les règles de validation personnalisées sont des règles que **vous** rédigez pour un seul type de document. Elles contrôlent des valeurs que les contrôles de champ standard ne couvrent pas, par exemple un numéro d’identification fiscale du fournisseur exigé uniquement pour les factures allemandes supérieures à 250 EUR, ou une date d’échéance qui ne doit pas précéder la date de facture. Chaque règle comporte une condition qui détermine si elle s’applique, un contrôle qui doit être vrai et une gravité qui détermine si une violation bloque le document (Erreur) ou affiche seulement un message (Avertissement).

Deux points à connaître avant de les utiliser :

* Les règles sont activées **par type de document**, pas pour toute l’organisation. Ouvrez l’engrenage des paramètres de la carte, ouvrez le panneau **Règles de validation personnalisées** et activez le commutateur. La carte affiche alors le lien **Règles de validation**.
* Tant que le commutateur est activé, les contrôles de montants intégrés (montant total = net + taxe, et contrôles des montants de ligne) sont remplacés par vos règles. Recréez sous forme de règles les contrôles sur lesquels vous comptez avant de l’activer.

Le lien de la carte ouvre la liste des règles du type de document, où vous créez, activez, modifiez, testez et supprimez des règles.

{% hint style="info" %}
Pour copier une règle au lieu de la recréer, suivez [Dupliquer une règle de validation personnalisée](duplicate-a-custom-validation-rule.md).
{% endhint %}

[Règles de validation personnalisées](custom-validation-rules.md) explique tout le déroulement : activation, liste des règles, les trois niveaux (champ d’en-tête, ligne de tableau, tableau entier), les contrôles (Obligatoire, Formule, Motif, Plage, Comparer des champs, Valeurs autorisées, Liste de valeurs), l’étape de condition [Conditions de règle (S’applique lorsque)](rule-conditions-applies-when.md), le test d’une règle sur un document, les [journaux](custom-validation-rules.md#logs) d’exécution, des recettes prêtes à l’emploi et le dépannage.

## Champs et informations requises

Le lien **Champs** d’une carte ouvre la configuration des champs du type de document : groupe, nom technique du champ, libellé d’affichage, obligatoire, lecture seule, masqué, et seuils OCR et Match Score. Un libellé d’affichage lisible est un réglage distinct du nom technique du champ ; le modifier ne crée pas de nouveau champ. Marquer un champ comme obligatoire signifie qu’une valeur doit être fournie. Cela n’invente pas une valeur manquante et ne garantit pas une extraction correcte. Voir [Champs](fields/README.md) et [Ajout et édition de champs](fields/adding-and-editing-fields.md).

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/fr.mp4" %}
Configurer les champs d’un type de document
{% endembed %}

[Regarder avec des sous-titres](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/fr.html)

Avant d’utiliser en production une configuration modifiée, testez-la avec des documents représentatifs.

## Créer un type de document personnalisé

1. Faites défiler jusqu’à la section **Types de documents personnalisés**.
2. Cliquez sur **+ Nouveau**.
3. Saisissez un nom clair pour le nouveau type de document. Le nom peut contenir des lettres, des chiffres, des espaces, des traits d’union et des traits de soulignement. DocBits convertit les espaces en traits de soulignement et le nom en majuscules, et il ne doit pas correspondre à un type par défaut ou personnalisé existant. Le nom ne peut pas être modifié par la suite.
4. Effectuez les étapes de configuration proposées pour le mode d’extraction prévu, les champs, les groupes et les éventuels tableaux.
5. Une fois terminé, activez **Activer** sur la nouvelle carte. **Un nouveau type de document est inactif par défaut** et ne traite aucun document tant que vous ne l’avez pas activé.

L’entraînement du modèle et la configuration de l’extraction sont distincts du simple enregistrement d’un indicateur de champ obligatoire.

## Supprimer un type de document personnalisé

Seuls les types de documents personnalisés peuvent être supprimés. Les types par défaut n’ont pas d’icône de corbeille.

1. Sur la carte du type personnalisé, cliquez sur l’icône de corbeille.
2. Confirmez la boîte de dialogue **Êtes-vous sûr ?** avec **Supprimer**. Il n’y a pas d’annulation dans l’interface.

<figure><img src="../../../../.gitbook/assets/doctypes-delete-dialog-20261207-fr.png" alt="La boîte de dialogue de confirmation Êtes-vous sûr ? Confirmez votre sélection ! avec les boutons Annuler et Supprimer au-dessus de la page Types de documents"><figcaption><p>La suppression d’un type personnalisé demande une confirmation. Annuler laisse le type inchangé.</p></figcaption></figure>

La suppression retire le type ainsi que ses groupes de champs, champs, règles de validation de champ, tableaux et colonnes de tableau. Elle ne vérifie pas s’il existe des documents de ce type, et les documents existants ne sont ni modifiés ni supprimés. Désactivez le type au lieu de le supprimer si vous souhaitez seulement arrêter le traitement, car la désactivation conserve toute la configuration (voir [Activer ou désactiver un type de document](activation.md)).

{% hint style="info" %}
Voir [Configurer un type de document](../../../setup/document-types/) pour la procédure de configuration détaillée.
{% endhint %}
