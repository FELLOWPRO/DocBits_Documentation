---
description: >-
  Voyez pourquoi des documents n’ont pas été exportés, corrigez la cause une
  seule fois et renvoyez les documents sans en envoyer un deux fois.
---

# Récupérer les exports échoués

Lorsqu’une cible d’exportation change ou n’est pas disponible, de nombreux documents échouent pour la même raison. L’Assistant de configuration les regroupe par cause, afin que vous ne la corrigiez qu’une fois. Vous envoyez ensuite un document à titre de test, puis seulement les autres.

## Avant de commencer

* Vous êtes administrateur de votre organisation.
* Vous pouvez rechercher des documents dans votre ERP. Pour certaines causes, seul l’ERP sait si un document est arrivé.

## Ouvrir la récupération des exports

Ouvrez l’Assistant de configuration et saisissez `/export`, ou demandez par exemple « Pourquoi mes exports ont-ils échoué cette nuit ? » et cliquez sur **Récupérer les exports échoués** sous la réponse.

## Exemple : l’adresse de la cible est erronée

Dans une entreprise de démonstration, 12 factures n’ont pas été exportées vers la cible _ERP invoices_.

### 1. Consulter les causes

L’assistant affiche les exports échoués pour la période **Depuis hier soir**. Vous pouvez passer aux dernières 24 heures ou aux 7 derniers jours. Dans l’exemple, les 12 factures ont une seule cause : **La cible est introuvable**. Le message de la cible s’affiche en dessous.

<figure><img src="../../../.gitbook/assets/flow-rescue-causes-20261224-fr.png" alt="Récupération des exports avec 12 documents non exportés et une cause : La cible est introuvable"><figcaption><p>Douze documents, une cause.</p></figcaption></figure>

### 2. Corriger la cause

Cliquez sur **Examiner cette cause**. L’assistant vous indique ce qu’il faut vérifier. Ici, il s’agit de l’adresse de la cible : cliquez sur **Ouvrir les paramètres d’exportation**, corrigez l’adresse et enregistrez.

<figure><img src="../../../.gitbook/assets/flow-rescue-cause-20261224-fr.png" alt="Détails de la cause avec le conseil de vérifier l’adresse, le bouton Ouvrir les paramètres d’exportation et la liste des documents"><figcaption><p>Le conseil dépend de la cause.</p></figcaption></figure>

### 3. Envoyer un document à titre de test

Cliquez sur **Préparer la liste**, puis sur **Envoyer un document à titre de test**. Les autres documents attendent. Si le document de test échoue, rien d’autre n’a été envoyé.

<figure><img src="../../../.gitbook/assets/flow-rescue-test-20261224-fr.png" alt="Liste après le test : des documents sont envoyés, les autres attendent"><figcaption><p>Le test est envoyé, les autres documents attendent.</p></figcaption></figure>

### 4. Envoyer les autres

Cliquez sur **Envoyer les … restants**. Vous voyez le résultat de chaque document et pouvez faire une pause à tout moment. Après trois échecs consécutifs, l’assistant s’arrête de lui-même. Lorsque tous les documents sont envoyés, vous lisez **Terminé. Plus rien n’est en attente.**

## Pourquoi certains documents doivent être recherchés dans l’ERP

Si la cible a clairement refusé un document, rien n’est arrivé et le document peut être renvoyé. Dans tous les autres cas, une partie du document ou le document entier se trouve peut-être déjà dans l’ERP. Un nouvel envoi pourrait le comptabiliser deux fois.

L’assistant retient ces documents. Recherchez chacun d’eux dans l’ERP et cochez **… n’est pas dans l’ERP** uniquement s’il manque vraiment.

{% hint style="warning" %}
Ne cochez jamais un document que vous n’avez pas recherché. DocBits sait ce qu’il a envoyé, mais pas ce que l’ERP a comptabilisé.
{% endhint %}

## Les causes

| Cause | Que faire |
|---|---|
| **La cible a rejeté les données** | Lisez le message et corrigez le mappage ou le champ du document. |
| **Échec de la connexion à la cible** | Renouvelez les identifiants dans les paramètres d’exportation. |
| **La cible est introuvable** | Vérifiez l’adresse ou le dossier dans les paramètres d’exportation. |
| **Le document est peut-être déjà dans l’ERP** | Recherchez-le dans l’ERP. S’il s’y trouve, ne le renvoyez pas. |
| **La cible n’a pas répondu** | Le document est peut-être arrivé. Regardez d’abord dans l’ERP. |
| **L’ERP a signalé une erreur** | Une partie a peut-être été comptabilisée. Regardez d’abord dans l’ERP. |

## Bon à savoir

* Une liste contient jusqu’à 200 documents. Rechargez ensuite les causes pour les autres.
* Une liste préparée est valable deux heures.
* Un document exporté ou modifié entre-temps est ignoré.

## Pages associées

* [Assistant de configuration : ce que peut faire le chat](settings-assistant-chat.md)
* [Go-live étape par étape](go-live-step-by-step.md)
