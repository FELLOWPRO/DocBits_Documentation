---
description: Connectez DocBits à Claude pour interroger vos données ERP synchronisées, comparer les commandes aux livraisons et aux factures, et créer des graphiques et des rapports.
---

# Vos données ERP dans Claude

Demandez à Claude de comparer ce que vous avez commandé, ce qui est arrivé et ce qui a été facturé. Il s’appuie sur les enregistrements ERP synchronisés avec DocBits : vous pouvez donc revenir sur un écart de quantité, demander les documents source et transformer le résultat en graphique.

## Connecter DocBits à Claude

1. Ajoutez DocBits MCP comme connecteur personnalisé dans Claude. [Connexion rapide](../quick-connect.md) indique le point de terminaison correspondant à votre région et à votre environnement. Sur un compte Claude d’entreprise, votre administrateur devra peut-être ajouter le connecteur au préalable.
2. Connectez-vous avec votre identifiant DocBits et approuvez l’accès.
3. Démarrez une nouvelle conversation avec le connecteur DocBits activé. Demandez à Claude à quelles données il peut accéder, puis posez une question sur une commande que vous connaissez.

Claude utilise les autorisations de votre compte DocBits. Les enregistrements ERP sur lesquels vous pouvez l’interroger sont ceux disponibles dans DocBits.

## Analyses ERP · London

Partez d’un bon de commande et demandez à Claude de le comparer aux bons de livraison et aux factures. Vous pouvez revenir sur tout écart dans la même conversation et demander quels documents ont été utilisés.

*Langue de la vidéo · anglais*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.mp4" %}

[Regarder avec les sous-titres anglais](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.html)

> Compare le bon de commande [number] avec ses bons de livraison et ses factures. Affiche les quantités de chaque ligne dans un graphique et explique les éventuels écarts. Sépare les différentes unités et liste les documents que tu as comparés.

## Repérer les problèmes récurrents des fournisseurs

Vous pouvez aussi interroger Claude sur une tendance qui se répète d’une commande à l’autre :

> Quels fournisseurs ont livré à plusieurs reprises moins que ce que nous avons commandé ? Compare les commandes avec les enregistrements de livraison et les factures. Affiche les écarts par fournisseur et liste les enregistrements que je dois vérifier.

Si vos enregistrements contiennent les dates de livraison convenues et les dates de réception réelles, essayez :

> Quels fournisseurs ont livré après la date convenue ? Affiche les livraisons en retard dans un graphique. Liste les enregistrements dont les dates manquent, pour que je sache ce que tu n’as pas pu vérifier.

## Analyses Infor et briefings matinaux : vidéo explicative

*Langue de la vidéo · anglais*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.mp4" %}

[Ouvrir le lecteur vidéo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.html)

## Essayez cette question

> Quels problèmes d’export Infor dois-je examiner en premier ? Regroupe par motif les réponses stockées dans DocBits et affiche-les dans un graphique. Dis-moi quoi faire ensuite et précise quand les données ont été enregistrées.

Vérifiez quand les données ont été enregistrées ou synchronisées pour la dernière fois avant d’agir sur le résultat.

## Faire du briefing une routine

Une fois que vous avez un rapport qui vous convient, vous pouvez réutiliser les mêmes questions pour un briefing quotidien :

> Prépare un briefing de jour de semaine à 08:00 dans [timezone]. Inclus les écarts de quantité, les livraisons en retard que tu peux vérifier et les factures que je dois examiner en premier. Ajoute des graphiques et liste les documents à l’origine de chaque problème.

Utilisez les [tâches planifiées de Claude](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) dans un compte Cowork ou Claude compatible pour mettre cela en place. Vérifiez la planification proposée, le fuseau horaire et l’accès DocBits avant d’enregistrer. 08:00 est l’heure de démarrage prévue ; le rapport final peut arriver plus tard.

## Continuer dans la documentation

- [Invites pour les analyses et les rapports](../examples.md#analytics-and-reporting)
- [Connecter DocBits MCP](../setup-and-configuration.md)
- [Voir tous les exemples vidéo](README.md)
