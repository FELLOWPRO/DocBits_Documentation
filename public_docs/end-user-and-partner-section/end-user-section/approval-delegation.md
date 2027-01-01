# Zastępstwo przy zatwierdzaniu

> **Zapowiedź · Dostępność w V2612 wymaga potwierdzenia**

Podczas Twojej nieobecności inna osoba może zatwierdzać dokumenty w Twoim imieniu. Dokumenty pozostają przypisane do Ciebie. Nadal możesz zatwierdzać je samodzielnie.

## Przykład urlopu

Wybierz okres od poniedziałku do piątku. Zastępca może zatwierdzać także w piątek. Uprawnienie wygasa w sobotę. Jeśli wracasz w czwartek, odwołaj zastępstwo w kalendarzu i sprawdź zatwierdzenia w historii.

## Jak otworzyć listę zastępstw

Na pasku bocznym wybierz **Delegacje**, aby przejść bezpośrednio do strony **Moja delegacja**. Kierownicy zespołów i administratorzy widzą w grupie **Delegacje** dwie pozycje, **Moja delegacja** i **Mój zespół**. Gdy pasek boczny jest zwinięty, jedna ikona otwiera podmenu.

Wyszukaj strony dostępne dla Twojej roli za pomocą zapytania `/sitemap?q=Vertretung`. Jeśli brakuje tej pozycji, zapytaj administratora organizacji, czy funkcja jest włączona.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-menu-entry-de.png" alt="Zastępstwa na zwiniętym pasku bocznym z otwartym podmenu" width="282"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/approval-delegation/delegation-cal-dec26-pl.png" alt="Moje zastępstwa w grudniu. Kolumny pokazują dni od poniedziałku do niedzieli. Kliknij pasek, aby zobaczyć szczegóły."><figcaption><p>Moje zastępstwa w grudniu. Kolumny pokazują dni od poniedziałku do niedzieli. Kliknij pasek, aby zobaczyć szczegóły.</p></figcaption></figure>

## Planowanie zastępstwa na czas swojej nieobecności

1. Na stronie **Moja delegacja** wybierz przycisk **Skonfiguruj delegację**. Pole **Osoba reprezentowana** ma stałą wartość **Ty**.
2. W polu **Okres** wybierz dokładnie jeden okres. Obejmuje on pełne dni we wskazanej strefie czasowej, łącznie z ostatnim dniem. Aby dodać kolejny okres, ponownie otwórz okno dialogowe.
3. W polu **Delegat** wyszukaj osobę po imieniu lub nazwisku i wybierz kogoś, kto jest dostępny.
4. Sprawdź podgląd. Tylko jeśli okres obejmuje dzisiejszy dzień, wskaźnik **Aktualnie otwarte: N** podaje liczbę spraw oczekujących obecnie na zatwierdzenie. Jeśli wynosi ona zero, liczba się nie pojawia. Dla przyszłych okresów nie ma prognoz.
5. Wybierz **Zastępca ratownika**. Zastępstwo kończy się automatycznie po upływie ostatniego dnia.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-dialog-preview-de.png" alt="Nowe zastępstwo z włączonym powiadomieniem e-mail" width="800"><figcaption></figcaption></figure>

Każdego dnia może Cię zastępować tylko jedna osoba. Jeśli okresy się pokrywają i istniejąca reguła jest dostępna, DocBits wyświetla imię i nazwisko zastępcy oraz okres zastępstwa. Wybierz **Otwórz istniejącą delegację** lub zmień daty.

### Powiadomienia i komentarze

Na stronie **Moja delegacja** znajdziesz kartę **Powiadomienia**. Kropka na pasku bocznym sygnalizuje nieprzeczytane powiadomienia. Zastępstwa nie mają osobnej ikony dzwonka.

{% hint style="info" %}
Aby powiadomić zastępcę e-mailem, włącz tę opcję przed zapisem. Domyślnie jest wyłączona. Zastępca otrzyma wiadomość po zapisaniu i przypomnienie pierwszego dnia. Obie wiadomości mogą zawierać Twoją notatkę. Jeśli zastępstwo zaczyna się dzisiaj, obie wiadomości mogą dotrzeć dzisiaj.
{% endhint %}

### Zmiana lub odwołanie zastępstwa

