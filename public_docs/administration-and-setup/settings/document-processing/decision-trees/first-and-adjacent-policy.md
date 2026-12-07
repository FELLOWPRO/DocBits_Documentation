# Eerste en aangrenzende

Dit beleid is bedoeld voor goedkeuringsketens op basis van een kostenplaats en een aanvrager. Het geeft twee resultaten terug: het resultaat van de eerste regel waarvan de voorwaarden waar zijn, en het resultaat van een tweede regel die via de **requisitioner** (aanvrager) aan de eerste is gekoppeld.

Zo werkt het:

1. De regels worden van boven naar beneden gecontroleerd. De eerste regel waarvan alle voorwaarden waar zijn, levert het eerste resultaat, doorgaans een gebruiker.
2. DocBits zoekt vervolgens een regel met een voorwaarde op het veld **requisitioner** waarvan de waarde de gebruiker is die de eerste regel teruggaf, en waarvan de overige voorwaarden ook waar zijn. Het resultaat daarvan wordt het tweede resultaat, bijvoorbeeld de volgende goedkeurder in de keten.
3. Komt in stap 1 geen regel overeen, dan meldt de beslissingsboom dat er geen overeenkomende voorwaarden voor kostenplaats en gebruiker zijn gevonden.

Omdat het beleid afhankelijk is van de velden **requisitioner** en kostenplaats, gebruikt u het alleen voor beslissingsbomen van dit soort goedkeurderketens. Gebruik voor alle andere beslissingen [Eerst](first-policy.md), [Regelvolgorde](rule-order-policy.md) of een ander beleid.

Wilt u de eerste overeenkomst en eenvoudigweg de regel direct eronder, gebruik dan het beleid **First & Next**.
