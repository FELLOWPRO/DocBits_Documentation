# De cache van de PWA controleren

Blijft het scherm na een update wit of laadt DocBits nog oude bestanden? Een beheerder kan in de betreffende browser de geladen versie, de caches en de registraties van serviceworkers controleren. De waarden helpen je de oorzaak te achterhalen.

## De diagnosepagina openen

Open `/debug/pwa-cache-status` in de betreffende omgeving. Gebruik in productie `https://app.docbits.com/debug/pwa-cache-status`. De pagina staat niet in de zijbalk. Je kunt op het dashboard ook de [algemene snelzoekfunctie](../global-quick-search.md) openen met **Ctrl + K** (**Cmd + K** op macOS). Zoek naar **PWA Cache Status** en druk bij het resultaat op **Enter**.

<figure><img src="../../../.gitbook/assets/diagnostic-pwa-nl-20261231.png" alt="Diagnose van serviceworkers, versies en caches met vier onderhoudsknoppen"><figcaption><p>De knoppen blijven Engelstalig in het Nederlandse profiel. De cachenamen zijn afgeschermd. De versies en aantallen verschillen per browser en omgeving.</p></figcaption></figure>

## De waarden interpreteren

- Bij **Service Worker** geeft **Available** aan of de browser deze functie ondersteunt. **Registrations** telt de registraties voor de huidige oorsprong. **Yes** garandeert niet dat de PWA is geïnstalleerd, dat een serviceworker de pagina beheert of dat de toepassing goed werkt.
- **Version** vergelijkt de geladen versie (**Current**) met de referentie in deze browser (**Stored**). **Mismatch** toont alleen **Yes** als beide waarden bekend zijn en verschillen. Als **Current** leeg is of **Stored** de waarde **Not set** heeft, kan er ook bij oude bestanden **No** staan.
- **Cached Items** toont de namen en het aantal caches in CacheStorage voor deze oorsprong. **No caches found** geldt alleen voor deze lijst. Losse bestanden, de gewone HTTP-cache en andere browsergegevens vallen buiten de telling.

Een ontbrekende functie of een leesfout kan ook een leeg veld of een telling van nul opleveren.

## Een actie kiezen

**Let op** — De oorsprong bestaat uit protocol, hostnaam en poort. Opschonen geldt voor alle paden binnen dezelfde oorsprong. Ook andere toepassingen kunnen daardoor offlinebestanden verliezen. De volgende keer kan het laden langer duren en een netwerkverbinding vereisen.

| Knop | Effect |
| --- | --- |
| **Reload Page** | Laadt de pagina op de gebruikelijke manier. De browser kan nog steeds de caches en serviceworkers gebruiken. |
| **Clear All Caches** | Probeert alle caches in CacheStorage voor deze oorsprong te verwijderen en vernieuwt de diagnosegegevens. |
| **Unregister Service Workers** | Probeert alle serviceworkers voor deze oorsprong af te melden en vernieuwt de weergave. Controleer het aantal registraties opnieuw. |
| **Emergency Cleanup** | Probeert beide bewerkingen uit te voeren en plant een normale herlaadactie. DocBits probeert de nieuwe referentie pas op te slaan als beide bewerkingen slagen en de huidige versie bekend is. Ook het opslaan kan mislukken. Als het opschonen mislukt, blijft de oude referentie bewaard. |

## Als het scherm wit blijft

1. Noteer **Current**, **Stored**, **Mismatch**, het aantal registraties en de cachenamen.
2. Probeer eerst **Reload Page**.
3. Blijft het scherm wit? Controleer de oorsprong en bepaal welke gegevens verloren kunnen gaan. Kies **Clear All Caches** als verwijderen verantwoord is. Laad de pagina opnieuw en vergelijk de waarden.
4. Gebruik **Emergency Cleanup** alleen als het scherm wit blijft. Controleer de waarden ook na een succesmelding of nadat de pagina automatisch opnieuw is geladen.
5. Bewaar bij een fout de oude referentie voor de diagnose. Open de [debugverzamelaar](../debug-collector.md) met **Ctrl + Shift + P** en verwijder vertrouwelijke gegevens uit het rapport voordat je het naar de ondersteuning stuurt.
