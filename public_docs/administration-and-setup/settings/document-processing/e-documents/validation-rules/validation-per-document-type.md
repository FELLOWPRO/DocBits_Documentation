# Validation pour chaque type de document

Les administrateurs décident, pour chaque type de document, si DocBits valide les factures électroniques entrantes et si un contrôle échoué bloque le document. Chaque modification est confirmée et inscrite dans le [journal des modifications](validation-change-log.md).

> Seuls les **administrateurs de l'organisation** peuvent modifier ces paramètres.

## Le tableau

Accédez à **Paramètres → Traitement des documents → Documents électroniques → E-Invoice Validation**. L'onglet **Règles et politique** commence par le tableau **Validation for each document type**.

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-settings-fr-20261104.png" alt="Validation et blocage par type de document"><figcaption><p>Le tableau avec les interrupteurs Enabled et Blocking.</p></figcaption></figure>

Le tableau comporte quatre colonnes : **Document Type**, **Enabled**, **Blocking** et **Accepted Versions And Profiles**. Les types de document sont affichés avec leur nom d'affichage, par exemple Invoice ou Credit Note.

| Interrupteur | Ce qu'il fait |
| --- | --- |
| **Enabled** | DocBits valide chaque facture électronique entrante de ce type de document et enregistre un [rapport de validation](validation-report.md). |
| **Blocking** | Un résultat de type erreur arrête le document. Il obtient le statut **Error**. Lorsque le blocage est désactivé, DocBits enregistre le rapport et le document continue. Vous ne pouvez activer **Blocking** que si **Enabled** est activé. |

Les deux interrupteurs affichent **On** ou **Off**. La colonne **Accepted Versions And Profiles** indique les versions XRechnung et les profils ZUGFeRD / Factur-X acceptés qui s'appliquent au type de document, tels que définis sur [Configuration de la validation et versions acceptées](validation-setup.md). Si un type de document a des paramètres de sous-type, le tableau affiche à côté la remarque « Subtype settings override this policy. ».

Quand modifier : activez **Enabled** pour les types de document qui arrivent régulièrement sous forme de factures électroniques. Activez **Blocking** lorsque vous avez confiance dans les règles et voulez que les factures non valides soient arrêtées avant d'atteindre votre processus. Risque de **Blocking** : les factures avec une erreur ne sont pas traitées tant qu'elles ne sont pas corrigées ou rejetées ; en cas de doute, commencez donc avec **Blocking** désactivé (voir **Migration / Testing** dans l'assistant de configuration).

## Modifier un paramètre

1. Cliquez sur l'interrupteur que vous voulez modifier.
2. DocBits affiche **Confirm validation change** avec le type de document et la modification, par exemple _Invoice: Blocking → On_, et une ligne qui indique ce qui se passe, par exemple « New documents of this type are checked. ».

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-confirm-fr.png" alt="La boîte de dialogue Confirm validation change"><figcaption><p>Chaque modification demande une confirmation.</p></figcaption></figure>

3. Lisez la remarque : **Les rapports déjà enregistrés restent inchangés.** La modification s'applique uniquement aux nouveaux contrôles, y compris en cas de redémarrage du traitement d'un document.
4. Cliquez sur **Confirm change**, ou sur **Cancel** pour conserver l'ancien paramètre.

Si vous n'avez pas l'autorisation, DocBits affiche un message indiquant qu'un administrateur de l'organisation est requis, et rien ne change.

## Pages associées

* [Validation des factures électroniques](./)
* [Journal des modifications](validation-change-log.md)
* [Configuration de la validation et versions acceptées](validation-setup.md)
* [Rapport de validation](validation-report.md)
* [Activer ou désactiver la validation des factures électroniques](../#activer-ou-desactiver-la-validation-des-factures-electroniques)
