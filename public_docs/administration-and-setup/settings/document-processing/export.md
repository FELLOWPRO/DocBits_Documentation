# Exportation

Les exportations envoient les documents approuvés et leurs données extraites vers un système cible : votre ERP, une archive telle qu'Infor IDM, un serveur de fichiers ou tout système acceptant un webhook. Vous définissez ici une ou plusieurs configurations d'exportation par type de document. La configuration exécutée pour un document dépend de son type de document et, éventuellement, de sa sous-organisation.

## Où le trouver

**Paramètres → Traitement des documents → Exportation** (groupe **Traitement des documents** de la barre latérale).

<figure><img src="../../../.gitbook/assets/s150-export_settings_menu_access-fr.png" alt="L'entrée Exportation dans le groupe Traitement des documents de la barre latérale des paramètres"><figcaption><p>Ouvrez les configurations d'exportation depuis le groupe Traitement des documents dans les Paramètres.</p></figcaption></figure>

## La liste des exportations

La page Exportation affiche toutes les exportations configurées et indique si elles sont actives. Chaque ligne affiche :

* **Indicateur de statut** : vert signifie que l'exportation est active, rouge qu'elle est désactivée.
* **Nom** : le nom de la configuration d'exportation.
* **Type de document** : le type de document pour lequel l'exportation est configurée.
* **Sous-organisation** : renseignée si l'exportation est limitée à une sous-organisation.
* **Méthode d'exportation** : où le document est envoyé (par exemple Infor, IDM, SFTP).
* **Actions** : modifier, supprimer ou activer/désactiver la configuration.

### Règles pour les exportations actives

Pour chaque type de document au sein d'une organisation ou d'une sous-organisation :

* Vous ne pouvez avoir qu'**une seule exportation Infor active**.
* Vous ne pouvez avoir qu'**une seule exportation non-Infor active** (par exemple Webhook ou SFTP).

Vous pouvez avoir en même temps une exportation Infor active et une exportation non-Infor active pour le même type de document. Vous pouvez aussi configurer des exportations différentes pour des sous-organisations différentes, par exemple une exportation Infor pour la sous-organisation A et une autre pour la sous-organisation B.

## Activation depuis l'écran de modification

Une configuration existante possède un interrupteur **Actif** dans le pied de page de son écran de modification, juste à côté de **Enregistrer**.

1. Ouvrez la configuration en modification (**Modifier**).
2. Placez l'interrupteur **Actif** dans l'état souhaité, puis sélectionnez **Enregistrer**.

DocBits active ou désactive ensuite la configuration avec le même contrôle que la liste : si une autre configuration du même type de document est déjà active, l'activation est refusée. Enregistrer le formulaire ne modifie plus l'état enregistré à lui seul ; l'interrupteur du pied de page et le statut affiché dans la liste montrent toujours le même état.

<figure><img src="../../../.gitbook/assets/core2163-export-edit-active-toggle-fr.png" alt="Écran de modification d'une configuration d'exportation avec l'interrupteur Actif dans le pied de page entre Annuler et Enregistrer"><figcaption><p>L'interrupteur Actif à côté d'Enregistrer dans l'écran de modification de la configuration d'exportation.</p></figcaption></figure>

## Créer une nouvelle exportation

1. Sélectionnez **Nouveau**.
2. Sélectionnez le **Type d'exportation** (voir le tableau ci-dessous).
3. Renseignez les champs communs et les champs propres au type d'exportation.
4. Enregistrez la configuration.

<figure><img src="../../../.gitbook/assets/s150-export_create_new_button-fr.png" alt="Le formulaire de nouvelle configuration d'exportation avec ses informations de base"><figcaption><p>Le formulaire d'une nouvelle configuration d'exportation.</p></figcaption></figure>

## Quel type d'exportation me faut-il ?

