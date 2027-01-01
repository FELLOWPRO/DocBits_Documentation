# Délégation des approbations

> **Aperçu · Disponibilité à confirmer pour V2612**

Pendant votre absence, une autre personne peut approuver des documents en votre nom. Les documents vous restent attribués. Vous pouvez toujours les approuver vous-même.

## Exemple de congé

Sélectionnez du lundi au vendredi. La personne désignée peut encore approuver le vendredi. Le droit expire le samedi. Si vous revenez jeudi, annulez la délégation dans le calendrier et vérifiez les approbations dans l’historique.

## Accéder aux délégations

Ouvrez **Délégations** dans la barre latérale pour accéder directement à **Ma délégation**. Pour les responsables d’équipe et les administrateurs, le groupe **Délégations** comporte deux entrées, **Ma délégation** et **Mon équipe**. Lorsque la barre latérale est réduite, une seule icône ouvre le sous-menu.

Utilisez la recherche `/sitemap?q=Vertretung` pour trouver les pages accessibles avec votre rôle. Si l’entrée est absente, demandez à l’administrateur de votre organisation si la fonctionnalité est activée.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-menu-entry-de.png" alt="Délégations dans la barre latérale réduite avec le sous-menu ouvert" width="282"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/approval-delegation/delegation-cal-dec26-fr.png" alt="Ma délégation en décembre. Les colonnes vont du lundi au dimanche. Sélectionnez une barre pour en voir les détails."><figcaption><p>Ma délégation en décembre. Les colonnes vont du lundi au dimanche. Sélectionnez une barre pour en voir les détails.</p></figcaption></figure>

## Prévoir votre remplacement

1. Dans **Ma délégation**, sélectionnez le bouton **Mettre en place une délégation**. La valeur du champ **Personne représentée** est fixée à **Toi**.
2. Dans **Période**, choisissez une seule période. Elle couvre des journées entières dans le fuseau horaire indiqué, dernier jour compris. Pour ajouter une autre période, rouvrez la boîte de dialogue.
3. Dans **Déléguer**, recherchez une personne par son nom et sélectionnez une personne disponible.
4. Vérifiez l’aperçu. Le libellé **Actuellement en cours : N** indique le nombre d’approbations en attente uniquement si la période inclut la journée en cours. Si ce nombre est nul, il ne s’affiche pas. Aucune prévision n’est fournie pour les périodes à venir.
5. Sélectionnez **Sauver le député**. La délégation prend fin automatiquement à l’issue du dernier jour.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-dialog-preview-de.png" alt="Nouvelle délégation avec envoi par e-mail activé" width="800"><figcaption></figcaption></figure>

Une seule personne peut vous remplacer par jour. Si les périodes se chevauchent et que la règle existante est disponible, DocBits affiche le nom de la personne qui vous remplace et la période correspondante. Sélectionnez **Ouvrir la délégation existante** ou modifiez les dates.

### Avis et commentaires

Dans **Ma délégation**, vous trouverez la carte **Avis**. Un point dans la barre latérale signale les avis non lus. Il n’y a pas de cloche distincte pour les délégations.

{% hint style="info" %}
Pour prévenir la personne qui vous remplace, activez l’envoi par e-mail avant d’enregistrer. Cette option est désactivée par défaut. La personne reçoit une notification à l’enregistrement et un rappel le premier jour. Les deux messages peuvent contenir votre note. Si la délégation débute aujourd’hui, les deux messages peuvent arriver aujourd’hui.
{% endhint %}

### Modifier ou révoquer une délégation

Ouvrez l’entrée du calendrier. Sélectionnez **Adjoint de modification** pour ajuster la période. Si vous revenez plus tôt que prévu, sélectionnez **Révoquer le poste d'adjoint**. La personne représentée, son responsable d’équipe actuel et les administrateurs de l’organisation peuvent gérer la règle. Le suppléant ne peut ni la modifier ni la révoquer.

## Approuver au nom d’autres personnes

{% hint style="info" %}
Survolez l’icône orange de délégation du tableau de bord pour voir qui vous remplacez. Cliquez pour afficher uniquement les approbations en attente que vous pouvez traiter pour ces personnes. Cliquez à nouveau pour retirer le filtre. Si toutes vos délégations commencent plus tard, l’icône est grise. Un clic filtre la liste dans le tableau de bord. Elle reste vide jusqu’au début de la première délégation. Utilisez le menu latéral pour gérer vos délégations.
{% endhint %}

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-inbox-for-others-de.png" alt="Tableau de bord filtré sur deux personnes" width="800"><figcaption></figcaption></figure>

1. Ouvrez le document avec votre propre compte. Vérifiez dans le formulaire d’approbation au nom de qui et à quel niveau vous intervenez.
2. Vérifiez le document. En tant que suppléant, vous ne pouvez utiliser que **Approuver** et **Approuver et corriger**. Les actions **Rejeter**, **En attente** et **Rejeter et corriger** sont exclues.
3. Consultez l’historique des approbations. Il vous identifie comme l’auteur de la décision et indique au nom de qui vous avez approuvé le document.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-history-de.png" alt="Historique des approbations indiquant le suppléant et la personne représentée" width="521"><figcaption></figcaption></figure>

### Quand la délégation ne s’applique pas

