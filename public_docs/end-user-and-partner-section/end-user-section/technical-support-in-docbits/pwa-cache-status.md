# Vérifier le cache de la PWA

DocBits affiche une page blanche ou continue de charger des fichiers anciens après une mise à jour ? Un administrateur peut examiner la version chargée, les caches et les enregistrements de Service Workers dans le navigateur concerné. Ces informations donnent des pistes sans établir à elles seules la cause du problème.

## Ouvrir le diagnostic

Ouvrez `/debug/pwa-cache-status` dans l’environnement concerné. En production, utilisez `https://app.docbits.com/debug/pwa-cache-status`. La page ne figure pas dans la barre latérale. Depuis le tableau de bord, vous pouvez également ouvrir la [recherche rapide globale](../global-quick-search.md) avec **Ctrl + K** (**Cmd + K** sur macOS), rechercher **PWA Cache Status** et valider le résultat avec **Entrée**.

<figure><img src="../../../.gitbook/assets/diagnostic-pwa-fr-20261231.png" alt="Diagnostic des Service Workers, des versions et des caches avec quatre actions de maintenance"><figcaption><p>Les commandes restent en anglais dans le profil français. Les noms des caches sont masqués. Les versions et les compteurs dépendent du navigateur et de l’environnement.</p></figcaption></figure>

## Interpréter les valeurs

- Dans **Service Worker**, **Available** indique si le navigateur prend en charge cette fonction. **Registrations** compte les enregistrements de l’origine actuelle. La valeur **Yes** ne confirme ni l’installation de la PWA, ni le contrôle de cette page par un Service Worker, ni le bon fonctionnement de l’application.
- **Version** compare **Current**, la version chargée, à **Stored**, la référence conservée dans ce navigateur pour cette version du logiciel. **Mismatch** affiche **Yes** uniquement si les deux valeurs sont connues et différentes. Si **Current** est vide ou si **Stored** indique **Not set**, **No** peut apparaître même en présence de fichiers anciens.
- **Cached Items** répertorie et compte les noms des caches de CacheStorage pour cette origine. **No caches found** concerne uniquement cette liste. Elle ne recense ni les fichiers individuels, ni le cache HTTP ordinaire, ni les autres données du navigateur.

Une fonction indisponible ou une erreur de lecture peut également produire une valeur vide ou un compteur à zéro.

## Choisir une action

**Attention** — Une origine regroupe un protocole, un hôte et un port. Le nettoyage concerne tous les chemins de cette origine et peut supprimer des ressources hors ligne d’autres applications. Le prochain chargement peut prendre plus de temps et nécessiter une connexion réseau.

| Action | Effet |
| --- | --- |
| **Reload Page** | Recharge la page normalement. Le navigateur peut encore utiliser les caches et les Service Workers. |
| **Clear All Caches** | Tente de supprimer tous les caches de CacheStorage pour cette origine, puis actualise le diagnostic. |
| **Unregister Service Workers** | Tente de désinscrire tous les Service Workers de cette origine et actualise l’affichage. Vérifiez ensuite le nombre d’enregistrements. |
| **Emergency Cleanup** | Tente les deux opérations et programme un rechargement normal. DocBits tente d’enregistrer la nouvelle référence uniquement si les deux opérations réussissent et si la version actuelle est connue. L’écriture peut également échouer. En cas d’échec du nettoyage, la référence précédente est conservée. |

## Si l’écran reste blanc

1. Notez **Current**, **Stored**, **Mismatch**, le nombre d’enregistrements et les noms des caches.
2. Essayez d’abord **Reload Page**.
3. Si l’écran reste blanc, vérifiez l’origine et les risques de perte de données. Si la suppression est appropriée, choisissez **Clear All Caches**, rechargez la page et comparez les résultats.
4. Réservez **Emergency Cleanup** aux cas où l’écran reste blanc. Contrôlez les valeurs même après un message de réussite ou un rechargement automatique.
5. En cas d’échec, gardez la référence précédente pour le diagnostic. Ouvrez le [collecteur de débogage](../debug-collector.md) avec **Ctrl + Maj + P** et vérifiez que le rapport ne contient pas de données confidentielles avant de le transmettre à l’assistance.