Otwórz wpis w kalendarzu. Wybierz **Edytuj zastępcę**, aby zmienić okres. Jeśli wracasz wcześniej, wybierz **Odwołać zastępcę**. Regułą mogą zarządzać osoba zastępowana, obecny kierownik jej zespołu oraz administratorzy organizacji. Zastępca nie może zmienić ani odwołać zastępstwa.

## Zatwierdzanie w imieniu innych osób

{% hint style="info" %}
Najedź na pomarańczową ikonę zastępstwa na pulpicie, aby sprawdzić, kogo zastępujesz. Kliknij, aby wyświetlić tylko oczekujące zatwierdzenia, które możesz obsłużyć w imieniu tych osób. Kliknij ponownie, aby wyłączyć filtr. Jeśli wszystkie zastępstwa rozpoczną się później, ikona jest szara. Kliknij ją, aby przefiltrować listę na pulpicie. Lista pozostanie pusta do początku pierwszego zastępstwa. Zastępstwami możesz zarządzać w menu bocznym.
{% endhint %}

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-inbox-for-others-de.png" alt="Pulpit z filtrem dla dwóch zastępowanych osób" width="800"><figcaption></figcaption></figure>

1. Otwórz dokument na własnym koncie. Sprawdź w formularzu zatwierdzania, w czyim imieniu i na którym poziomie działasz.
2. Sprawdź dokument. W ramach zastępstwa dostępne są tylko działania **Zatwierdzić** i **Zatwierdź i popraw**. Opcje **Odrzucić**, **Trzymać** i **Odrzuć i popraw** są wykluczone.
3. Sprawdź historię zatwierdzania. Wskazuje ona Ciebie jako osobę podejmującą decyzję i pokazuje, w czyim imieniu zatwierdzono dokument.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-history-de.png" alt="Historia zatwierdzania z zastępcą i osobą zastępowaną" width="521"><figcaption></figcaption></figure>

### Kiedy zastępstwo nie ma zastosowania

* Można delegować tylko kroki przypisane indywidualnie. Krok grupowy pozostaje przypisany do grupy, nawet jeśli wskazano dodatkowo konkretną osobę.
* Osoba zastępowana musi mieć prawo do samodzielnego zatwierdzenia kroku. Potrzebujesz uprawnień do tego samego poziomu i typu dokumentu. Nie możesz przekazać zastępstwa kolejnej osobie.
* Serwer sprawdza, czy przestrzegana jest **zasada „czterech oczu”**. Jeśli w tej samej rundzie zatwierdzania dokumentu zapadła już Twoja decyzja, nie możesz zatwierdzić kolejnego kroku w zastępstwie. Po zatwierdzeniu kroku w zastępstwie nie możesz też w tej rundzie podejmować decyzji we własnym imieniu.
* Jeśli serwer nie może sprawdzić limitu kwoty lub waluty, nie zezwala na zatwierdzanie w zastępstwie. Obecnie serwer nie odczytuje tych wartości w chwili podejmowania decyzji. Reguły z takim ograniczeniem nie obejmują więc **żadnego dokumentu**.

{% hint style="warning" %}
W widoku zapisanym w pamięci podręcznej nowe zastępstwo może się pojawić dopiero po wygaśnięciu ważności danych w tej pamięci. Odśwież wtedy widok. Nie potwierdzono stałego czasu oczekiwania.
{% endhint %}

## Wyznaczanie zastępcy członka zespołu

1. Otwórz **Delegacje > Mój zespół > Kalendarz**. Kierownicy zespołów widzą swoją gałąź hierarchii, a administratorzy organizacji widzą całą organizację. Kalendarz obejmuje cztery tygodnie.
2. Wyszukaj osobę po imieniu lub nazwisku albo wybierz kierownika w polu **Zakres**. Kalendarz pokaże wtedy gałąź tego kierownika. Użyj filtra **Status**, aby wyświetlić na przykład osoby z zastępcą lub bez zastępcy.
3. W wierszu danej osoby wybierz pierwszy dzień. Określ okres i wybierz zastępcę. Wybierz **Aktywuj teraz** lub, jeśli zastępstwo ma się rozpocząć później, **Harmonogram na …**.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-team-calendar-de.png" alt="Czterotygodniowy kalendarz zespołu z filtrami zakresu i statusu" width="800"><figcaption></figcaption></figure>