* Seules les étapes attribuées à titre individuel peuvent être déléguées. Une étape attribuée à un groupe reste du ressort du groupe, même si une personne est également désignée.
* La personne représentée doit elle-même être habilitée à approuver l’étape. Vous devez disposer de l’autorisation requise pour le même niveau et le même type de document. Vous ne pouvez pas transmettre la délégation à un tiers.
* Le serveur applique la **règle des quatre yeux**. Si vous avez déjà pris une décision au cours du même cycle d’approbation de ce document, vous ne pouvez pas approuver une autre étape en tant que suppléant. Après avoir approuvé une étape en tant que suppléant, vous ne pouvez plus non plus prendre de décision en votre propre nom pendant ce cycle.
* Si le serveur ne peut pas vérifier un plafond de montant ou une devise, il refuse l’approbation par délégation. Actuellement, il ne lit aucune de ces valeurs au moment de la décision. Les règles comportant l’une de ces restrictions ne couvrent donc **aucun document**.

{% hint style="warning" %}
Dans une vue mise en cache, une nouvelle délégation peut n’apparaître qu’à l’expiration du cache. Rechargez alors la vue. Aucun délai fixe n’a été confirmé.
{% endhint %}

## Prévoir le remplacement d’un membre de l’équipe

1. Ouvrez **Délégations > Mon équipe > Calendrier**. Les responsables d’équipe voient leur branche de la hiérarchie et les administrateurs de l’organisation voient l’ensemble de l’organisation. Le calendrier couvre quatre semaines.
2. Recherchez un nom ou sélectionnez un responsable dans **Portée**. Le calendrier affiche alors la branche de ce responsable. Utilisez **Statut** pour afficher, par exemple, les personnes avec ou sans suppléant.
3. Sélectionnez le premier jour sur la ligne de la personne. Définissez la période et choisissez le suppléant. Sélectionnez **Activer maintenant** ou, pour une date de début ultérieure, **Programme pour …**.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-team-calendar-de.png" alt="Calendrier d’équipe sur quatre semaines avec filtres de portée et de statut" width="800"><figcaption></figcaption></figure>

{% hint style="warning" %}
Le statut **Sans adjoint** n’implique pas automatiquement **Découvert aujourd'hui**. Pour qu’une absence de couverture soit signalée, il faut que l’absence de la personne soit confirmée pour aujourd’hui et qu’aucun remplacement ne soit effectif. En production, aucune source de données sur les absences n’est actuellement connectée. Sans ces données, la vue des absences non couvertes ne présente aucun cas. Vérifiez vous-même les absences connues dans le calendrier.
{% endhint %}

## Configurer la délégation pour votre organisation

Seuls les administrateurs de l’organisation peuvent activer et désactiver la fonctionnalité. Elle est désactivée par défaut.

1. Ouvrez **Paramètres > Informations sur l'entreprise**.
2. Ouvrez la section **Délégation dans le processus d'approbation** et activez **Activer les délégations**.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-admin-switch-fr.png" alt="Interrupteur des délégations dans les informations sur l’entreprise" width="800"><figcaption></figcaption></figure>

La désactivation masque les entrées de menu et les pages. Les règles enregistrées sont conservées. DocBits vérifie à nouveau les approbations comme avant l’activation. Personne ne peut plus approuver par délégation.

### Modifier la hiérarchie dans l’organigramme

En tant qu’administrateur de l’organisation, ouvrez **Délégations > Mon équipe > Organigramme > Cartes**. Le rattachement permet au responsable de gérer les délégations de son équipe. Il n’accorde aucun accès aux documents ni aucun droit d’approbation.

Si votre organisation a activé l’assistant de configuration, vous pouvez l’ouvrir en tant qu’administrateur de l’organisation dans votre vue des délégations, dans Mon équipe et dans l’organigramme. Demandez comment affecter un responsable, utiliser les suggestions de groupes ou importer un fichier CSV. Vous effectuez vous-même les modifications dans l’organigramme.

* **Placer une carte.** Faites glisser une personne depuis **Sans gestionnaire** vers un espace libre de l’organigramme. Déplacez la carte à l’endroit souhaité. Votre navigateur mémorise sa position pour votre compte et votre organisation. Pour enregistrer le lien hiérarchique de l’équipe, déposez la carte sur celle du responsable.
* **Créer un lien.** Tracez une ligne du point de connexion inférieur de la carte du responsable au point supérieur de celle du membre de l’équipe. Vous pouvez aussi partir du haut de la carte du membre de l’équipe et tirer la ligne vers le responsable.
* **Supprimer un lien.** Cliquez sur la ligne, puis sur **×**. Sélectionnez **Défaire** pour rétablir le lien.
* **Rattacher des personnes.** Faites glisser une personne depuis **Sans gestionnaire** sur la carte du responsable. Pour rattacher plusieurs personnes, cochez leurs noms, sélectionnez **Attribuer la sélection** et recherchez le responsable.

DocBits refuse les rattachements qui créent une boucle, dépassent la profondeur maximale de la hiérarchie ou attribuent plusieurs responsables directs à une personne. Pour commencer, utilisez **Importer un fichier CSV** et **Suggestions de groupes** dans **Créer une organisation**. Vérifiez les rattachements avant de les appliquer.

<figure><img src="../../.gitbook/assets/approval-delegation/delegation-org-dec26-fr.png" alt="Les lignes de l’organigramme de mon équipe indiquent les liens hiérarchiques. Les personnes sans responsable figurent à gauche."><figcaption><p>Les lignes de l’organigramme de mon équipe indiquent les liens hiérarchiques. Les personnes sans responsable figurent à gauche.</p></figcaption></figure>

## Pages connexes

* [Approuver ou rejeter une facture](approve-or-reject-invoices.md)
* [Configurer et tester les approbations de factures](../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)
* [Options de Configuration de l'Utilisateur](user-configuration-options.md)