# Reguliere expressies (Regex)

Een reguliere expressie (regex) beschrijft een tekstpatroon, bijvoorbeeld een woord zoals "Gutschrift" of de vorm van een ordernummer. DocBits gebruikt reguliere expressies op twee plaatsen: om documenten te classificeren met de Regex Manager en in scripts om waarden te lezen of op te schonen.

## Documenten classificeren met de Regex Manager

De Regex Manager classificeert een document door in de tekst naar een patroon te zoeken. Komt het patroon overeen, dan krijgt het document het documenttype (en, bij een oorsprongspatroon, de oorsprong) waartoe het patroon behoort. Een patroon voor "Gutschrift" kan een document bijvoorbeeld als creditnota classificeren.

U werkt ermee wanneer u een eigen documenttype aanmaakt: kies in de aanmaakstap **Regex** in plaats van **Auto**. Op de documenttypekaarten is er geen aparte Regex-ingang. De stappen staan beschreven in [Regex Manager](../../../../setup/document-types/regex-manager.md).

## Reguliere expressies in scripts gebruiken

Scripts kunnen tekst zoeken en vervangen met de functies `re_search`, `re_sub` en `re_findall`, bijvoorbeeld om een ordernummer uit de documenttekst te halen of ongewenste tekens uit een factuurnummer te verwijderen. Zie [Hulpfuncties](../script/scripting-in-docbits/utility-functions.md) en [Scripting in DocBits](../script/scripting-in-docbits/README.md).

## Een patroon schrijven en testen

1. Noteer wat het patroon moet vinden en verzamel echte voorbeelden, inclusief waarden die **niet** mogen overeenkomen.
2. Houd het patroon zo eenvoudig mogelijk. Gebruik `\d` voor een cijfer, `\w` voor een letter, cijfer of onderstrepingsteken, `\s` voor een spatie, `.` voor een willekeurig teken, `?` voor nul of één keer, `+` voor één of meer keer en `*` voor een willekeurig aantal herhalingen. Ontsnap speciale tekens zoals `.` met een backslash als u het teken zelf bedoelt.
3. Wees specifiek genoeg om onjuiste overeenkomsten te vermijden, bijvoorbeeld `Ordernummer:\s*(\d+)` in plaats van `\d+`.
4. Test met documenten van verschillende leveranciers en lay-outs voordat u op het patroon vertrouwt. Test in een klantomgeving eerst in een testorganisatie.
5. Leg vast waarvoor het patroon dient, zodat collega's het kunnen onderhouden.

Komt een patroon met te veel overeen, controleer dan gulzige delen zoals `.*` en maak ze specifieker. Komt het met niets overeen, controleer dan spaties, regeleinden en speciale tekens in de tekst van het document.
