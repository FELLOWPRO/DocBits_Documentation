# Portal dostawców i Infor CSD

[Integracja faktur Infor CSD](../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md) korzysta z istniejących dostawców. Import danych do DocBits lub wysłanie faktury nie tworzy ani nie zmienia rekordu dostawcy w ERP z portalu.

## Zakres standardowego szablonu

[Szablon M3](export-configuration-for-supplier-portal-for-m3.md) używa programów MI, np. `CRS620MI`, oraz operacji M3. Nie stanowi gotowego mapowania tworzenia lub aktualizacji dostawców w CSD. Inny URL lub mapowanie faktur nie zastępuje interfejsu dostawców.

## Zdefiniowanie zapisu w ERP

Udokumentuj i zatwierdź:

1. Firmę docelową, transport i obsługiwane operacje tworzenia/aktualizacji.
2. Status zatwierdzenia portalu uruchamiający zapis oraz obsługę późniejszych zmian.
3. Mapowanie wymaganych identyfikatorów, nazwy, adresów, kontaktów, podatków i płatności.
4. System nadający identyfikator, reguły duplikatów i rozróżnienie tworzenia od aktualizacji.
5. Odpowiedź ERP, zapis identyfikatora i uzgodnienie z normalnym importem.
6. Błędy, odpowiedzialność za naprawę i wpływ nieudanego zapisu na zatwierdzenie.

Poza produkcją sprawdź utworzenie, późniejszą zmianę oraz odrzucenie. Porównaj rekord ERP i dostawcę DocBits. Dopóki interfejs nie zostanie uzgodniony i zweryfikowany, utrzymuj dostawcę w ERP i importuj go do DocBits.
