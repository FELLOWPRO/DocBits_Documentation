# Asystent i uprawnienia

[AI Table](README.md) · [Dane strukturalne w tabelach](structured-output.md)

## Asystent a tabela AI

W tabeli faktury widzisz numery produktów, a dokument nadal wymaga identyfikatora dostawcy. Jak sprawdzić, czego brakuje? Na ekranie weryfikacji otwórz **Asystenta** ikoną lampy obok przycisku **Zapisz**. Zapytaj, którego identyfikatora brakuje.

<figure><img src="../../../.gitbook/assets/ai-table-assistant-id-0102-pl.png" alt="Na pytanie, jakiego identyfikatora brakuje, asystent odpowiada „Identyfikator dostawcy”." width="520"><figcaption><p>Identyfikator dostawcy wskazuje firmę. Indeks w wierszu faktury oznacza produkt.</p></figcaption></figure>

Na karcie problemu wybierz **Przejdź do pola**. Przed wpisaniem wartości sprawdź nazwę pola w formularzu. Niektóre komunikaty diagnostyczne mogą być po angielsku, a nazwa sekcji w odpowiedzi może różnić się od nazwy na ekranie.

<figure><img src="../../../.gitbook/assets/ai-table-assistant-jump-0102-pl.png" alt="Karta obowiązkowego pola ID dostawcy z przyciskiem Przejdź do pola." width="520"><figcaption><p>Przycisk prowadzi do pustego pola na fakturze.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/ai-table-supplier-id-0102-pl.png" alt="Puste pole ID dostawcy w sekcji Szczegóły dostawcy." width="252"><figcaption><p>Sprawdź ID dostawcy w danych podstawowych firmy.</p></figcaption></figure>

**Jeśli błąd dotyczy wiersza tabeli**, poproś asystenta o wskazanie konkretnej komórki. Mając uprawnienia do edycji dokumentu, możesz też poprosić o wpisanie wartości lub dodanie wiersza. Dotyczy to zarówno karty **Wyodrębniona tabela AI**, jak i karty **Wyodrębniona tabela**. Możesz również zapytać *Czego jeszcze brakuje?* lub *Co mogę poprawić?*

**Jeśli chcesz zmienić sposób odczytu tabeli**, otwórz **Instrukcje dla sztucznej inteligencji** pod tabelą. Asystent nie zmienia instrukcji, dodatkowych kolumn, mapowania ani szkolenia. Wpisz instrukcję lub wybierz **Zasugeruj za pomocą Nexus**. Następnie wybierz **Przetestuj zmianę** i porównaj podgląd z fakturą.

* Jeśli zniknął numer zamówienia albo kod kupującego trafił do kolumny dostawcy, wybierz **Odrzuć** i sprawdź mapowanie.
* Jeśli wynik jest poprawny, wybierz **Zastosuj wynik do tego dokumentu** i zapisz dokument.
* Aby użyć reguły przy kolejnych dokumentach, wybierz **Zapisz jako szkolenie**. Sprawdź najpierw, czy masz do tego uprawnienia.

Administrator może zapytać *Czy AI jest poprawnie skonfigurowana?* i sprawdzić, jak odczyt tabeli współdziała z zapisanymi regułami.

### Zaproponuj regułę administratorowi

Jeśli na kolejnych fakturach od tej samej firmy brakuje identyfikatora dostawcy, warto sprawdzić regułę dopasowania. Inne przykłady to puste obowiązkowe pole adresu e-mail lub nieprawidłowy format daty.

1. Wybierz **Co mogę poprawić?** lub otwórz kartę problemu w asystencie.
2. Jeśli masz uprawnienia administratora, możesz zastosować dostępną zmianę. W przeciwnym razie wybierz opcję zgłoszenia ulepszenia, gdy pojawi się na karcie.
3. Po wysłaniu zobaczysz potwierdzenie. Jeśli ktoś zgłosił już tę samą sugestię, system doliczy Twoje zgłoszenie do istniejącego.
4. Sprawdź stan na karcie. Po rozpatrzeniu zobaczysz, czy administrator wdrożył propozycję, czy ją odrzucił. Jeśli podał uzasadnienie, pojawi się ono na karcie.

