# Probleemoplossing

Typische problemen met velden en hoe u de instelling erachter vindt. Alle instellingen staan op de pagina **Field Settings**: **Instellingen → Documentverwerking → Documenttypen**, en kies daarna **Fields** op de kaart van het documenttype.

| Symptoom | Wat u controleert |
| --- | --- |
| Een veld blijft na extractie leeg | Controleer in de veldrij **Use AI**. **No** betekent dat de AI-extractie het veld niet vult; **Default** behoudt het ingebouwde gedrag van het veld. |
| Een document kan niet worden gevalideerd en een veld is als verplicht gemarkeerd | Het veld is **Required** en heeft geen waarde. Vul het veld in, of schakel **Required** voor het documenttype uit als de waarde niet altijd aanwezig is. |
| Een veld toont "requires validation" | **Force Validation** is ingeschakeld voor het veld. Een gebruiker moet de waarde in het validatiescherm bevestigen. Schakel het alleen uit als de waarde geen handmatige controle nodig heeft. |
| Een veld toont een melding voor lage zekerheid of lage matchscore | De herkenningszekerheid ligt onder de drempel **OCR**, of de match ligt onder de drempel **Match Score** van het veld (of van de standaardschuifregelaars bovenaan). Controleer de waarde; verlaag de drempel alleen als de waarschuwingen niet nuttig zijn. |
| Een veld kan niet worden bewerkt | **Read Only** is ingeschakeld voor het veld. |
| Een veld wordt niet getoond | **Hidden** is ingeschakeld voor het veld. Het inschakelen van Hidden schakelt ook Required en Force Validation uit. |
| Een wijziging heeft geen effect | Er is niet op **Save Settings** geklikt, of u hebt een ander documenttype gewijzigd. Instellingen worden per documenttype opgeslagen. |
| Veel velden zijn tegelijk gewijzigd | Het selectievakje in een kolomkop schakelt die kolom in één keer in of uit voor elk veld van het documenttype. Controleer de rijen vóór het opslaan, of let erop dat **Restore defaults** alle veldinstellingen van het documenttype onmiddellijk en zonder bevestiging terugzet. De schuifregelaars voor OCR en Match Score overschrijven de waarde van elke rij. |

Voor de betekenis van elke kolom zie [Velden](README.md) en [Validatie en Match Score instellen](setting-validation-and-match-score.md).
