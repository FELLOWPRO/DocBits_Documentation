# Exporteren naar Infor

DocBits wisselt gegevens uit met Infor M3, LN en CSD. Kies eerst het ERP en de gegevensrichting.

| ERP | Facturen | Leveranciers |
| --- | --- | --- |
| M3 | M3-API of goedgekeurde ION/BOD-stroom. | Het [M3-portaalsjabloon](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-m3.md) gebruikt M3 MI-programma’s. |
| [Infor LN](ln/README.md) | LN-factuur-API of goedgekeurde ION/BOD-stroom. | Bestaande leveranciers importeren; terugschrijven vanuit het portaal apart afspreken. |
| [Infor CSD](csd/README.md) | ION/BOD-stroom met afgesproken transformatie en ontvanger. | Bestaande vendors importeren; terugschrijven vanuit het portaal apart afspreken. |

**ERP → DocBits** importeert leveranciers, bestellingen en benodigde ontvangsten voor herkenning en matching. **DocBits → ERP** verstuurt facturen voor bestaande leveranciers. **Portaal → ERP** maakt stamgegevens aan of wijzigt deze via een aparte interface.

IDM slaat documenten op; ION transporteert berichten. Geen van beide bewijst op zichzelf dat het ERP een factuur heeft geaccepteerd. Gebruik de [LN- en CSD-checklist](integration-checklist.md).
