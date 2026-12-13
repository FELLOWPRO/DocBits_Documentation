# Infrastructure

La page **Infrastructure** donne aux administrateurs une vue en lecture seule de l'endroit où s'exécute chaque partie de la plateforme (EU ou US), du parcours d'un document dans DocBits et de la bonne santé du traitement. Rien ne se configure sur cette page ; les seules actions sont des liens vers les pages où vous modifiez quelque chose (**Activate**, **Edit**) et des boutons **Rafraîchir** ou **Retry**.

> **Accès :** Infrastructure est une page réservée aux administrateurs. Ouvrez **Paramètres → Organisation et accès → Infrastructure**.

La page comporte six onglets. **Flux de documents** s'ouvre par défaut. Chaque onglet peut être ouvert directement par un lien, de sorte que d'autres pages de paramètres peuvent vous envoyer au bon endroit.

| Onglet | Répond à |
|-----|---------|
| **Flux de documents** | Comment un document traverse-t-il DocBits, et quelles étapes facultatives sont actives pour votre organisation ? |
| **Chaînes d'importation** | Quels dossiers FTP et quelles boîtes e-mail alimentent votre organisation en documents ? |
| **Index de recherche** | L'index de recherche est-il actif, et combien de vos documents sont indexés ? |
| **Architecture** | Où s'exécute chaque composant, et les composants critiques sont-ils sains ? (Anciennement appelé **Topology**.) |
| **Traitement** | Les étapes du traitement des documents s'exécutent-elles, et le travail s'accumule-t-il ? |
| **Tâches planifiées** | Les tâches de fond récurrentes se déclenchent-elles comme prévu ? |

## Document flow

L'onglet **Flux de documents** montre un schéma statique du chemin que suit un document. Il n'est pas animé.

<figure><img src="../../.gitbook/assets/infrastructure-document-flow-20261207-fr.png" alt="Schéma du flux de documents de la boîte e-mail, du dossier FTP et du téléversement Web jusqu'à l'API, l'OCR, l'extraction, le PO Matching, l'Auto Accounting et l'export, avec la barre des stockages de données"><figcaption><p>L'onglet Flux de documents.</p></figcaption></figure>

* **Entrée :** **boîte de réception**, **Dossier FTP** et **Téléchargement W…** (Web upload). E-mail et FTP affichent un compteur tel que « 2 of 3 active », ou « not set up », ainsi qu'un badge de région ; un clic ouvre **Chaînes d'importation**. Web upload est toujours actif.
* **Étapes :** API, OCR, Extraction, PO Matching, Auto Accounting et Export.
* **Stockages de données :** une barre en dessous affiche **Database** et **File storage**.

PO Matching et Auto Accounting sont facultatifs. Chacun porte une pastille **Active** ou **Inactive**. Une étape inactive est grisée et propose un lien **Activate** : pour PO Matching, il mène à **Document Types**, pour Auto Accounting aux réglages du module **Order & Finance**.

## Import channels

L'onglet **Chaînes d'importation** liste les sources qui alimentent votre organisation. Utilisez le commutateur en haut pour afficher **FTP folder** ou **Email inbox**. Le bouton **Edit** ouvre les paramètres d'import, où vous les modifiez.

<figure><img src="../../.gitbook/assets/infrastructure-import-channels-20261207-fr.png" alt="Onglet Chaînes d'importation avec le commutateur Dossier FTP, la bannière de région et une source inactive"><figcaption><p>L'onglet Chaînes d'importation avec les dossiers FTP.</p></figcaption></figure>

* **FTP folder :** une bannière de région indique si la cible FTP s'exécute dans la région de votre organisation et nomme l'hôte cible. En dessous, chaque source affiche son type et l'URL du serveur, une pastille **Active** ou **Inactive**, le répertoire d'import, le répertoire d'archive, l'inclusion éventuelle des sous-dossiers et une région forcée si elle est définie. Les identifiants ne sont jamais affichés.
* **Email inbox :** chaque boîte aux lettres affiche son adresse, son protocole, son dossier, s'il s'agit d'une boîte partagée, et une pastille **Active** ou **Inactive**.

Si rien n'est configuré, l'onglet l'indique. Si le chargement échoue, utilisez **Retry**.

## Search index

L'onglet **Index de recherche** montre dans quelle mesure vos documents sont indexés pour la recherche.

* Si le module de recherche en texte intégral est désactivé, une bannière indique qu'il n'est pas actif et propose **Activate**, qui mène aux réglages du module **Dashboards & Analytics**.
* Sinon, l'onglet affiche le chemin de la base de données vers l'index de recherche avec des badges de région, et trois barres de couverture : **slim**, **text** et **vector**. Chaque barre compare les documents indexés aux documents de la base de données et affiche un pourcentage. La barre vector indique **off** lorsque la recherche vectorielle n'est pas activée pour votre organisation.
* Une remarque apparaît lorsque la base de données et l'index de recherche s'exécutent dans des régions différentes. Utilisez **Retry** si le chargement échoue.

## Architecture

L'onglet **Architecture** représente la plateforme sous forme de voies de cartes de composants : Edge / Web, Core API, Import, Background Services, Modules, Data et Authentication. Des flèches montrent les connexions entre les cartes. Il n'y a ni commutateur de vue ni commande live ou lecture ; le schéma est un instantané pris à l'ouverture de l'onglet.

