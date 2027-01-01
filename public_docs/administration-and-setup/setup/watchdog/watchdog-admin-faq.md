# FAQ administrateur et dépannage de WatchDog

**Problèmes de méthode, d’installation et de connexion**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-troubleshooting-part1/v1/fr.mp4" %}

**Problèmes de configuration et d’importation**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-troubleshooting-part2/v1/fr.mp4" %}

**Problèmes d’exportation et de mise à jour, et où chercher**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-troubleshooting-part3/v1/fr.mp4" %}

**Script de nettoyage du runner de build et récapitulatif**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-troubleshooting-part4/v1/fr.mp4" %}

<figure><img src="../../../.gitbook/assets/watchdog-diagnosis-1164-fr.svg" alt="Où l’exportation s’est-elle arrêtée ?"><figcaption><p>Avant de relancer une exportation, vérifiez les journaux et le dossier de destination pour éviter un doublon.</p></figcaption></figure>

Cette documentation aide les administrateurs à comprendre les messages d'erreur de WatchDog et à résoudre les problèmes.

Ouvrez **Paramètres** et recherchez **WatchDog**. Si un fichier manque, vérifiez la dernière connexion du service, puis recherchez le document dans les journaux. Avant de le renvoyer, vérifiez si le destinataire l’a déjà reçu.

---

## 1. Zones de l’interface

### 1.1 Général

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-fr.png" alt="Section Télécharger WatchDog et bouton Télécharger maintenant"><figcaption><p>La capture provient d’un environnement de test. Utilisez le téléchargement proposé dans l’environnement DocBits de votre organisation.</p></figcaption></figure>

* Sélectionnez **Télécharger maintenant** pour obtenir le programme.
* Suivez le [guide d’installation](watchdog-installation.md) avec la clé API de votre organisation. Gardez cette clé confidentielle.
* Choisissez la fréquence des mises à jour automatiques.

### 1.2 Configurations

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-fr.png" alt="Onglet Configurations et boutons de création des règles d’importation et d’exportation"><figcaption><p>Vérifiez le type de document, la sous-organisation et le statut de la règle.</p></figcaption></figure>

* Sélectionnez **Nouvelle configuration d’importation** pour définir les dossiers surveillés et les types de documents.
* Choisissez **Nouvelle configuration d’exportation** pour définir le mode de transfert et la destination.
* Pour réutiliser les règles, copiez-les entre sous-organisations ou exportez-les et importez-les au format JSON. Consultez le [guide de configuration](watchdog-v2-configuration.md).

> **Important :** les configurations d’exportation **exigent désormais un type de document** (`doc_type`). Les configurations sans type de document valide sont rejetées.

Vérifiez que la règle est active et correspond à la sous-organisation du document.

### 1.3 État du service dans Général <a href="#id-1.3-statut" id="id-1.3-statut"></a>

<figure><img src="../../../.gitbook/assets/watchdog-online-1164-fr.png" alt="État du service WatchDog, dernière connexion, version actuelle et ressources disponibles"><figcaption><p>En ligne indique que le service communique avec DocBits. Pour vérifier le résultat d’une exportation, consultez les journaux.</p></figcaption></figure>

* Dans **Général**, comparez la **Dernière connexion** avec l’heure de l’incident.
* **Nouveaux champs :** `last_restart`, `version_first_seen`, `latest_version_checked_at`
* **Informations système :** chemin d’installation, mémoire vive disponible et espace disque libre

### 1.4 Journaux

<figure><img src="../../../.gitbook/assets/watchdog-logs-1164-fr.png" alt="Onglet Journaux avec le champ de recherche et les filtres de niveau et de période"><figcaption><p>Recherchez l’identifiant du document et comparez le début et le résultat de la même opération.</p></figcaption></figure>

Limitez la consultation avec **Niveau de journalisation**, **Période** et recherche de texte. Les événements peuvent inclure `FILE_IMPORT_STARTED`, `FILE_IMPORT_COMPLETED`, `FILE_IMPORT_FAILED`, `EXPORT_STARTED`, `EXPORT_COMPLETED`, `EXPORT_FAILED`, `FOLDER_VALIDATION_FAILED`, `CONFIG_LOADED`, `SERVICE_RESTART_INITIATED` et `SERVICE_RESTART_COMPLETED`.

### 1.5 Modèles XSLT

<figure><img src="../../../.gitbook/assets/watchdog-xslt-1164-fr.png" alt="Onglet Modèles XSLT et bouton Nouveau modèle"><figcaption><p>Cliquez sur Nouveau modèle, puis sur Créer un nouveau modèle pour ouvrir l’éditeur.</p></figcaption></figure>

