# Validation pour chaque type de document

Les administrateurs décident, pour chaque type de document, si DocBits valide les factures électroniques entrantes et si un contrôle échoué bloque le document. Chaque modification est confirmée et inscrite dans le [journal des modifications](validation-change-log.md).

> Seuls les **administrateurs de l'organisation** peuvent modifier ces paramètres.

## Le tableau

Accédez à **Paramètres → Traitement des documents → Documents électroniques → Validation des factures électroniques**. L'onglet **Règles et politique** commence par le tableau **Validation pour chaque type de document**.

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-fr.png" alt="Le tableau Validation pour chaque type de document avec les interrupteurs Activé et Blocage et les versions et profils acceptés de la ligne Invoice"><figcaption><p>Le tableau avec les interrupteurs Activé et Blocage.</p></figcaption></figure>

Le tableau comporte quatre colonnes : **Type De Document**, **Activé**, **Blocage** et **Versions Et Profils Acceptés**. Les types de document sont affichés avec leur nom d'affichage, par exemple Invoice ou Credit Note.

| Interrupteur | Ce qu'il fait |
| --- | --- |
| **Activé** | DocBits valide chaque facture électronique entrante de ce type de document et enregistre un [rapport de validation](validation-report.md). |
| **Blocage** | Un résultat de type erreur arrête le document. Il obtient le statut **Erreur**. Lorsque le blocage est désactivé, DocBits enregistre le rapport et le document continue. Vous ne pouvez activer **Blocage** que si **Activé** est activé. |

Les deux interrupteurs affichent **Activé** ou **Désactivé**. La colonne **Versions Et Profils Acceptés** indique les versions XRechnung et les profils ZUGFeRD / Factur-X acceptés qui s'appliquent au type de document, tels que définis sur [Configuration de la validation et versions acceptées](validation-setup.md). Si un type de document a des paramètres de sous-type, le tableau affiche à côté la remarque « Les paramètres de sous-type prévalent sur cette politique. ».

Quand modifier : activez **Activé** pour les types de document qui arrivent régulièrement sous forme de factures électroniques. Activez **Blocage** lorsque vous avez confiance dans les règles et voulez que les factures non valides soient arrêtées avant d'atteindre votre processus. Risque de **Blocage** : les factures avec une erreur ne sont pas traitées tant qu'elles ne sont pas corrigées ou rejetées ; en cas de doute, commencez donc avec **Blocage** désactivé (voir **Migration / Tests** dans l'assistant de configuration).

## Modifier un paramètre

1. Cliquez sur l'interrupteur que vous voulez modifier.
2. DocBits affiche **Confirmer la modification de validation** avec le type de document et la modification, par exemple _Invoice: Blocage → Désactivé_, et une ligne qui indique ce qui se passe, par exemple « New documents of this type are checked. ».

<figure><img src="../../../../../.gitbook/assets/einvoice-confirm-dialog-20261207-fr.png" alt="La boîte de dialogue Confirmer la modification de validation pour Invoice : Blocage → Désactivé, avec les boutons Annuler et Confirmer la modification"><figcaption><p>Chaque modification demande une confirmation.</p></figcaption></figure>

3. Lisez la remarque : **Les rapports déjà enregistrés restent inchangés.** La modification s'applique uniquement aux nouveaux contrôles, y compris en cas de redémarrage du traitement d'un document.
4. Cliquez sur **Confirmer la modification**, ou sur **Annuler** pour conserver l'ancien paramètre.

Si vous n'avez pas l'autorisation, DocBits affiche un message indiquant qu'un administrateur de l'organisation est requis, et rien ne change.

## Pages associées

* [Validation des factures électroniques](./)
* [Journal des modifications](validation-change-log.md)
* [Configuration de la validation et versions acceptées](validation-setup.md)
* [Rapport de validation](validation-report.md)
* [Activer ou désactiver la validation des factures électroniques](../#activer-ou-desactiver-la-validation-des-factures-electroniques)
