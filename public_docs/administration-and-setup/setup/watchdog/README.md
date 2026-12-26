# WatchDog

**1. Ce qu’est WatchDog et où il s’exécute**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part1/v1/fr.mp4" %}

**2. Comment il fonctionne et en quoi il diffère du cloud**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part2/v1/fr.mp4" %}

**3. Le parcours d’un document dans le système**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part3/v1/fr.mp4" %}

<figure><img src="../../../.gitbook/assets/watchdog-overview-fr.svg" alt="WatchDog : surveillance des dossiers, traitement dans DocBits et destinations d’export."><figcaption><p>WatchDog : surveillance des dossiers, traitement dans DocBits et destinations d’export.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/watchdog-infographic-en.png" alt="Infographie WatchDog"><figcaption></figcaption></figure>

**WatchDog** est un service on-premise basé sur Windows qui surveille des dossiers locaux pour détecter les documents entrants, les transmet au DocBits Cloud pour traitement et exporte les documents traités vers des dossiers locaux ou des systèmes ERP.

## Fonctionnalités clés

* **Surveillance automatique des dossiers** — surveille les chemins locaux et les chemins réseau UNC pour détecter les nouveaux PDF
* **Prise en charge de plusieurs configurations** — plusieurs configurations d’importation et d’exportation par instance
* **6 méthodes d’exportation** — Local Folder, Infor IDM, Infor BOD, ION API, GLS840MI, REST API
* **Mise à jour automatique** — mises à jour automatiques de version avec retour arrière en cas d’échec
* **Gestion à distance** — redémarrer, mettre à jour et configurer via l’interface DocBits

## Démarrage rapide

<figure><img src="../../../.gitbook/assets/site-complete-watchdog-general-safe-fr.png" alt="Vue Général avec les quatre onglets actuels et l’état Hors ligne de l’environnement de test. La clé API, les commandes sensibles et le chemin d’installation sont masqués. Cette image ne prouve pas une installation ou une connexion réussie."><figcaption><p>Vue Général avec les quatre onglets actuels et l’état Hors ligne de l’environnement de test. La clé API, les commandes sensibles et le chemin d’installation sont masqués. Cette image ne prouve pas une installation ou une connexion réussie.</p></figcaption></figure>

### 1. Télécharger WatchDog

Téléchargez `WatchDog.exe` depuis **Settings → System & Administration → Watchdog → General Tab** dans l’application DocBits.

### 2. Configurer via API Key

Ouvrez une **Command Prompt as Administrator** et exécutez :

```powershell
WatchDog.exe -api YOUR_API_KEY
```

> **Remarque :** l’API Key est disponible dans vos Settings DocBits, sous l’onglet General de WatchDog. Cela connecte WatchDog à votre organisation DocBits.

### 3. Installer en tant que Windows Service

```powershell
WatchDog.exe install
WatchDog.exe start
```

### 4. Créer les configurations dans DocBits

Toutes les configurations d’importation et d’exportation sont créées directement dans l’**application DocBits** :

**Settings → System & Administration → Watchdog → Configurations Tab**

* **Import Configurations** — définissent les dossiers surveillés et les types de documents
* **Export Configurations** — définissent les destinations d’exportation, les modèles XSLT et les méthodes d’exportation

> **Important :** les configurations d’exportation exigent un **document type** (`doc_type`). Les configurations sans type de document seront rejetées.

### 5. Démarrage automatique (facultatif)

Pour démarrer WatchDog automatiquement au démarrage :

1. Ouvrez **Services** (`Win + R` → `services.msc`)
2. Recherchez **WatchDog** dans la liste
3. Définissez **Startup Type** sur **Automatic (Delayed Start)**

## Référence des commandes

| Commande | Description |
| :--- | :--- |
| `WatchDog.exe -api KEY` | Configure la clé d'API et se connecte à DocBits |
| `WatchDog.exe install` | Installe en tant que service Windows |
| `WatchDog.exe start` | Démarre le service |
| `WatchDog.exe stop` | Arrête le service |
| `WatchDog.exe debug` | Exécute en mode console pour le dépannage |
| `WatchDog.exe --version` | Affiche la version actuelle |
| `WatchDog.exe --list-folders` | Liste les dossiers surveillés configurés |
| `WatchDog.exe remove` | Désinstalle le service |

## Ressources complémentaires

* [Installation de WatchDog](watchdog-installation.md)
* [Configuration de WatchDog](watchdog-v2-configuration.md)
* [FAQ administrateur et dépannage](watchdog-admin-faq.md)
