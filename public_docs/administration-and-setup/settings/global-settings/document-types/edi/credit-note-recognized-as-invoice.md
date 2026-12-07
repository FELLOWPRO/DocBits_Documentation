---
description: "Diagnostiquer et corriger le type de document des avoirs électroniques sans perdre les correspondances propres à l’organisation."
---

# Un avoir électronique est reconnu comme une facture

Un avoir électronique peut apparaître comme **Invoice** alors que son XML d’origine contient un code d’avoir. Vérifiez la configuration effectivement utilisée avant de considérer ce comportement comme un défaut du produit. Une **TRANSFORMATION** propre à l’organisation a priorité sur celle par défaut pour le format eDoc concerné. Une constante telle que `<INVOICE_TYPE>Invoice</INVOICE_TYPE>` peut donc remplacer la classification par défaut.

## Réponse courte

1. **Cause :** le code de type dans le XML d’origine indique un avoir (par exemple `381`), mais la Transformation active de votre organisation écrit le type `Invoice` comme valeur fixe.
2. **Où :** **Paramètres → Traitement des documents → Types de documents → Invoice → E-Doc**, format du document concerné, étape **Transformation**.
3. **Que faire :** ouvrez la version active, modifiez la condition de classification dans un **brouillon**, testez-le avec un avoir et une facture, et n’activez le brouillon qu’ensuite. Les détails suivent ci-dessous.

Cette page s’adresse aux administrateurs qui maintiennent les règles E-Doc. Les sections techniques (codes de type, XPath, outils MCP) sont destinées à la personne qui modifie les règles.

## Vérifier la classification des avoirs électroniques

La vidéo montre une vérification en lecture seule dans DocBits, avec FACTURX 1.0.05 / ZUGFeRD 2.1 comme exemple. Les correspondances et les versions peuvent différer dans votre organisation. Vérifiez toujours la Transformation active du format détecté. L’interface peut sembler légèrement différente de la vidéo ; les étapes ci-dessous suivent l’administration E-Doc actuelle décrite dans [Documents électroniques et configuration EDI](README.md).

La feuille de style d’exemple montrée dans la vidéo contient des branches pour les codes 381 et 389. Vérifiez dans la Transformation réelle les codes conservés par votre version ; la liste générale ne prouve pas leur prise en charge dans toutes les anciennes correspondances.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_credit_note/v2/fr.mp4" %}

[Vérifier la classification des avoirs électroniques](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_credit_note/v2/fr.mp4)

[WebVTT](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_credit_note/v2/fr.vtt)

## Vérifier le code du document

Lisez le code de type dans le XML d’origine, et pas seulement dans le PDF ou le titre du document. Son emplacement dépend de la syntaxe XML. CII utilise `ExchangedDocument/TypeCode` ; UBL utilise `InvoiceTypeCode` ou `CreditNoteTypeCode`. Tenez compte des espaces de noms XML lorsque vous vérifiez une expression XPath.

| Code | Signification | Classification à vérifier |
| --- | --- | --- |
| `380` | Facture commerciale | Invoice |
| `381` | Avoir | Credit Note |
| `261` | Avoir émis en autofacturation | Credit Note dans la correspondance par défaut (FACTURX/ZUGFeRD) |
| `383` | Note de débit | Ne pas associer à Credit Note au seul motif que le document ajuste une facture |
| `384` | Facture rectificative | Ne pas associer à Credit Note au seul motif que le document corrige une facture |

La correspondance par défaut des avoirs FACTURX/ZUGFeRD comprend **381 et 261**. Une exigence métier qui ne mentionne que 381 ne fait pas de 383 ou 384 des codes d’avoir. Faites valider tout écart souhaité par la personne responsable de votre intégration comptable.

## Repérer où la valeur change

1. **Identifier le format réel.** Ouvrez **Paramètres → Types de documents → Invoice → E-Doc**. Ouvrez le pays et sélectionnez le format détecté pour le document concerné, par exemple **FACTURX** sous l’Allemagne. Un PDF ZUGFeRD peut contenir du XML Factur-X ; vérifier les règles d’un autre format n’expliquera pas le comportement de ce document.
2. **Vérifier la source et la version effectivement utilisées.** Ouvrez la carte **Transformation**. La liste déroulante des versions dans l’en-tête affiche les versions et leur statut. Relevez la version active et sa source (par défaut ou propre à l’organisation). Un brouillon plus récent n’est pas nécessairement actif. Pour un document historique, identifiez la source et la version utilisées lors de son traitement ; la version active aujourd’hui peut être différente. Comparez la version de l’organisation avec celle par défaut ; ne supposez pas que cette dernière est utilisée.