{% hint style="warning" %}
**Bez zastępcy** nie oznacza automatycznie **Odkryto dzisiaj**. Brak zastępstwa jest sygnalizowany tylko wtedy, gdy potwierdzono dzisiejszą nieobecność danej osoby i nie ma ona faktycznego zastępstwa. W środowisku produkcyjnym nie podłączono obecnie żadnego źródła danych o nieobecnościach. Bez tych danych widok nieobecności bez zastępstwa nie pokazuje żadnych przypadków. Samodzielnie sprawdź w kalendarzu znane nieobecności.
{% endhint %}

## Konfigurowanie zastępstw w organizacji

Tylko administratorzy organizacji mogą włączać i wyłączać tę funkcję. Domyślnie jest wyłączona.

1. Otwórz **Ustawienia > Informacje o firmie**.
2. Rozwiń sekcję **Delegacja w procesie zatwierdzania** i włącz opcję **Włącz delegacje**.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-admin-switch-pl.png" alt="Przełącznik zastępstw w informacjach o firmie" width="800"><figcaption></figcaption></figure>

Po wyłączeniu funkcji znikają pozycje menu i strony. Zapisane reguły pozostają zachowane. DocBits znów sprawdza zatwierdzenia tak jak przed włączeniem funkcji. Nikt nie może już zatwierdzać dokumentów w zastępstwie.

### Edycja hierarchii na schemacie organizacyjnym

Jako administrator organizacji otwórz **Delegacje > Mój zespół > Schemat organizacyjny > Karty**. Przypisanie pozwala kierownikowi zarządzać zastępstwami we własnym zespole. Nie daje dostępu do dokumentów ani uprawnień do zatwierdzania.

Jeśli organizacja włączyła asystenta ustawień, jako administrator organizacji możesz go otworzyć w widoku swoich zastępstw, w widoku zespołu i na schemacie organizacyjnym. Zapytaj, jak przypisać przełożonego, skorzystać z sugestii grup lub zaimportować plik CSV. Zmiany na schemacie wprowadzasz samodzielnie.

* **Umieszczanie karty.** Przeciągnij osobę z listy **Bez menedżera** na wolne miejsce na schemacie organizacyjnym. Przesuń kartę w wybrane miejsce. Przeglądarka zapamięta położenie dla Twojego konta i organizacji. Aby zapisać zależność służbową w zespole, upuść kartę na karcie przełożonego.
* **Tworzenie połączenia.** Przeciągnij linię od dolnego punktu połączenia na karcie kierownika do górnego punktu na karcie członka zespołu. Możesz też zacząć u góry karty członka zespołu i przeciągnąć linię do kierownika.
* **Usuwanie połączenia.** Kliknij linię, a następnie **×**. Aby przywrócić połączenie, wybierz **Anulować**.
* **Przypisywanie osób.** Przeciągnij osobę z listy **Bez menedżera** na kartę kierownika. Aby przypisać kilka osób, zaznacz ich imiona i nazwiska, wybierz **Przypisz wybór** i wyszukaj kierownika.

DocBits odrzuca przypisania, które tworzą cykl, przekraczają maksymalną głębokość hierarchii lub przydzielają jednej osobie kilku bezpośrednich przełożonych. Na początek możesz skorzystać z opcji **Importuj CSV** i **Zaproponuj z grup** w sekcji **Załóż organizację**. Sprawdź przypisania przed ich zastosowaniem.

<figure><img src="../../.gitbook/assets/approval-delegation/delegation-org-dec26-pl.png" alt="Linie na schemacie mojego zespołu pokazują, kto komu podlega. Po lewej stronie widać osoby bez przypisanego przełożonego."><figcaption><p>Linie na schemacie mojego zespołu pokazują, kto komu podlega. Po lewej stronie widać osoby bez przypisanego przełożonego.</p></figcaption></figure>

## Powiązane strony

* [Zatwierdź lub odrzuć fakturę](approve-or-reject-invoices.md)
* [Konfiguruj i testuj zatwierdzenia faktur](../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)
* [Opcje Konfiguracji Użytkownika](user-configuration-options.md)