| Type d'exportation | À utiliser lorsque |
| --- | --- |
| **Webhook** | Un de vos systèmes accepte des documents via une URL HTTP. |
| **SFTP** | Vous livrez des fichiers vers un serveur SFTP, éventuellement transformés avec un fichier XSLT. |
| **SMB** | Vous livrez des fichiers vers un partage réseau Windows, éventuellement transformés avec un fichier de mappage JPL. |
| **Infor Export to SFTP** | Vous envoyez la sortie de mappage Infor (IDM et BOD) vers un dossier SFTP. |
| **Infor IDM** | Vous archivez des documents dans Infor IDM. |
| **Infor ION** | Vous envoyez des documents à Infor via ION sous forme de BOD. |
| **Infor IDM + ION BOD** | Vous archivez dans IDM et envoyez un BOD via ION dans une seule configuration. |
| **Infor IDM + LN** | Vous archivez dans IDM et comptabilisez dans Infor ERP (LN) pour CloudSuite. |
| **Infor IDM + M3** | Vous archivez dans IDM et comptabilisez dans Infor M3 pour CloudSuite. |
| **Infor IDM + M3 (toml)** | Comme ci-dessus, mais le mappage M3 est un fichier TOML (par exemple créé avec le gestionnaire de règles). |

## Champs communs

Ces champs existent dans tous les types d'exportation :

| Champ | Description |
| --- | --- |
| **Titre** | Nom de la configuration d'exportation, affiché dans la liste des exportations. |
| **Sous-organisation** (facultatif) | Si vide, l'exportation s'applique à l'organisation principale. Si renseignée, elle ne s'applique qu'à cette sous-organisation. |
| **Type de document** | Le type de document auquel cette exportation s'applique. |

## Champs par type d'exportation

### Webhook

<figure><img src="../../../.gitbook/assets/prior-t006-fr.png" alt="Configuration d'exportation Webhook"><figcaption><p>Configuration d'exportation Webhook</p></figcaption></figure>

| Champ | Description |
| --- | --- |
| **URL d'exportation** | L'URL de destination à laquelle le document est envoyé. |

### SFTP

<figure><img src="../../../.gitbook/assets/prior-t007-fr.png" alt="Configuration d'exportation SFTP"><figcaption><p>Configuration d'exportation SFTP</p></figcaption></figure>

| Champ | Description |
| --- | --- |
| **Nom d'utilisateur** | Nom d'utilisateur du serveur SFTP. |
| **Mot de passe** | Mot de passe du compte SFTP. Le compte doit disposer d'un accès en écriture au dossier. |
| **URL du serveur** | Nom d'hôte ou adresse IP du serveur SFTP. |
| **Port** | Port du serveur SFTP. |
| **Dossier** | Chemin sur le serveur dans lequel les documents sont téléversés (par exemple `/incoming/invoices/`). Le dossier doit exister et être accessible en écriture. |
| **Fichier XSLT (facultatif)** | Transforme le format d'exportation DocBits par défaut. Utilisez-le uniquement si le système destinataire a besoin d'une autre structure. Laissez-le vide si le format par défaut suffit. |

**Paramètres avancés**

| Paramètre | Description |
| --- | --- |
| **Mode de nom de fichier** | Indique si le fichier exporté conserve son nom d'origine ou est renommé avec l'identifiant de document DocBits. |
| **Inclure l'historique du document** | Si activé, le fichier exporté inclut l'historique du document, d'après les journaux disponibles dans le tableau de bord. |

<figure><img src="../../../.gitbook/assets/prior-u016-fr.png" alt="Options avancées d'exportation SFTP"><figcaption><p>Options avancées d'exportation SFTP.</p></figcaption></figure>

### Infor Export to SFTP

<figure><img src="../../../.gitbook/assets/prior-u017-fr.png" alt="Configuration Infor Export to SFTP"><figcaption><p>Configuration Infor Export to SFTP</p></figcaption></figure>