**Nouveau modèle** ouvre le gestionnaire. Vous pouvez y préparer un éditeur vide et examiner **Valider par rapport à** et **Valider XSLT** avant de sauvegarder un modèle. La configuration d’exportation détermine son utilisation.

---

## 2. Messages d'erreur de validation des dossiers

| Erreur | Signification | Solution |
| :--- | :--- | :--- |
| `not_found` | Le dossier n'existe pas | Créer le dossier ou corriger le chemin |
| `no_read_access` | Aucune autorisation de lecture | Définir les autorisations pour le compte de service WatchDog |
| `no_write_access` | Aucune autorisation d'écriture | Accorder les droits d'écriture au compte de service |
| `not_configured` | Chemin du dossier non configuré | Saisir le chemin dans la configuration |

**Dossiers concernés :**

* **Dossier surveillé :** où WatchDog recherche les nouveaux fichiers
* **Dossier de destination après importation :** où les fichiers importés avec succès sont déplacés
* **Dossier d’exportation :** où WatchDog enregistre le fichier XML et, si vous avez activé cette option, le PDF

---

## 3. Messages d'erreur d'importation

| Erreur | Signification | Solution |
| :--- | :--- | :--- |
| `file_not_found` | Le fichier a été supprimé avant l'importation | Fournir de nouveau le fichier |
| `invalid_file_type` | Seuls les fichiers PDF sont pris en charge | Retirer les autres types de fichiers |
| `api_not_accessible` | L'API DocBits est inaccessible | Vérifier le réseau/pare-feu, contrôler l'URL de l'API |
| `api_check_failed` | Échec du contrôle d'état de l'API | Vérifier la clé API et la connexion |
| `upload_failed` | Échec du téléversement vers l'API | Vérifier la clé API, le réseau et l'état du serveur |

---

## 4. Messages d'erreur d'exportation

| Erreur | Signification | Solution |
| :--- | :--- | :--- |
| `transformation_error` | Échec de la transformation XSLT | Vérifier le modèle XSLT, valider la structure XML |
| `folder_error` | Dossier d'exportation inaccessible | Créer le dossier, vérifier les autorisations |
| `file_write_error` | Le fichier n'a pas pu être écrit | Vérifier l'espace disque, les autorisations et les verrous de fichiers |
| `permission_denied` | Aucune autorisation d'écriture | Définir les autorisations du compte de service |
| `creation_failed` | Le dossier n'a pas pu être créé | Vérifier les autorisations du dossier parent |
| `no_config_match` | Aucune configuration d'exportation correspondante | Créer une configuration d'exportation avec le bon type de document |

> **Remarque :** les configurations d'exportation exigent un `doc_type`. Si vous voyez `no_config_match`, vérifiez qu'une configuration d'exportation active existe pour le type du document.

---

## 5. Configuration désactivée — motifs

Lorsqu'une configuration est désactivée, l'un de ces motifs apparaît :

| Motif de désactivation | Signification |
| :--- | :--- |
| `Watch folder: not_found` | Le dossier d'importation n'existe pas |
| `Watch folder: no_read_access` | Le dossier d'importation n'est pas lisible |
| `Export folder: not_found` | Le dossier d'exportation n'existe pas |
| `Export folder: no_write_access` | Le dossier d'exportation n'est pas accessible en écriture |
| `Success folder: not_found` | Le dossier de succès n'existe pas |
| `Success folder: no_write_access` | Le dossier de succès n'est pas accessible en écriture |

**Réactivation automatique :** WatchDog vérifie régulièrement les dossiers (toutes les 60 secondes). Dès qu'un dossier redevient accessible, la configuration est réactivée automatiquement. Après correction des chemins ou des autorisations, confirmez dans les journaux que la configuration reprend son activité.

---

## 6. Dossier d'erreurs (`_error`)

Les fichiers en échec sont déplacés dans le dossier `_error` :

**Emplacement :** `{import_folder}/_error/{error_type}/`

**Format de fichier :** `{original_name}_{YYYYMMDD_HHMMSS}.pdf`

**Fichier annexe :** chaque fichier en échec s'accompagne d'un fichier `.error` contenant :

```
Error Type: transformation_error
Error Message: XSLT template not found
Timestamp: 2026-03-26 08:30:15
Original File: invoice_001.pdf
Original Path: C:\WatchDog\Import\invoice_001.pdf
```

---

## 7. Heartbeat et état de la connexion

WatchDog communique son état à DocBits par un heartbeat envoyé environ toutes les 10 secondes. Les informations transmises peuvent comprendre :

