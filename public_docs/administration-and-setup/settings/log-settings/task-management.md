# Gestion des tâches

**Gestion des tâches** liste les tâches de fond planifiées que DocBits exécute automatiquement, par exemple des imports récurrents, des nettoyages et des synchronisations. Pour chaque tâche, vous voyez quand elle s'est exécutée pour la dernière fois, à quelle fréquence elle s'exécute et quand aura lieu la prochaine exécution. Vous pouvez aussi démarrer une tâche immédiatement. Utilisez la page lorsque vous devez vérifier qu'une tâche récurrente s'exécute selon le calendrier, ou la relancer en dehors de sa planification habituelle.

La page est disponible pour les administrateurs à l'adresse `/settings/log-settings`. Elle n'est pas listée dans le menu Paramètres ; ouvrez-la donc par cette adresse, ou à partir d'un lien fourni par le support DocBits.

<figure><img src="../../../.gitbook/assets/admin-task-list-0102-fr.png" alt="Champ de recherche et cinq colonnes de la liste des tâches avec flèches de tri"><figcaption><p>Comparez la dernière exécution à la prochaine. L’intervalle indique à quelle fréquence la tâche s’exécute.</p></figcaption></figure>

## La liste des tâches

| Colonne | Signification |
| --- | --- |
| **Tâche** | Le nom de la tâche de fond. |
| **Dernière heure d'exécution** | Date et heure de la dernière exécution, affichées dans votre format de date configuré. |
| **Intervalle** | La fréquence d'exécution de la tâche, par exemple chaque jour à une heure fixe. |
| **Prochaine exécution** | Le moment où la prochaine exécution de la tâche est planifiée. |
| **Exécuter** | Le bouton d'actualisation relance immédiatement la tâche. |

* **Recherche** : saisissez dans le champ **Recherche** pour trouver une tâche par son nom.
* **Tri** : utilisez les petites flèches à côté de l'en-tête d'une colonne pour trier la liste.
* **Réorganisation** : faites glisser l'en-tête d'une colonne pour la déplacer.
* **Pagination** : choisissez **Tâches par page** (10, 15, 20 ou 25) en bas et utilisez les commandes de page pour parcourir la liste.

## Démarrer une tâche manuellement

Sélectionnez le bouton d'actualisation dans la colonne **Exécuter**. DocBits confirme par le message indiquant que la tâche a été relancée, ou par un message d'erreur si elle n'a pas pu être démarrée. La planification régulière n'est pas modifiée.

{% hint style="warning" %}
Une tâche démarrée à la main s'exécute pour l'ensemble de votre organisation, en plus de sa planification normale. Ne démarrez une tâche que si vous savez ce qu'elle fait, et ne démarrez pas plusieurs fois la même tâche tant qu'elle est en cours d'exécution. Si vous ne savez pas quelle tâche exécuter, demandez d'abord au support DocBits.
{% endhint %}

**Guides associés** · [Journal d’activité](README.md)