DocBits przygotowuje projekt reguły transformacji, walidacji lub wyszukiwania na podstawie wykrytego problemu. Każdy użytkownik może wysłać do 20 sugestii na godzinę.

{% hint style="warning" %}
Zgłoszenie dotyczy reguły pola. Nie zmieni instrukcji odczytu tabeli, mapowania kolumn ani szkolenia. Jeśli nie możesz zapisać szkolenia, popraw dokument i poproś administratora o zapisanie reguły na przykładzie faktury tego dostawcy. Zobacz [Kto co może](assistant-and-permissions.md#kto-co-moze).
{% endhint %}

**Jak administrator rozpatruje zgłoszenie**

Po otrzymaniu zadania i powiadomienia e-mail otwórz raport [Touchless Intelligence](../../../administration-and-setup/analytics-dashboard/touchless-intelligence/README.md). W sekcji **Otwarte ulepszenia** wybierz kartę **Otwarte**. Otwórz zgłoszenie i sprawdź, jakiego pola dotyczy. Rozpatrzone zgłoszenia znajdziesz na karcie **Historia**.

<figure><img src="../../../.gitbook/assets/ai-table-open-0102-pl.png" alt="Sekcja Otwarte ulepszenia z czterema otwartymi zgłoszeniami i kartą Historia."><figcaption><p>W tym przykładzie na rozpatrzenie czekają cztery zgłoszenia.</p></figcaption></figure>

* Jeśli widzisz prośbę o sprawdzenie zmiany w ustawieniach, najpierw sprawdź tam regułę. Gdy problem został już rozwiązany, wybierz **Odrzuć**, a następnie **Rozwiązano inaczej**. W notatce opisz zastosowane rozwiązanie.
* Jeśli zgłoszenie można zatwierdzić bezpośrednio, porównaj podgląd z przykładowymi dokumentami. Przy zatwierdzaniu zdecyduj, czy włączyć regułę od razu. Nieaktywną regułę możesz później włączyć na liście reguł.
* Jeśli odrzucasz propozycję, wybierz powód. Możesz dodać notatkę dla osób, które ją zgłosiły.

<figure><img src="../../../.gitbook/assets/ai-table-review-field-0102-pl.png" alt="Przycisk Odrzuć i zalecenie sprawdzenia zmiany w ustawieniach." width="532"><figcaption><p>W tym zgłoszeniu administrator musi sprawdzić zmianę ręcznie.</p></figcaption></figure>

## Kto co może

| Czynność | Kto może ją wykonać |
| --- | --- |
| Zmiana mapowania, usunięcie kolumny, formatowanie kwot, wybór źródła odczytu, testowanie i stosowanie zmian, edycja wierszy | Każdy, kto może edytować dokument |
| **Zapisz jako szkolenie** | Osoba z prawem do edycji dokumentu, chyba że organizacja ograniczyła tę czynność do administratorów |
| Dodanie nowej kolumny tabeli | Administratorzy |
| Zgłoszenie propozycji reguły w asystencie | Każdy, kto może otworzyć dokument i widzi opcję zgłoszenia |
| Zatwierdzenie lub odrzucenie sugestii | Administratorzy |
| **Wyjaśnij ekstrakcję** i **Porady dotyczące sztucznej inteligencji** | Użytkownicy z dostępem do modułu Panel analityczny |

W ustawieniach klasyfikacji i ekstrakcji przejdź do **Konfiguracji ekstrakcji tabeli**. Po włączeniu opcji **Zapisz zasady ekstrakcji (tylko administrator)** wyłącznie administrator organizacji może zapisywać reguły. Pozostałe osoby z prawem do edycji mogą nadal testować zmiany i stosować wynik do bieżącego dokumentu. Przy próbie zapisania szkolenia zobaczą komunikat o błędzie.

<figure><img src="../../../.gitbook/assets/ai-table-save-rules-0102-pl.png" alt="Wyłączona opcja Zapisz zasady ekstrakcji (tylko administrator)."><figcaption><p>W tym przykładzie ograniczenie jest wyłączone.</p></figcaption></figure>
