# WatchDog

**1. Ce qu’est WatchDog et où il s’exécute**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part1/v1/fr.mp4" %}

**2. Comment il fonctionne et en quoi il diffère du cloud**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part2/v1/fr.mp4" %}

**3. Le parcours d’un document dans le système**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part3/v1/fr.mp4" %}

<figure><img src="../../../.gitbook/assets/watchdog-overview-fr.svg" alt="WatchDog : surveillance des dossiers, traitement dans DocBits et destinations d’export."><figcaption><p>WatchDog : surveillance des dossiers, traitement dans DocBits et destinations d’export.</p></figcaption></figure>

**WatchDog** est un service on-premise basé sur Windows qui surveille des dossiers locaux pour détecter les documents entrants, les transmet au DocBits Cloud pour traitement et exporte les documents traités vers des dossiers locaux ou des systèmes ERP.

## Fonctionnalités clés

* **Surveillance automatique des dossiers** — surveille les chemins locaux et les chemins réseau UNC pour détecter les nouveaux PDF
* **Prise en charge de plusieurs configurations** — plusieurs configurations d’importation et d’exportation par instance
* **6 méthodes d’exportation** — dossier local, Infor IDM, Infor BOD, ION API, GLS840MI, REST API
* **Mise à jour automatique** — mises à jour automatiques de version avec retour arrière en cas d’échec
* **Gestion à distance** — redémarrer, mettre à jour et configurer via l’interface DocBits

## Démarrage rapide

### 1. Télécharger WatchDog

Téléchargez `WatchDog.exe` depuis **Paramètres → WatchDog → Général → Télécharger maintenant** dans l’application DocBits.

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-fr.png" alt="Section Télécharger WatchDog et bouton Télécharger maintenant"><figcaption><p>La capture provient d’un environnement de test. Utilisez le téléchargement proposé dans l’environnement DocBits de votre organisation.</p></figcaption></figure>

### 2. Configurer la clé API <a href="#id-2.-configurer-via-api-key" id="id-2.-configurer-via-api-key"></a>

Ouvrez une **invite de commandes** en tant qu’administrateur. Remplacez `YOUR_API_KEY` par la clé API de votre organisation et exécutez la commande suivante.

```powershell
WatchDog.exe -api YOUR_API_KEY
```

> La clé API se trouve dans l’onglet **Général** de WatchDog. Elle relie le service à votre organisation DocBits. Gardez-la confidentielle.

### 3. Installer le service Windows <a href="#id-3.-installer-en-tant-que-windows-service" id="id-3.-installer-en-tant-que-windows-service"></a>

```powershell
WatchDog.exe install
WatchDog.exe start
```

### 4. Créer les configurations dans DocBits

Ouvrez **Paramètres → WatchDog → Configurations**.

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-fr.png" alt="Onglet Configurations et boutons de création des règles d’importation et d’exportation"><figcaption><p>Vérifiez le type de document, la sous-organisation et le statut de la règle.</p></figcaption></figure>

* Sélectionnez **Nouvelle configuration d’importation** pour définir les dossiers surveillés et les types de documents.
* Sélectionnez **Nouvelle configuration d’exportation** pour choisir la destination, la méthode et, si nécessaire, le modèle XSLT.

> **Important :** les configurations d’exportation exigent un **type de document** (`doc_type`). Les configurations sans type de document seront rejetées.

### 5. Démarrage automatique (facultatif)

Pour démarrer WatchDog automatiquement au démarrage :

1. Ouvrez **Services** (`Win + R` → `services.msc`)
2. Recherchez **WatchDog** dans la liste
3. Définissez **Type de démarrage** sur **Automatique (début différé)**

<figure><img src="../../../.gitbook/assets/watchdog-route-1164-fr.svg" alt="Le fichier est-il déjà arrivé ?"><figcaption><p>Avant de renvoyer le fichier, vérifiez le résultat du premier envoi à l’aide de l’identifiant du document.</p></figcaption></figure>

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
