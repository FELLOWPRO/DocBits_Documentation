# Configuration de WatchDog

**Ancienne configuration V2 et configuration V3 actuelle**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part1/v1/fr.mp4" %}

**Importer un fichier V2 et créer une configuration d’importation**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part2/v1/fr.mp4" %}

**Mappage BOD, chevauchements et paramètres d’exportation**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part3/v1/fr.mp4" %}

**Comment WatchDog récupère et recharge la configuration**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part4/v1/fr.mp4" %}

Dans **Paramètres**, recherchez **WatchDog**. Pour vérifier la connexion, ouvrez **Général**. Pour choisir les dossiers à surveiller et les destinations des fichiers, ouvrez **Configurations**.

<figure><img src="../../../.gitbook/assets/watchdog-tabs-1164-fr.svg" alt="Les quatre onglets de WatchDog"><figcaption><p>Les quatre onglets de WatchDog dans DocBits.</p></figcaption></figure>

## 1. Général : service, téléchargement et connexion

**L’idée, l’onglet Général et les commandes**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part1/v1/fr.mp4" %}

**Redémarrage, mise à jour et acheminement des commandes**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part2/v1/fr.mp4" %}

**Règles de sécurité, fichiers de redémarrage et piste d’audit**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part3/v1/fr.mp4" %}

**D’où viennent les mises à jour et le canal de publication**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part1/v1/fr.mp4" %}

**Mises à jour automatiques et manuelles, pas à pas**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part2/v1/fr.mp4" %}

**Contrôle de santé, retour arrière et après la mise à jour**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part3/v1/fr.mp4" %}

Consultez **Dernière connexion** et **Version actuelle** pour vérifier quand le service a communiqué avec DocBits et quelle version est installée. La version proposée au téléchargement peut être plus récente.

<figure><img src="../../../.gitbook/assets/watchdog-online-1164-fr.png" alt="État du service WatchDog, dernière connexion, version actuelle et ressources disponibles"><figcaption><p>En ligne indique que le service communique avec DocBits. Pour vérifier le résultat d’une exportation, consultez les journaux.</p></figcaption></figure>

Pour une nouvelle installation, cliquez sur **Télécharger maintenant**, puis suivez le [guide d’installation](watchdog-installation.md).

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-fr.png" alt="Section Télécharger WatchDog et bouton Télécharger maintenant"><figcaption><p>La capture provient d’un environnement de test. Utilisez le téléchargement proposé dans l’environnement DocBits de votre organisation.</p></figcaption></figure>

Dans un terminal ouvert en tant qu’administrateur, remplacez `YOUR_API_KEY` par la clé API de votre organisation avant d’exécuter cette commande.

```powershell
WatchDog.exe -api YOUR_API_KEY
```

Ne publiez pas une clé ni une commande qui la contient. Examinez les options de programmation de mise à jour de votre version avant de choisir une fréquence.

## 2. Configurations : importations et exportations

Repérez la règle correspondant au type de document et à la sous-organisation. Vérifiez qu’elle est active. Les compteurs reflètent les configurations de votre organisation.

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-fr.png" alt="Onglet Configurations et boutons de création des règles d’importation et d’exportation"><figcaption><p>Vérifiez le type de document, la sous-organisation et le statut de la règle.</p></figcaption></figure>

### 2.1 Créer une configuration d’importation

**Configurer une importation et comment WatchDog détecte les fichiers**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part1/v1/fr.mp4" %}

**Fichiers complets, nouvelles tentatives et types de fichiers**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part2/v1/fr.mp4" %}

**Fichiers Infor BOD et destination des fichiers ensuite**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part3/v1/fr.mp4" %}

**Contrôles des dossiers et récapitulatif**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part4/v1/fr.mp4" %}

Sélectionnez **Nouvelle configuration d’importation**, puis l’option du même nom. Nommez la règle et précisez la sous-organisation et le type de document. Les valeurs **Toutes les sous-organisations** et **Tous les types de documents** étendent la portée de la règle. Vérifiez ce périmètre avant d’enregistrer.

<figure><img src="../../../.gitbook/assets/watchdog-import-1164-fr.png" alt="Nouvelle configuration d’importation avec les chemins du dossier de surveillance et du dossier de réussite" width="600"><figcaption><p>WatchDog lit les fichiers dans le dossier de surveillance. Si vous indiquez un dossier de réussite, il y déplace les fichiers après leur importation.</p></figcaption></figure>

Les chemins `C:\WatchDog\import` et `C:\WatchDog\success` sont des exemples. Vérifiez que le compte qui exécute le service peut lire le dossier surveillé et déplacer les fichiers dans le dossier de réussite. Pour associer un fichier BOD, utilisez **Ajouter une entrée** dans la section de correspondance BOD.

### 2.2 Créer une configuration d’exportation

**Bases de l’exportation : trouver le travail et associer les configurations**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part1/v1/fr.mp4" %}

