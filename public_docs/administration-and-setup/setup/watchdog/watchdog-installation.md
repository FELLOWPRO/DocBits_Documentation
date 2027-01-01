# Installation de WatchDog

**Avant de commencer : prérequis et dossiers**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part1/v1/fr.mp4" %}

**Télécharger, relier et installer le service**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part2/v1/fr.mp4" %}

**Démarrer, vérifier, arrêter et supprimer**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part3/v1/fr.mp4" %}

**Options de ligne de commande et authentification**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-installation-setup-part4/v1/fr.mp4" %}

<figure><img src="../../../.gitbook/assets/watchdog-setup-1164-fr.svg" alt="Installer WatchDog sous Windows"><figcaption><p>Étapes pour installer le service et vérifier la connexion à DocBits.</p></figcaption></figure>

> **Recommandé :** utilisez la configuration moderne décrite ci-dessous. Les configurations WatchDog sont désormais créées directement dans l’application DocBits — aucun fichier de configuration local n’est nécessaire.

## Prérequis

Préparez un système Windows compatible avec le paquet installé (Windows Server ou Windows 10/11), les droits administrateur et les autorisations de la future identité de service. Vérifiez la connectivité à l’API de DocBits et une clé API autorisée pour la bonne organisation et le bon environnement. Les dépendances d’exécution dépendent du paquet de votre version.

## Étapes d’installation

### 1. Préparer les dossiers

Choisissez les dossiers et leurs autorisations. Les noms ci-dessous sont des exemples ; ils doivent correspondre aux chemins configurés dans votre installation.

```
C:\WatchDog\              ← WatchDog executable
C:\WatchDog\Import\       ← Watch folder for incoming documents
C:\WatchDog\Processed\    ← Success folder for processed documents
C:\WatchDog\Export\        ← Export folder for exported files
```

> **Remarque :** il est recommandé d’utiliser des chemins locaux. Les chemins réseau UNC sont pris en charge, mais peuvent nécessiter un Polling Observer pour une détection fiable des fichiers.

Les chemins réseau UNC, comme `\\server\share`, nécessitent l’accès de la véritable identité de service. Une unité accessible à votre utilisateur ne prouve pas que le service peut la lire ou y écrire.

### 2. Télécharger WatchDog

