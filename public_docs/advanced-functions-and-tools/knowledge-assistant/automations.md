# Automatisations

Une automatisation exécute une tâche selon un calendrier, en votre nom. Vous décrivez ce qu'il faut faire et quand, et l'assistant DocBits l'exécute. Le résultat et toute approbation en attente vous parviennent sous forme de notifications en haut à droite.

Usages typiques : un rapport hebdomadaire sur les certificats arrivant à échéance, une liste du lundi des contrats qui se terminent dans les 90 prochains jours, un résumé des nouveaux documents d'une base de connaissances.

## La liste des automatisations

Ouvrez **Company Brain** → **Automatisations**. Chaque carte affiche le nom, le calendrier, par exemple « Chaque lun. à 07:00 », et l'état :

| État | Signification |
| --- | --- |
| **En pause** | L'automatisation ne s'exécute pas d'elle-même. |
| **Next** avec une heure | La prochaine exécution planifiée. |
| **Ended** | Un calendrier ponctuel qui a été exécuté. Exécutez-le maintenant, ou modifiez l'heure d'exécution avant de le reprendre. |

<figure><img src="../../.gitbook/assets/cb-automations-fr.png" alt="Onglet Automatisations avec des cartes de calendriers hebdomadaires, chacune Chaque lun. à 07:00 et marquée En pause, et une carte Nouvelle automatisation"><figcaption><p>La liste des automatisations. Les calendriers hebdomadaires des modèles sectoriels démarrent en pause.</p></figcaption></figure>

Chaque carte comporte trois icônes : **exécuter maintenant** (lecture), **modifier** (crayon) et **supprimer** (corbeille). **Exécuter maintenant** demande une confirmation et lance une exécution supplémentaire sans modifier le calendrier.

## Créer une automatisation à partir d'une phrase

1. Choisissez **Nouvelle automatisation**.
2. Écrivez ce qu'il faut faire et quand, par exemple : chaque vendredi à 17 h, résumer les mises à jour de la semaine dans la base de connaissances produit.
3. Choisissez **Poursuivre avec l'assistant**. L'assistant transforme le texte en automatisation. Choisissez **Configurer manuellement** pour renseigner vous-même les champs.

<figure><img src="../../.gitbook/assets/cb-automation-describe-fr.png" alt="Boîte de dialogue Créez une tâche avec l'assistant avec le champ Description de la tâche et les boutons Configurer manuellement et Poursuivre avec l'assistant"><figcaption><p>La boîte de dialogue « Créez une tâche avec l'assistant ».</p></figcaption></figure>

## Les champs d'une automatisation

| Champ | Ce qu'il fait |
| --- | --- |
| **Name** | Affiché dans la liste et dans les notifications. |
| **Task** | Indiquez ce qu'il faut faire, quelles sources utiliser et comment présenter le résultat. Nommez les agents qui doivent réaliser certaines parties et leurs missions. Personne ne surveille une exécution : l'assistant ne peut donc pas vous poser de questions. |
| **Schedule** | **Hourly**, **Daily**, **Weekdays**, **Weekly**, **Monthly**, **Once** ou un **Custom cron** à cinq champs. Les exécutions sont espacées d'au moins 5 minutes. Les prochaines exécutions sont prévisualisées. |
| **Timezone** | Le calendrier suit l'horloge de ce fuseau horaire, heure d'été comprise. |
| **Access** | **Lecture seule**, **Demandez d'abord** ou **Auto**. Voir [Approbations et niveaux d'accès](approvals.md). |
| **Conversation** | Chaque exécution démarre une nouvelle conversation, ou toutes les exécutions partagent une conversation afin que l'assistant voie les exécutions précédentes. |
| **Include the last successful result** | Démarre chaque nouvelle conversation avec le dernier résultat, pour des synthèses incrémentales. |
| **If the last run is still going** | Ce qui se passe lorsque la prochaine exécution est due alors que la précédente n'est pas terminée. |
| **Missed runs** | Que faire des exécutions manquées pendant une interruption du service. |
| **Approval wait** | Une exécution qui attend une approbation plus longtemps que ce délai échoue. |
| **Max run time** | Une exécution qui dure plus longtemps est arrêtée. |
| **Enabled** | Active ou désactive le calendrier. |
| **Notify on success** | Avertit aussi lorsqu'une exécution réussit. Les échecs, les approbations en attente et les pauses automatiques vous avertissent toujours. |
| **Run model** | L'assistant DocBits intégré exécute chaque automatisation. Vous pouvez choisir un autre modèle de chat ou conserver celui par défaut. |

## Automatisations des modèles sectoriels

Chaque modèle sectoriel apporte une automatisation hebdomadaire, par exemple un rapport d'échéances, avec le calendrier « Chaque lun. à 07:00 ». Elle démarre à l'état **En pause**. Vous l'activez avec le champ **Enabled** dans l'éditeur. Le résultat apparaît dans l'historique de l'assistant. Il n'y a pas d'envoi par e-mail.

## Supprimer une automatisation

La corbeille arrête une exécution en cours et supprime les exécutions, les conversations et les approbations permanentes de l'automatisation. Cette action est irréversible.

## Limites

* Une automatisation ne pose aucune question pendant son exécution. Les modifications qui exigent une approbation la suspendent et vous avertissent.
* Les rapports hebdomadaires des modèles sont une présélection automatique, pas une liste complète des échéances. Vérifiez les sources.
* Lors de nos tests, l'aperçu hebdomadaire s'est exécuté avec succès sur démarrage manuel dans huit des neuf modèles sectoriels. Nous avons vérifié le résultat quant à son succès et à sa forme, pas chaque ligne quant à son exactitude.