3. **Examiner le XML transformé.** Pour FACTURX/ZUGFeRD, recherchez `INVOICE_TYPE` dans la feuille XSLT effectivement utilisée. Pour un code d’origine égal à 381, une sortie fixe `<INVOICE_TYPE>Invoice</INVOICE_TYPE>` révèle un problème de configuration. Testez la transformation proposée et examinez sa sortie ; le résultat attendu pour un avoir est `Credit Note`. Préservez toutes les autres correspondances nécessaires propres à l’organisation.
4. **Vérifier Extraction Paths.** Assurez-vous que le champ DocBits d’identifiant `invoice_type` lit le nœud de classification prévu dans le **XML transformé**. FACTURX/ZUGFeRD utilise souvent `INVOICE_TYPE` ; XRechnung peut conserver `TypeCode` (CII), `InvoiceTypeCode` ou `CreditNoteTypeCode` (UBL). Examinez la source effective et sa sortie avant de choisir un chemin. Après une restructuration du XML, les chemins qui pointaient vers le fichier d’origine peuvent ne plus être valides. Consultez le [guide Extraction Paths](edi/edi-extraction-paths-file-guide.md).
5. **Vérifier les traitements suivants.** Examinez les scripts susceptibles d’affecter une valeur à `invoice_type`, puis comparez le champ enregistré, le tableau de bord et les données exportées. Une transformation correcte ne prouve pas à elle seule qu’un script exécuté ensuite conserve la valeur. Le rendu **Preview** montre la présentation ; il ne prouve pas la classification enregistrée.

**Facultatif : avec un assistant IA (MCP).** Si votre équipe utilise DocBits avec Claude ou Codex, toute la vérification peut être effectuée avec les outils décrits dans [Configurer DocBits avec Claude ou Codex](../../../../../advanced-functions-and-tools/docbits-mcp/configuration-with-claude-or-codex.md). Ils affichent la source et la version active d’une règle, testent une transformation candidate et testent la configuration actuellement active (pas un brouillon inactif).

## Corriger et activer en toute sécurité

1. Relevez la version actuellement active et conservez sa source afin de pouvoir revenir en arrière.
2. Modifiez la version depuis la liste déroulante des versions. La modification d’une version active ou déjà utilisée crée une copie en **brouillon**. Modifiez la condition de classification ou le chemin d’extraction identifié lors du diagnostic. Évitez de remplacer toute la transformation pour corriger un seul champ.
3. Enregistrez le brouillon (**Ctrl + S**). L’enregistrement d’un brouillon ne l’active **pas**.
4. Testez le brouillon dans une organisation de développement ou de test avec des documents représentatifs : codes 380 et 381. Ajoutez 261, 383 et 384 lorsque le format détecté et votre processus les acceptent. Vérifiez la classification, les montants et les autres champs personnalisés. Comparez les résultats avec ceux de la version active.
5. Une fois les vérifications réussies, activez le brouillon depuis la liste déroulante des versions. Confirmez que la version voulue affiche désormais **Active**. L’activation est une étape distincte de l’enregistrement ou du test d’un brouillon.
6. Traitez un nouveau document de test. Vérifiez la valeur enregistrée de `invoice_type`, le tableau de bord, les montants et l’export vers **Infor ERP / SAP** ou votre système cible. Conservez la version précédente pour pouvoir revenir en arrière.

{% hint style="warning" %}
Ne rétablissez pas les règles par défaut d’une organisation sans avoir comparé et préservé les personnalisations dont elle a besoin. Ne relancez pas en masse le traitement des documents historiques. Une relance supprime les données extraites et les journaux d’export et peut répéter les approbations ou les exports. Vérifiez l’état d’export, les approbations et les modifications manuelles de chaque document avant de décider comment le retraiter.
{% endhint %}

## Vérifier séparément le signe des montants

La classification et le signe des montants sont deux vérifications liées. Le paramètre [Set Negative Sign for Credit Notes](../../../document-processing/module/set-negative-sign-for-credit-notes.md) est activé par défaut, mais peut être désactivé. Lorsqu’il est activé, les montants des avoirs sont enregistrés sous forme de valeurs négatives. Vérifiez le paramètre réel de l’organisation et la convention de signe du système destinataire ; ne déduisez pas le type de document de son seul signe.

Si le résultat reste incorrect avec la source active vérifiée, conservez le XML d’origine, le format détecté, les identifiants de version, la sortie transformée, la correspondance d’extraction et les éventuelles modifications apportées par les scripts suivants pour l’assistance. Ces éléments permettent de déterminer si l’écart provient de la configuration ou nécessite une investigation supplémentaire du produit.