| Données envoyées | Description |
| :--- | :--- |
| Horodatage | Heure actuelle |
| Version | Version de WatchDog installée |
| Dernier redémarrage | Heure du dernier redémarrage du service |
| Mises à jour automatiques | Indique si la mise à jour automatique est active |
| Dernière version | Version disponible la plus récente |
| Chemin d’installation | Emplacement d'installation de WatchDog |
| Mémoire et espace disque disponibles | Ressources système disponibles |

### État de la connexion

| État | Signification |
| :--- | :--- |
| ✅ **En ligne** | WatchDog est connecté et actif |
| ⚠️ **Hors ligne** | Aucun heartbeat depuis plus de 30 secondes : examinez sa date et les journaux |
| ❌ **Non installé** | WatchDog ne s'est jamais connecté |

**Erreurs de heartbeat :**

* `Heartbeat failed - invalid API key` → la clé API n'est pas valide
* `Heartbeat failed: 401` → échec de l'authentification
* `Heartbeat failed: 5xx` → problème côté serveur

---

## 8. Problèmes courants et solutions

### Problème : WatchDog n'importe pas les fichiers

1. Vérifiez que le service est en cours d'exécution : `services.msc` → WatchDog
2. Consultez les journaux : **Paramètres → WatchDog → Journaux**
3. Vérifiez les autorisations des dossiers pour le compte de service WatchDog
4. Testez la connexion à l'API : `WatchDog.exe debug` dans CMD
5. Vérifiez que le type de fichier est PDF

### Problème : l'exportation ne fonctionne pas

1. Une configuration d'exportation avec le bon type de document existe-t-elle ?
2. Le type de document correspond-il entre le document et la configuration ?
3. Un modèle XSLT est-il associé (pour l'exportation vers un dossier) ?
4. Le dossier d'exportation est-il accessible en écriture pour le compte de service ?
5. Pour les exportations Infor : les identifiants ION sont-ils correctement configurés ?

### Problème : la configuration est désactivée

1. Le chemin du dossier existe-t-il ?
2. Les autorisations sont-elles définies pour `NT AUTHORITY\LOCAL SERVICE` ou le compte de service ?
3. Le lecteur réseau est-il accessible ? (vérifiez les chemins UNC)
4. WatchDog réactive automatiquement la configuration dès que les dossiers redeviennent disponibles ; confirmez la reprise dans les journaux

### Problème : la transformation XSLT échoue

1. Le modèle XSLT est-il valide ? Dans **Modèles XSLT**, ouvrez le modèle associé à l’exportation et cliquez sur **Valider XSLT**.
2. Le modèle correspond-il au type de document ?
3. Vérifiez la structure XML du document
4. L'exportation vers un dossier V3 utilise une transformation côté serveur — vérifiez la connectivité à l'API

### Problème : l'exportation via REST API échoue

1. Les identifiants ION OAuth sont-ils configurés dans la configuration d'exportation ?
2. Le point de terminaison de l'API cible est-il accessible depuis le serveur WatchDog ?
3. Vérifiez que le format de la charge utile correspond aux attentes de l'API cible
4. Examinez la configuration de la chaîne de requêtes pour détecter d'éventuelles erreurs JSONPath

---

## 9. Commandes en ligne de commande

**Points d’accès de l’API et communication de WatchDog**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-technical-reference-part1/v1/fr.mp4" %}

**Champs de configuration et valeurs de temporisation**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-technical-reference-part2/v1/fr.mp4" %}

**Versions, historique et conclusion de la série**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-technical-reference-part3/v1/fr.mp4" %}

```bash
# Configurer la connexion à l’API
WatchDog.exe -api YOUR_API_KEY

# Installer le service
WatchDog.exe install

# Démarrer le service
WatchDog.exe start

# Arrêter le service
WatchDog.exe stop

# Activer le mode de débogage dans la console
WatchDog.exe debug

# Désinstaller le service
WatchDog.exe remove

# Afficher la version
WatchDog.exe --version

# Lister les dossiers surveillés
WatchDog.exe --list-folders

# Ajouter ou retirer un dossier surveillé
WatchDog.exe --add-folder "C:\Import\Invoices"
WatchDog.exe --remove-folder "C:\Import\Invoices"

# Vérifier l’état du service Windows
sc query WatchDog
```

---

## 10. Fichiers journaux

**Emplacement :** `C:\WatchDog\logs\{module}\`

**Format des journaux :**
```
INFO  - 2026-03-26 10:00:00 - module_name - Message - function=func_name - line=42
```

**Niveau de journalisation :** DEBUG, INFO, WARNING, ERROR

**Journaux distants :** WatchDog envoie également ses journaux à DocBits (consultables dans **Journaux**) et, en option, au service de journalisation cloud Logtail.

**Guides associés** · [WatchDog](README.md)
