# Het model testen

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-05-modelltest-nl-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-05-modelltest-nl-light-20261029.png" alt="Schema van het testen: een onafhankelijk testdocument uploaden en het resultaat lezen"></picture><figcaption><p>Evalueer met onafhankelijke testdocumenten</p></figcaption></figure>

**Test classification** controleert welk documenttype en welke herkomst DocBits aan een document toewijst. Gebruik het na elke training om te zien of het model uw documenten juist herkent.

Test met documenten die **niet** voor de training zijn gebruikt, anders zegt het resultaat weinig over nieuwe documenten.

## Een test uitvoeren

1. Open **Instellingen → Documentverwerking → Documenttypen** en selecteer **Model Training** op de kaart van het documenttype dat u wilt testen.
2. Klik op **Test classification**.
3. Sleep één PDF naar het dialoogvenster of selecteer hem met het uploadveld.
4. Wacht op het resultaat.

<figure><img src="../../../../../.gitbook/assets/site-extra-model-training-overview-en.png" alt="Pagina Train Model met de knoppen Import, Train model en Test classification boven de lijst met trainingsdocumenten"><figcaption><p>De knop Test classification staat naast Train model.</p></figcaption></figure>

## Het resultaat lezen

| Resultaat | Betekenis |
| --- | --- |
| **Status** | **Success** als het gevonden documenttype gelijk is aan het documenttype dat u test, anders **Failed**. |
| **Doc Type** en **Doc Type Score** | Het documenttype dat DocBits heeft gevonden en hoe zeker het is, in procenten. Alleen getoond bij **Success**. |
| **Doc Locale** en **Doc Locale Score** | De herkomst (land of taal) die DocBits heeft gevonden en hoe zeker het is, in procenten. Alleen getoond bij **Success**. |

Bij **Failed** toont DocBits alleen de badge. Het toont niet welk documenttype is gevonden en ook geen score. De test gebruikt de actuele classificatie van uw organisatie, inclusief de classificatieregels, en niet alleen het getrainde model.

Eén geslaagde test garandeert niet hetzelfde resultaat voor elk toekomstig document. Test meerdere documenten, ook van verschillende leveranciers en met verschillende lay-outs, en noteer welke mislukken.

## Als tests mislukken

Importeer meer en gevarieerdere voorbeelden van het mislukte documenttype, train opnieuw en herhaal de test met dezelfde documenten. Zie [Aanbevolen werkwijzen](best-practices.md).
