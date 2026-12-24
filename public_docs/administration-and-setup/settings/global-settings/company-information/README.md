# Informations sur l’entreprise

## Tutoriel vidéo : entreprise, abonnement et audit

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/company-subscription-audit-admin/v2/fr.mp4" %}
Informations sur l'entreprise, formule d'abonnement et journaux d'audit dans DocBits
{% endembed %}

La vidéo présente les informations et les préférences de l'entreprise, la formule d'abonnement, l'activité de connexion et les journaux d'audit.

<figure><img src="../../../../.gitbook/assets/company-information-page-20261207-fr.png" alt="Page Informations sur l’entreprise avec les sections Informations sur l’entreprise, Préférences de l’entreprise, Domaines de messagerie, Canal de diffusion, Authentification à deux facteurs et Assistants"><figcaption><p>Paramètres → Organisation et accès → Informations sur l’entreprise. Seule la première section est ouverte au chargement de la page.</p></figcaption></figure>

**Informations sur l’entreprise** regroupe les données de base de votre organisation et quelques commutateurs valables pour toute l’organisation : la manière dont DocBits vous est livré, l’obligation d’un second facteur de connexion et la disponibilité des assistants. Ouvrez la page sous **Paramètres → Organisation et accès → Informations sur l’entreprise**. Sélectionnez le titre d’une section pour la développer ou la réduire ; seule la première section est ouverte au chargement de la page, et une icône de lien vers la documentation dans l’en-tête de chaque section renvoie à cette page. Les deux premières sections sont accessibles à toute personne pouvant ouvrir la page ; les sections Domaines de messagerie, Canal de diffusion, Authentification à deux facteurs et Assistants ne sont affichées qu’aux administrateurs de l’organisation. Les sections avec formulaire (Informations sur l’entreprise, Préférences de l’entreprise, Canal de diffusion, Authentification à deux facteurs) ont leur propre bouton **Enregistrer** ; les sections Domaines de messagerie et Assistants enregistrent chaque action immédiatement.

La couleur de l’interface (couleur de l’application) et le plan d’abonnement ne font **plus** partie de cette page : voir la section « Paramètres associés » ci-dessous.

| Section | Ce qu’elle contrôle | Où elle est décrite |
|---|---|---|
| Informations sur l’entreprise | Nom, adresse, identifiants légaux, coordonnées | ci-dessous |
| Préférences de l’entreprise | Affichage des dates et des montants | [Préférences de l’entreprise](company-preferences.md) |
| Domaines de messagerie | Les connexions qui sont automatiquement affectées à cette organisation | ci-dessous |
| Canal de diffusion | Correctifs uniquement (Vesta) ou nouvelles fonctionnalités après chaque version (Nova) | ci-dessous |
| Authentification à deux facteurs | Exiger un second facteur de connexion pour tous les membres | [Authentification à deux facteurs (Admin)](two-factor-authentication.md) |
| Connexion SSO uniquement | Limiter les nouveaux utilisateurs SSO à l'authentification unique | [Connexion SSO uniquement](sso-only-sign-in.md) |
| Assistants | Commutateurs de l’assistant de configuration, de l’assistant de validation et de la voix off des vidéos explicatives | [Assistant de configuration](../../settings-assistant/README.md) |

## Informations sur l’entreprise

Cette section contient les données de base de votre entreprise, regroupées en quatre zones. Seul le **Nom** est obligatoire ; si vous le laissez vide, « Ce champ est obligatoire » s’affiche.

### Identité de l’entreprise

* **Nom** *(obligatoire)* : la dénomination légale de votre entreprise.

### Adresse

* **Rue + Numéro** : l'adresse postale de votre entreprise.
* **Code Postal** : le code postal.
* **Ville** : le nom de la ville.
* **Pays** : sélectionnez votre pays dans la liste déroulante.

Si vous sélectionnez **États-Unis**, les champs d’adresse deviennent **Ville**, **État** et **Code postal** à la place de **Code Postal** et **Ville**.

