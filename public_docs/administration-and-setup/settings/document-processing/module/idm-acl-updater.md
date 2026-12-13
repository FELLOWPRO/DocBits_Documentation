# IDM ACL Updater

## Vue d’ensemble

Une ACL (Access Control List, liste de contrôle d'accès) dans Infor IDM définit qui peut voir un document ou travailler avec lui. Le module IDM ACL Updater gère les ACL des documents que DocBits exporte vers Infor IDM. Il conserve une correspondance entre un type de document Infor et son ancien statut d'ACL vers le nouveau statut d'ACL, afin que le document exporté reçoive les droits d'accès corrects.

Par exemple, une correspondance peut indiquer que les documents d'un type de document IDM portant le statut d'ACL « A » reçoivent le statut « B » après l'export (les valeurs sont données à titre d'illustration ; utilisez les noms d'ACL définis dans votre IDM).

## Instructions d’activation

Pour activer le module IDM ACL Updater :

1. Allez dans **Paramètres → Traitement des documents → Module → Document Integration** (groupe **Traitement des documents** de la barre latérale).
2. Dans la section **Type de document**, activez **IDM ACL Updater**.
3. Sélectionnez le **ION-Mapping File** à utiliser.

La recherche dans les paramètres trouve rapidement l'entrée : saisissez `IDM ACL`.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/idm-acl-updater-module-en.png" alt="Paramètres Document Integration avec l'interrupteur IDM ACL Updater activé, le champ ION-Mapping File et le tableau des correspondances d'ACL"><figcaption><p><em>Illustration · anglais</em> — Le module se trouve dans la section Type de document de Document Integration. Une fois activé, le champ ION-Mapping File et le tableau des correspondances apparaissent.</p></figcaption></figure>
<!-- Shared English screenshot, do not re-shoot: public_docs/.gitbook/assets/idm-acl-updater-module-en.png -->

### Ajouter des informations ACL

Sous l'interrupteur, le tableau répertorie les correspondances existantes pour l'organisation. Il comporte les colonnes **Infor-Doctype**, **Old-ACL** et **New-ACL**, et une action de suppression sur chaque ligne.

Pour ajouter une correspondance, sélectionnez **Ajouter** et renseignez la boîte de dialogue :

* **IDM Document Type**
* **Current IDM ACL status**
* **New IDM ACL status**

Sélectionnez **Save** pour enregistrer la correspondance, ou **Cancel** pour fermer la boîte de dialogue sans enregistrer.

{% hint style="warning" %}
Une correspondance erronée donne aux documents exportés de mauvais droits d'accès dans Infor IDM. Testez d'abord une correspondance avec un type de document non critique.
{% endhint %}

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/idm-acl-mapping-dialog-en.png" alt="Boîte de dialogue Add IDM ACL Mapping avec les champs IDM Document Type, Current IDM ACL status et New IDM ACL status, et les boutons Cancel et Save"><figcaption><p><em>Illustration · anglais</em> — Une nouvelle correspondance se saisit dans la boîte de dialogue Add IDM ACL Mapping.</p></figcaption></figure>
<!-- Shared English screenshot, do not re-shoot: public_docs/.gitbook/assets/idm-acl-mapping-dialog-en.png -->

**Guides associés** · [Module](README.md)
