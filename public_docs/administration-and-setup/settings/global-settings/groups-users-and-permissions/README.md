# Groupes, utilisateurs et autorisations

Ces trois domaines répondent à trois questions différentes : **qui** peut se connecter (Utilisateurs), dans **quelle unité de l'entreprise** la personne travaille (Sous-organisations), et **ce qu'elle peut faire et voir** (Groupes et autorisations). Tous trois se trouvent sous **Paramètres → Organisation et accès**.

| Si vous devez… | Ouvrez… |
| --- | --- |
| Ajouter ou modifier le compte d'une personne, accorder ou retirer des droits d'administrateur | **Paramètres → Organisation et accès → Utilisateurs** ; lisez [Utilisateurs](users/README.md). |
| Séparer les personnes et les documents par unité de l'entreprise | **Paramètres → Organisation et accès → Sous-organisations** ; lisez [Sous-organisations](sub-organizations/README.md). |
| Contrôler ce qu'une équipe peut voir et faire, par type de document et par champ | **Paramètres → Organisation et accès → Groupes et autorisations** ; lisez [Groupes et autorisations](groups-and-permissions/README.md). |

## Vidéo : créer un groupe et tester l'accès aux documents

Les autorisations de groupe étant déjà activées, la vidéo crée un groupe de vérification isolé et ajoute un utilisateur de test sans droits administrateur. Le groupe peut lister, consulter et modifier les factures attribuées ; la suppression, les modifications en masse et les approbations restent indisponibles. Après l'enregistrement et la réouverture des réglages, l'utilisateur ordinaire voit la facture attribuée et ne voit pas un document témoin non attribué.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/fr.mp4" %}

[Voir avec les sous-titres](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/fr.html)

## Si un utilisateur ne voit pas un document ou une action

Vérifiez d'abord le compte et l'organisation de l'utilisateur. Vérifiez ensuite les autorisations de groupe de l'utilisateur : voir [Contrôle d'accès](groups-and-permissions/access-control.md) et [Dépannage](groups-and-permissions/troubleshooting.md). Utilisez un compte de test non administrateur pour confirmer l'accès dont disposera réellement un utilisateur normal avant de modifier une organisation en production, car les administrateurs ne sont jamais limités par les autorisations de groupe. L'activation ou la désactivation de l'ensemble du système d'autorisations est décrite dans [Activation des autorisations](groups-and-permissions/activating-permissions.md).