### Informations juridiques

* **ID de l'entreprise** : un identifiant interne de votre entreprise (l’info-bulle **?** indique « Identifiant interne de l’entreprise »).
* **Numéro d'identification fiscale** : votre numéro d'identification fiscale.
* **Numéro d'identification du registre du commerce** : votre numéro d’identification au registre du commerce.

### Contact

* **Téléphone officiel de l’entreprise** : le numéro de téléphone principal de votre entreprise.
* **E-mail** : l'adresse e-mail principale utilisée pour les communications officielles. DocBits vérifie le format et affiche « L’adresse électronique n’est pas valide » si la saisie ne ressemble pas à une adresse e-mail.

Après avoir saisi ou mis à jour des champs, cliquez sur **Enregistrer** pour appliquer vos modifications. Un message confirme « Informations sur l’entreprise mises à jour avec succès ». Les icônes **?** à côté des identifiants légaux affichent de courtes indications sur le champ.

## Domaines de messagerie

Les administrateurs de l'organisation peuvent ouvrir **Paramètres → Organisation et accès → Informations sur l’entreprise → Domaines de messagerie** pour gérer les domaines utilisés pour l'affectation automatique à l'organisation. Lorsqu'une personne se connecte avec Microsoft ou Google et n'est pas encore membre d'une organisation, DocBits peut l'affecter à cette organisation si son adresse e-mail utilise l'un des domaines listés. Un domaine ne peut appartenir qu'à une seule organisation.

<figure><img src="../../../../.gitbook/assets/prior-i002-fr.png" alt="Configuration des domaines de courriel de l’entreprise."><figcaption><p>Configuration des domaines de courriel de l’entreprise.</p></figcaption></figure>

Saisissez uniquement le domaine, par exemple `example.com`, dans le champ, puis sélectionnez **Ajouter un domaine** ou appuyez sur Entrée. Le premier domaine ajouté devient le domaine principal (repéré par le badge **Primaire**). Si plusieurs domaines sont listés, utilisez **Faire primaire** sur une autre ligne pour modifier le domaine principal, ou l'icône de corbeille (**Supprimer le domaine**) pour supprimer un domaine. Il n’y a pas de bouton Enregistrer : chaque ajout, modification et suppression prend effet immédiatement. Les erreurs apparaissent sous le champ de saisie : « Ce domaine n’est pas valide. », « Les domaines de messagerie publics (par exemple gmail.com) ne peuvent pas être attribués. » et « Ce domaine est déjà attribué à une organisation. » **Aucun domaine n’a encore été attribué** signifie que cette organisation n'a aucune règle de domaine.

Avant d'ajouter un domaine, vérifiez quelle organisation doit recevoir les nouvelles connexions. Pour gérer les appartenances existantes, poursuivez avec [Utilisateurs](../groups-users-and-permissions/users/README.md).

## Canal de diffusion

La section **Canal de diffusion** (réservée aux administrateurs de l’organisation) détermine comment cette organisation reçoit les mises à jour de DocBits. En haut, elle indique la version actuellement exécutée par votre organisation (« Cette organisation exécute actuellement une API v… ») ainsi que le badge de son canal.

<figure><img src="../../../../.gitbook/assets/company-release-channel-20261207-fr.png" alt="Section Canal de diffusion ouverte avec la bannière de la version actuelle et les options Vesta et Nova"><figcaption><p>La section Canal de diffusion avec la bannière de version. Vesta ne fournit que des correctifs, Nova fournit de nouvelles fonctionnalités après chaque version.</p></figcaption></figure>

| Canal | Vous recevez | Choisissez-le lorsque |
|---|---|---|
| **Vesta** | Correctifs uniquement | L’organisation doit rester sur une version éprouvée pour une stabilité maximale |
| **Nova** | Nouvelles fonctionnalités après chaque version | Vous souhaitez de nouvelles fonctionnalités à chaque version |

