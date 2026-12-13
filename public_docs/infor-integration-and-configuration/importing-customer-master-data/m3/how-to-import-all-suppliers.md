# Jak zaimportować wszystkich dostawców

* [ ] Zaloguj się do środowiska InforOS i przejdź do aplikacji M3. Rekomendacja: Upewnij się, że masz uprawnienia administratora, aby móc uruchamiać wszystkie programy.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/6cf93500-2e90-4cfc-a9fb-5873e5dcb953.png)

* [ ] Uruchom program _**evs006**_. Naciśnij command + R, a zobaczysz otwartą kartę wyszukiwania i uruchamiania.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/f77b242e-eb2f-43b6-8a2e-03d264198e0c.png)

* [ ] Gdy _**evs006**_ jest otwarty, zobaczysz pustą tabelę. Wypełnij kolumny “BOD noun” i “Table”. Dla “BOD noun” wprowadź “SupplierPartyMaster”, a dla “Table” użyjemy tabeli dostawców M3 o nazwie “CIDMAS”.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/827a9dbb-c974-4da7-9bd3-f8e87adad60f.png)

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/e30c7b86-dcfb-41d2-bd32-447b60e4581b.png)

* [ ] Po wypełnieniu tych kolumn kliknij przycisk CREATE (na górnym pasku ekranu). Przejdziesz do następnego ekranu.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/30eee6b2-24ed-4e1f-8812-1304e7dede8e.png)

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/461b72d3-d576-4c92-95c2-d175183088af.png)

* [ ] Wypełnij pole “BOD Description” wartością SupplierPartyMaster.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/4dc345a8-8eca-4e03-800a-37a670f8792e.png)

* [ ] Kliknij Next (w lewym dolnym rogu ekranu).

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/315aa54b-f0bd-4057-a1ed-e476c9000725.png)

* [ ] Kliknij Next w tym oknie.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/c0ff3fe1-a393-43cc-96a5-3e0cb1d878b7.png)

* [ ] Gdy zobaczysz ten ekran z wypełnioną tabelą z BOD SupplierPartyMaster, kliknij prawym przyciskiem myszy na BOD i wybierz Related > Run.

![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/d819fdd5-5b4a-48ef-9412-f211c0d2355f.png)

* [ ] W kolejnym oknie wybierz “Sync” i Next.

Przed przejściem dalej sprawdź komunikat dostawcy · [Mapowanie BOD dostawcy](bod-mappings/supplier-bod-mapping.md)

Po zakończeniu wszystkich tych kroków aktywowałeś BOD do importu wszystkich dostawców z tabeli CIDMAS. Po kilku minutach powinieneś zobaczyć dostawców w DocBits.

**Powiązane instrukcje** · [M3](README.md) · [Mapowania pól](../field-mappings.md)
