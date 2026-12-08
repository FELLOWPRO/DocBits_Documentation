# Eksport do Infor

DocBits wymienia dane z Infor M3, LN i CSD. Przed konfiguracją wybierz ERP i kierunek przepływu.

| ERP | Faktury | Dostawcy |
| --- | --- | --- |
| M3 | API M3 lub zatwierdzony przepływ ION/BOD. | [Szablon portalu M3](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-m3.md) korzysta z programów MI systemu M3. |
| [Infor LN](ln/README.md) | API faktur LN lub zatwierdzony przepływ ION/BOD. | Import istniejących dostawców; zapis z portalu należy uzgodnić osobno. |
| [Infor CSD](csd/README.md) | ION/BOD z uzgodnioną transformacją i odbiorcą. | Import istniejących vendorów; zapis z portalu należy uzgodnić osobno. |

**ERP → DocBits** importuje dostawców, zamówienia i wymagane przyjęcia do rozpoznawania i dopasowania. **DocBits → ERP** wysyła faktury dla istniejących dostawców. **Portal → ERP** tworzy lub zmienia dane podstawowe przez osobny interfejs.

IDM przechowuje dokumenty, a ION przesyła komunikaty. Żaden z tych wyników sam w sobie nie potwierdza przyjęcia faktury w ERP. Użyj [listy kontrolnej LN i CSD](integration-checklist.md).