Sélectionnez un canal et cliquez sur **Enregistrer**. La modification prend effet en moins d’une minute, et DocBits recharge l’application (y compris vos autres onglets ouverts) afin qu’elle utilise le nouveau canal. Le choix s’applique à toute l’organisation ; convenez-en donc avec les personnes qui pilotent vos processus DocBits avant de le modifier. Consultez les [Notes de version](../../../../overview-and-basics/release-notes/README.md) pour le contenu de chaque version.

{% hint style="warning" %}
Dans certains environnements, le canal est verrouillé. Les deux options sont alors grisées, **Enregistrer** est désactivé et la section affiche « Le canal de diffusion est actuellement verrouillé pour cet environnement. Contactez le support si vous devez en changer. » Dans ce cas, contactez le support DocBits.
{% endhint %}

Certaines fonctions d’apparence (thèmes d’organisation) ne sont disponibles que sur le canal Nova ; voir [Apparence](../../appearance.md).

## Authentification à deux facteurs

La section **Authentification à deux facteurs** permet à un administrateur de l’organisation d’exiger de chaque membre qu’il confirme une connexion par mot de passe avec un second facteur. Les connexions par authentification unique (SSO) sont exemptées, car le fournisseur d’identité applique déjà la MFA. Le panneau **Adoption de l’authentification multifacteur** indique combien de membres utilisent déjà un second facteur. L’activation de l’exigence bloque les connexions par mot de passe des membres sans second facteur tant qu’ils n’en ont pas configuré un ; ils sont guidés dans l’enregistrement lors de leur prochaine connexion. Lisez d’abord [Authentification à deux facteurs (Admin)](two-factor-authentication.md).

## Assistants

La section **Assistants** (réservée aux administrateurs de l’organisation) comporte trois commutateurs. Chaque commutateur enregistre immédiatement lorsque vous le modifiez et affiche un message de confirmation ; il n’y a pas de bouton Enregistrer.

| Commutateur | Fonction | Par défaut |
|---|---|---|
| **Assistant de configuration** (*Activez l’assistant de configuration*) | Un chat dans la zone des paramètres qui lit la configuration de votre organisation et répond aux questions à son sujet. Une modification n’est effectuée qu’après confirmation d’un aperçu par un administrateur. | Désactivé |
| **Assistant de validation** (*Activer l’assistant de validation*) | Un chat dans la validation des documents qui explique quels champs bloquent le document ouvert et pourquoi. Tout utilisateur pouvant ouvrir un document peut l’utiliser ; il ne peut modifier ni paramètres ni valeurs. | Désactivé |
| **Voix off des vidéos explicatives** (*Lire la voix off des vidéos explicatives*) | Permet aux explications de l’assistant de validation de lire une narration parlée. Lorsqu’il est désactivé, les explications s’affichent en silence avec des sous-titres. | Activé, mais le commutateur ne peut être modifié que si l’assistant de validation est activé (« Activez l’assistant de validation pour modifier ce réglage. ») |

Voir [Assistant de configuration](../../settings-assistant/README.md).

<figure><img src="../../../../.gitbook/assets/company-assistants-20261207-fr.png" alt="Section Assistants ouverte avec les commutateurs Assistant de configuration, Assistant de validation et Voix off des vidéos explicatives"><figcaption><p>La section Assistants avec ses trois commutateurs.</p></figcaption></figure>

## Paramètres associés

* **Préférences de l’entreprise** (modèle de date et format des montants) : [Préférences de l’entreprise](company-preferences.md).
* **Couleur de l’application** (la couleur principale de l’interface) fait partie de **Paramètres → Organisation et accès → Apparence** : [Définir la couleur de l’application](defining-app-color-in-company-settings.md) et [Apparence](../../appearance.md).
* **Le plan d’abonnement et l’utilisation** ont leur propre page sous **Paramètres → Plan d’abonnement** (`/settings/subscriptions`) : [Plan d’abonnement](../subscription-plan/README.md).

**Quelle organisation est active ?** · [Exploitation et transmission](../../../../practice/50-cases.md#set-9)