**Exportations vers un dossier et vers Infor**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part2/v1/fr.mp4" %}

**Exportations GLS840MI et API REST**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part3/v1/fr.mp4" %}

**Statut d’exportation et récapitulatif**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part4/v1/fr.mp4" %}

Cliquez sur **Nouvelle configuration d’exportation**. Renseignez le titre, la sous-organisation et le **Type de document**. Pour écrire dans un dossier, sélectionnez WatchDog, affiché sous le nom **Chien de garde** dans le champ **Exporter** de cette version.

<figure><img src="../../../.gitbook/assets/watchdog-export-1164-fr.png" alt="Configuration d’exportation avec le chemin du fichier XML et l’option Exporter le PDF"><figcaption><p>Dans cette version, la valeur Chien de garde du champ Exporter désigne WatchDog. Saisissez le chemin dans Exportation XML. Pour recevoir également le PDF, activez Exporter le PDF.</p></figcaption></figure>

Le type de document (`doc_type`) est obligatoire. Indiquez le chemin de destination dans **Exportation XML** et choisissez un modèle XSLT si les données doivent être transformées. Pour inclure le PDF, activez **Exporter le PDF**.

Les exemples de méthodes comprennent le dossier local (`Folder`/`watcher`), Infor IDM, Infor BOD, ION API, GLS840MI et REST API. Ce sont des noms techniques ; leur disponibilité et les champs dépendent de la version et de la configuration. Infor BOD exige un message et un flux adaptés au système cible : sélectionner cette méthode ne convertit pas automatiquement tout document pour n’importe quel ERP. Pour REST, vérifiez le contrat et l’authentification de l’API concernée.

Le séparateur par code-barres et DocBits Operator se configurent séparément.

## 3. Journaux : diagnostic

**Heartbeat et carte de statut**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part1/v1/fr.mp4" %}

**Journaux locaux et ce qui est envoyé à DocBits**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part2/v1/fr.mp4" %}

**Détection des pannes, alertes et onglet Journaux**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part3/v1/fr.mp4" %}

Recherchez l’identifiant du document. Choisissez une **Période** couvrant l’incident et, si nécessaire, un **Niveau de journalisation**. Si aucun événement n’apparaît, élargissez la période.

<figure><img src="../../../.gitbook/assets/watchdog-logs-1164-fr.png" alt="Onglet Journaux avec le champ de recherche et les filtres de niveau et de période"><figcaption><p>Recherchez l’identifiant du document et comparez le début et le résultat de la même opération.</p></figcaption></figure>

Pour une importation, rapprochez `FILE_IMPORT_STARTED` de `FILE_IMPORT_COMPLETED` ou de `FILE_IMPORT_FAILED` pour le même identifiant. Pour une exportation, cherchez `EXPORT_STARTED`, puis `EXPORT_COMPLETED` ou `EXPORT_FAILED`.

Les événements `FOLDER_VALIDATION_FAILED`, `CONFIG_LOADED`, `SERVICE_RESTART_INITIATED` et `SERVICE_RESTART_COMPLETED` aident à diagnostiquer les problèmes de dossier, de configuration ou de redémarrage. Consultez la [FAQ de WatchDog](watchdog-admin-faq.md) pour interpréter les erreurs.

## 4. Modèles XSLT : gestion et édition

**Ce qu’est un modèle, création et validation**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part1/v1/fr.mp4" %}

**Analyse des champs, sécurité et entrée du modèle**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part2/v1/fr.mp4" %}

**Affecter des modèles, processus à l’exportation et API**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part3/v1/fr.mp4" %}

Dans **Modèles XSLT**, cliquez sur **Nouveau modèle**, puis sur **Créer un nouveau modèle**.

<figure><img src="../../../.gitbook/assets/watchdog-xslt-1164-fr.png" alt="Onglet Modèles XSLT et bouton Nouveau modèle"><figcaption><p>Cliquez sur Nouveau modèle, puis sur Créer un nouveau modèle pour ouvrir l’éditeur.</p></figcaption></figure>

Saisissez le **Nom du modèle** et le **Contenu XSLT**. Dans **Valider par rapport à**, sélectionnez le type de document. Cliquez sur **Valider XSLT** et vérifiez le résultat avec un exemple représentatif.

<figure><img src="../../../.gitbook/assets/watchdog-editor-1164-fr.png" alt="Éditeur XSLT avec le nom du modèle, le type de document et le contenu de la transformation"><figcaption><p>Dans Valider par rapport à, sélectionnez le type de document à utiliser pour la vérification. Cliquez ensuite sur Valider XSLT.</p></figcaption></figure>

Associez le modèle à la configuration d’exportation si la méthode le demande. Avant de modifier un modèle partagé, vérifiez quelles autres configurations l’utilisent. Faites un essai avec un document de test, puis vérifiez les journaux et la structure du fichier reçu.

**Guides associés** · [WatchDog](README.md)