<figure><img src="../../.gitbook/assets/infrastructure-architecture-20261207-fr.png" alt="Onglet Architecture avec les voies de composants, les badges de région et les pastilles d'état"><figcaption><p>L'onglet Architecture.</p></figcaption></figure>

Une bannière au-dessus du schéma résume le contrôle des régions :

* **Vert** : tous les composants s'exécutent dans la région de votre organisation, et la bannière nomme cette région (par exemple **EU**). Elle n'est pas affichée tant qu'un avis est présent.
* **Rouge** : un composant critique s'exécute hors de la région de votre organisation (« A component is in the WRONG region »).
* **Ambre** : **Cross-region (non-blocking)** nomme des composants non critiques situés dans une autre région. Il s'agit d'un écart de région, pas d'une panne.

Chaque carte affiche le nom du composant et un badge de région, l'hôte figurant dans une info-bulle. Les composants critiques (Database, Cache/Queue et Search Store) affichent aussi un point d'état : vert avec la latence en millisecondes lorsque le composant répond, rouge dans le cas contraire.

| Badge | Signification |
|-------|---------|
| **EU ✓** / **US ✓** | Le composant s'exécute dans la région de votre organisation. |
| **SHARED** | Un composant global tel que le CDN, sans région propre. C'est normal. |
| **EU ⓘ** / **US ⓘ** | Le composant s'exécute dans une autre région et est signalé comme avis. |
| **EU ⚠** / **US ⚠** | Le composant s'exécute dans une autre région et est signalé comme erreur. Signalez-le au support. |
| **N/A** | La région de ce composant n'est pas connue. |

### Modules facultatifs

Les cartes de Full-Text Search, DocFlow, Auto-Accounting et DocNet portent une pastille **Active** ou **Inactive**. Un module inactif propose **Activate**, qui mène aux réglages du module : **Dashboards & Analytics** pour Full-Text Search, **Document Integration** pour DocFlow et DocNet, et **Order & Finance** pour Auto-Accounting. PO Matching n'apparaît que dans l'onglet **Flux de documents**.

## Processing

L'onglet **Traitement** montre quand chaque étape du traitement des documents s'est exécutée pour la dernière fois pour votre organisation. **Rafraîchir** recharge les chiffres.

<figure><img src="../../.gitbook/assets/infrastructure-processing-20261207-fr.png" alt="Onglet Traitement avec les étapes de traitement, les heures de dernière exécution et les badges d'état"><figcaption><p>L'onglet Traitement.</p></figcaption></figure>

| Colonne | Description |
|--------|-------------|
| **Process** | L'étape de traitement : Document Processing, OCR, TR-OCR, Barcode Split, Barcode Extraction, Extraction et PO Match. Une étape n'est listée que lorsqu'elle dispose de données. |
| **Last run** | Depuis combien de temps l'étape s'est exécutée pour la dernière fois. Survolez la cellule pour obtenir l'horodatage exact. **Never run yet** signifie qu'aucun document n'a encore atteint cette étape. |
| **Status** | Un ou plusieurs badges (voir ci-dessous). |

Les badges d'état sont des signaux indépendants, et les chiffres comptent des tâches :

* **Errors (N)** en rouge : `N` tâches ont échoué à cette étape au cours des dernières 24 heures.
* **In progress (N)** en ambre : `N` tâches sont ouvertes (en attente ou démarrées), quel que soit leur âge. Les tâches bloquées depuis longtemps sont incluses ; un nombre durablement élevé mérite donc une analyse.
* **OK** en vert : aucune erreur au cours des dernières 24 heures et aucune tâche ouverte.

Comme les erreurs et les tâches ouvertes sont comptées séparément, une étape peut afficher les deux badges à la fois.

## Scheduled Tasks

L'onglet **Tâches planifiées** liste les tâches de fond récurrentes qui maintiennent DocBits en fonctionnement, par exemple les rafraîchissements de cache, les alertes d'état, les délais d'expiration des documents et les synchronisations sortantes. Ces tâches appartiennent à l'ensemble de l'instance DocBits, pas à votre organisation ; la liste est donc la même pour toutes les organisations de l'instance. **Rafraîchir** recharge les chiffres.

<figure><img src="../../.gitbook/assets/infrastructure-scheduled-tasks-20261207-fr.png" alt="Onglet Tâches planifiées listant les tâches de fond avec la dernière exécution et le statut"><figcaption><p>L'onglet Tâches planifiées.</p></figcaption></figure>

| Colonne | Description |
|--------|-------------|
| **Task** | Le nom de la tâche planifiée, les séparateurs étant remplacés par des espaces. |
| **Last run** | Depuis combien de temps elle s'est exécutée pour la dernière fois. Survolez la cellule pour obtenir l'horodatage exact. **Never run yet** signifie qu'elle ne s'est pas encore déclenchée. |
| **Status** | Santé de la planification (voir ci-dessous). |

| Statut | Signification |
|--------|---------|
| **On schedule** (vert) | La tâche s'exécute à l'intervalle prévu. |
| **Delayed** (rouge) | La prochaine exécution est en retard. Analysez-la ou signalez-la au support. |
| **Unknown** (gris) | L'état de la planification n'a pas pu être déterminé. |

**Guides associés** · [Flux du document](../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md) · [Infrastructure Infor](../../overview-and-basics/infor-infrastructure.md)
