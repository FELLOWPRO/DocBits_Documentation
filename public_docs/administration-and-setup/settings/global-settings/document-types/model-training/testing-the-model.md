# Het model testen

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-05-modelltest-nl-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-05-modelltest-nl-light-20261029.png" alt="Schema van het testen: een onafhankelijk testdocument uploaden en het resultaat lezen"></picture><figcaption><p>Evalueer met onafhankelijke testdocumenten</p></figcaption></figure>

**Testclassificatie** controleert welk documenttype en welke herkomst DocBits aan een document toewijst. Gebruik het na elke training om te zien of het model uw documenten juist herkent.

Test met documenten die **niet** voor de training zijn gebruikt, anders zegt het resultaat weinig over nieuwe documenten.

## Een test uitvoeren

1. Open **Instellingen → Documentverwerking → Documenttypen** en selecteer **Modeltraining** op de kaart van het documenttype dat u wilt testen.
2. Klik op **Testclassificatie**.
3. Sleep één PDF naar het dialoogvenster of selecteer hem met het uploadveld.
4. Wacht op het resultaat.

<figure><img src="../../../../../.gitbook/assets/model-training-test-success-20261207-nl.png" alt="Dialoogvenster Testclassificatie met het geüploade bestand invoice-demo.pdf en het resultaat Status Success, Doc Type INVOICE met score 91 procent, Doc Locale de_DE met score 98 procent"><figcaption><p>Een geslaagde test toont de status, het documenttype en de herkomst met hun scores.</p></figcaption></figure>

## Het resultaat lezen

| Resultaat | Betekenis |
| --- | --- |
| **Status** | **Success** als het gevonden documenttype gelijk is aan het documenttype dat u test, anders **Failed**. |
| **Doc Type** en **Doc Type Score** | Het documenttype dat DocBits heeft gevonden en hoe zeker het is, in procenten. Alleen getoond bij **Success**. |
| **Doc Locale** en **Doc Locale Score** | De herkomst (land of taal) die DocBits heeft gevonden en hoe zeker het is, in procenten. Alleen getoond bij **Success**. |

Bij **Failed** toont DocBits alleen de badge. Het toont niet welk documenttype is gevonden en ook geen score. De test gebruikt de actuele classificatie van uw organisatie, inclusief de classificatieregels, en niet alleen het getrainde model.

<figure><img src="../../../../../.gitbook/assets/model-training-test-failed-20261207-nl.png" alt="Dialoogvenster Testclassificatie met het geüploade bestand delivery-demo.pdf en alleen de rode badge Failed naast Status, zonder documenttype of scores"><figcaption><p>Een mislukte test toont alleen de badge <strong>Failed</strong>.</p></figcaption></figure>

Eén geslaagde test garandeert niet hetzelfde resultaat voor elk toekomstig document. Test meerdere documenten, ook van verschillende leveranciers en met verschillende lay-outs, en noteer welke mislukken.

## Als tests mislukken

Importeer meer en gevarieerdere voorbeelden van het mislukte documenttype, train opnieuw en herhaal de test met dezelfde documenten. Zie [Aanbevolen werkwijzen](best-practices.md).