| Champ | Description |
| --- | --- |
| **Fichier de mappage IDM** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. Voir le [guide de mappage IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Fichier de mappage BOD** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. Voir le [guide de mappage BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Dossier** | Chemin sur le serveur dans lequel les documents sont téléversés (par exemple `/incoming/invoices/`). Le dossier doit exister et être accessible en écriture. |

### SMB

<figure><img src="../../../.gitbook/assets/prior-u018-fr.png" alt="Configuration d'exportation SMB"><figcaption><p>Configuration d'exportation SMB</p></figcaption></figure>

| Champ | Description |
| --- | --- |
| **Nom d'utilisateur** | Nom d'utilisateur du partage SMB. |
| **Mot de passe** | Mot de passe pour l'authentification SMB. |
| **URL du serveur** | Adresse du serveur SMB. |
| **Port** | Port du partage SMB. |
| **Dossier** | Chemin du dossier dans le partage où les documents sont enregistrés (par exemple `/incoming/invoices/`). Le dossier doit exister et être accessible en écriture. |
| **Fichier de mappage JPL (facultatif)** | Transforme les données exportées avant leur écriture dans le partage. Utilisez-le uniquement si les données doivent correspondre à un formatage externe ou aux attentes d'un système. Laissez-le vide si aucune transformation n'est nécessaire. |

### Infor IDM

<figure><img src="../../../.gitbook/assets/prior-u019-fr.png" alt="Configuration d'exportation Infor IDM"><figcaption><p>Configuration d'exportation Infor IDM</p></figcaption></figure>

| Champ | Description |
| --- | --- |
| **Fichier de mappage ION** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. |
| **Fichier de mappage IDM** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. Voir le [guide de mappage IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Commutateur Cloud / On-Prem** | Cloud : à sélectionner pour Infor CloudSuite. On-Prem : à sélectionner si Infor est hébergé par vos soins. |

### Infor ION

<figure><img src="../../../.gitbook/assets/prior-u020-fr.png" alt="Configuration d'exportation Infor ION"><figcaption><p>Configuration d'exportation Infor ION</p></figcaption></figure>

| Champ | Description |
| --- | --- |
| **Fichier de mappage ION** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. |
| **Fichier de mappage BOD** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. Voir le [guide de mappage BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Commutateur Cloud / On-Prem** | Cloud : à sélectionner pour Infor CloudSuite. On-Prem : à sélectionner si Infor est hébergé par vos soins. |

### Infor IDM + ION BOD

<figure><img src="../../../.gitbook/assets/prior-u021-fr.png" alt="Configuration d'exportation Infor IDM + ION BOD"><figcaption><p>Configuration d'exportation Infor IDM + ION BOD</p></figcaption></figure>

| Champ | Description |
| --- | --- |
| **Fichier de mappage ION** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. |
| **Fichier de mappage IDM** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. Voir le [guide de mappage IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Fichier de mappage BOD** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. Voir le [guide de mappage BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Commutateur Cloud / On-Prem** | Cloud : à sélectionner pour Infor CloudSuite. On-Prem : à sélectionner si Infor est hébergé par vos soins. |

### Infor IDM + LN (CloudSuite)

<figure><img src="../../../.gitbook/assets/prior-u022-fr.png" alt="Configuration d'exportation Infor IDM + LN"><figcaption><p>Configuration d'exportation Infor IDM + LN</p></figcaption></figure>

| Champ | Description |
| --- | --- |
| **Fichier de mappage ION** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. |
| **Fichier de mappage IDM** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. Voir le [guide de mappage IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Fichier de mappage LN** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. Voir l'[exemple de mappage LN](../../../infor-integration-and-configuration/exporting-to-infor/ln/example-export-ln/). |

### Infor IDM + M3 (CloudSuite)

<figure><img src="../../../.gitbook/assets/prior-u023-fr.png" alt="Configuration d'exportation Infor IDM + M3"><figcaption><p>Configuration d'exportation Infor IDM + M3</p></figcaption></figure>

| Champ | Description |
| --- | --- |
| **Fichier de mappage ION** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. |
| **Fichier de mappage IDM** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. Voir le [guide de mappage IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Fichier de mappage M3** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. Voir l'[exemple de mappage M3](../../../infor-integration-and-configuration/exporting-to-infor/m3/example-export-m3.md). |

### Infor IDM + M3 (toml) (CloudSuite)

[Exporter vers M3 avec un mapping TOML](../../../infor-integration-and-configuration/exporting-to-infor/m3/toml-mapping.md)

<figure><img src="../../../.gitbook/assets/prior-u024-fr.png" alt="Configuration d'exportation Infor IDM + M3 avec TOML"><figcaption><p>Configuration d'exportation Infor IDM + M3 avec TOML</p></figcaption></figure>

| Champ | Description |
| --- | --- |
| **Fichier de mappage ION** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. |
| **Fichier de mappage IDM** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers. Voir le [guide de mappage IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Fichier de mappage M3 toml** | Sélectionnez un fichier de mappage dans le gestionnaire de fichiers, ou utilisez l'option **Select TOML** pour employer un fichier TOML créé avec le gestionnaire de règles. Voir le [guide du gestionnaire de règles](rule-manager/README.md). |

## Tutoriel vidéo : configurer et tester un export ERP

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/fr.mp4" %}
Configurer et tester un export ERP
{% endembed %}

[Voir avec sous-titres et chapitres](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/fr.html)

La vidéo utilise une configuration de test dédiée avec des factures synthétiques et un récepteur de test qui n'effectue aucune comptabilisation dans un ERP de production. Certains libellés natifs peuvent rester dans une autre langue ; les identifiants techniques des champs sont conservés.

### Étapes présentées dans la vidéo

1. Dans la configuration d'exportation, vérifiez le type de document, l'organisation et le type d'exportation. L'exemple utilise un export API générique dans le cloud. Les identifiants (JSON) et le mappage de champs TOML sont des fichiers séparés.
2. Importez le fichier de mappage TOML corrigé et enregistrez la configuration. Rouvrez-la pour confirmer que la modification est enregistrée.
3. Revenez à la facture dont l'exportation a échoué et redémarrez l'exportation une seule fois. Attendez la fin du traitement ; l'acceptation de la demande ne prouve pas à elle seule que la transmission a réussi.
4. Vérifiez que DocBits affiche la facture comme terminée et que l'accusé de réception du récepteur correspond à la facture (numéro de facture, fournisseur, montant, devise).

<figure><img src="../../../.gitbook/assets/admin-configuration-fr-recovery-export-v1.png" alt="Configuration d'export limitée au type de document de formation"><figcaption><p>Configuration d'export limitée au type de document de formation.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/admin-receipt-fr-recovery-export-v1.png" alt="Accusé de réception chez le récepteur de test ; aucune comptabilisation dans l'ERP"><figcaption><p>Accusé de réception chez le récepteur de test. Un accusé de réception confirme la transmission, pas une comptabilisation dans l'ERP.</p></figcaption></figure>

{% hint style="info" %}
Dans la vidéo, le numéro de facture envoyé au récepteur provient du champ DocBits `invoice_id`. Le test porte uniquement sur les données d'en-tête. Les lignes de facture et les comptabilisations dans l'ERP demandent des contrôles métier distincts pour chaque projet. Dans les projets réels, le système cible, les permissions et la sous-organisation doivent correspondre au processus prévu.
{% endhint %}

## Factures pour Infor LN et CSD

Consultez les guides [Infor LN](../../../infor-integration-and-configuration/exporting-to-infor/ln/README.md), [Infor CSD](../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md) et la [liste de contrôle](../../../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md). Utilisez l’interface et le mapping convenus pour l’ERP destinataire.