Dans **Paramètres → WatchDog → Général → Télécharger maintenant**, téléchargez `WatchDog.exe` adapté à l’environnement et placez le fichier `WatchDog.exe` téléchargé dans `C:\WatchDog\`.

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-fr.png" alt="Section Télécharger WatchDog et bouton Télécharger maintenant"><figcaption><p>La capture provient d’un environnement de test. Utilisez le téléchargement proposé dans l’environnement DocBits de votre organisation.</p></figcaption></figure>

### 3. Configurer la connexion à l’API

Ouvrez un terminal administrateur et remplacez le marqueur par une clé autorisée :

```powershell
cd C:\WatchDog
WatchDog.exe -api YOUR_API_KEY
```

Le résultat dépend de la clé, de l’environnement et de la connectivité. Ne partagez pas les commandes contenant des secrets.

### 4. Installer le service

```powershell
WatchDog.exe install
```

### 5. Démarrer le service

```powershell
WatchDog.exe start
```

### 6. Définir les importations et exportations

Ouvrez **Paramètres → WatchDog → Configurations**.

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-fr.png" alt="Onglet Configurations et boutons de création des règles d’importation et d’exportation"><figcaption><p>Vérifiez le type de document, la sous-organisation et le statut de la règle.</p></figcaption></figure>

* Dans **Nouvelle configuration d’importation**, choisissez les dossiers à surveiller et les types de documents.
* Dans **Nouvelle configuration d’exportation**, choisissez le type de document, la méthode et la destination.

> **Important :** les configurations d’exportation exigent un **type de document**. Toutes les configurations sont gérées de manière centralisée dans DocBits, et non dans des fichiers de configuration locaux.

### 7. Configurer le démarrage automatique

1. Ouvrez **Services** (`Win + R` → `services.msc`)
2. Recherchez **WatchDog** dans la liste des services
3. Double-cliquez pour ouvrir les propriétés
4. Définissez **Type de démarrage** sur **Automatique (début différé)**
5. Cliquez sur **OK**

## Vérifier l’installation

Après l’installation, vérifiez l’état de WatchDog dans DocBits :

**Paramètres → WatchDog → Général**

<figure><img src="../../../.gitbook/assets/watchdog-online-1164-fr.png" alt="État du service WatchDog, dernière connexion, version actuelle et ressources disponibles"><figcaption><p>En ligne indique que le service communique avec DocBits. Pour vérifier le résultat d’une exportation, consultez les journaux.</p></figcaption></figure>

Quand **En ligne** s’affiche, vérifiez la version et l’heure de la dernière connexion. Suivez le [guide de configuration](watchdog-v2-configuration.md) et importez un document de test. En cas d’erreur, consultez la [FAQ de WatchDog](watchdog-admin-faq.md).

## Référence des commandes

| Commande | Description |
| :--- | :--- |
| `WatchDog.exe -api KEY` | Configurer la clé API |
| `WatchDog.exe install` | Installer en tant que service Windows |
| `WatchDog.exe start` | Démarrer le service |
| `WatchDog.exe stop` | Arrêter le service |
| `WatchDog.exe debug` | Exécuter en mode console (pour le dépannage) |
| `WatchDog.exe remove` | Désinstaller le service |
| `WatchDog.exe --version` | Afficher la version actuelle |
| `WatchDog.exe --list-folders` | Lister les dossiers surveillés configurés |
| `WatchDog.exe --add-folder PATH` | Ajouter un dossier surveillé |
| `WatchDog.exe --remove-folder PATH` | Supprimer un dossier surveillé |

---



## Ancienne configuration V1

Le fichier local `watchdog-config.json` appartient aux anciennes configurations V1. Il n’est pas un fichier à télécharger obligatoirement pour la configuration moderne par API illustrée ici. Si vous maintenez une installation ancienne, identifiez sa version et son mode de configuration avant une migration. Les anciennes captures ne décrivent pas les formulaires actuels.

<details>
<summary>Configuration V1 (cliquer pour développer)</summary>

Les quatre captures suivantes montrent l’ancienne interface en anglais. Pour une installation actuelle, suivez la procédure ci-dessus.

### Configurer WatchDog dans DocBits (V1)

1. **Accéder aux paramètres WatchDog**
   * Accédez à **Paramètres → Système et administration → WatchDog**
2. **Paramètres des dossiers**
   * Définissez les chemins : `C:/WatchDog/Read` et `C:/WatchDog/Processed`

   <figure><img src="../../../.gitbook/assets/watchdog_folder_settings.png" alt="V1 · Dossiers d’entrée et de destination"><figcaption><p>Dossiers d’entrée et de destination (image d’archive de la version 1 en anglais).</p></figcaption></figure>

3. **Paramètres généraux**
   * Sélectionnez les types de document, configurez la destination d’exportation

   <figure><img src="../../../.gitbook/assets/watchdog_general_settings_doctypes.png" alt="V1 · Types de documents et destination"><figcaption><p>Types de documents et destination (image d’archive de la version 1 en anglais).</p></figcaption></figure>

4. **Configurations d’exportation**
   * Affiche les exportations configurées pour le traitement on-premise

   <figure><img src="../../../.gitbook/assets/watchdog_export_configurations_list.png" alt="V1 · Liste des configurations d’exportation"><figcaption><p>Liste des configurations d’exportation (image d’archive de la version 1 en anglais).</p></figcaption></figure>

5. **Télécharger la configuration**
   * Téléchargez le fichier de configuration et placez-le dans `C:\WatchDog\`

   <figure><img src="../../../.gitbook/assets/watchdog_download_configuration.png" alt="V1 · Téléchargement de la configuration"><figcaption><p>Téléchargement de la configuration (image d’archive de la version 1 en anglais).</p></figcaption></figure>

</details>

**Guides associés** · [WatchDog](README.md)
