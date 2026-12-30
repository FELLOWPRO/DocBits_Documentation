---
description: >-
  Sprawdź, dlaczego dokumenty nie zostały wyeksportowane, usuń przyczynę raz
  i wyślij dokumenty ponownie, nie wysyłając żadnego dwa razy.
---

# Ratowanie nieudanych eksportów

Gdy system docelowy eksportu zmieni się lub jest niedostępny, wiele dokumentów nie zostaje wysłanych z tego samego powodu. Asystent ustawień grupuje je według przyczyny, więc usuwasz ją tylko raz. Potem wysyłasz jeden dokument jako test, a dopiero później pozostałe.

## Zanim zaczniesz

* Masz uprawnienia administratora swojej organizacji.
* Możesz wyszukiwać dokumenty w swoim ERP. Przy niektórych przyczynach tylko ERP wie, czy dokument dotarł.

## Otwieranie ratowania eksportów

Otwórz Asystenta ustawień i wpisz `/export` albo zapytaj na przykład „Dlaczego moje eksporty nie powiodły się w nocy?” i kliknij **Uratuj nieudane eksporty** pod odpowiedzią.

## Przykład: adres systemu docelowego jest błędny

W firmie demonstracyjnej 12 faktur nie zostało wyeksportowanych do systemu docelowego _ERP invoices_.

### 1. Sprawdzenie przyczyn

Asystent pokazuje nieudane eksporty z okresu **Od wczorajszego wieczora**. Możesz przełączyć widok na ostatnie 24 godziny lub ostatnie 7 dni. W przykładzie wszystkie 12 faktur ma jedną przyczynę: **Nie znaleziono systemu docelowego**. Poniżej widać komunikat systemu docelowego.

<figure><img src="../../../.gitbook/assets/flow-rescue-causes-20261224-pl.png" alt="Ratowanie eksportów z 12 niewyeksportowanymi dokumentami i jedną przyczyną: Nie znaleziono systemu docelowego"><figcaption><p>Dwanaście dokumentów, jedna przyczyna.</p></figcaption></figure>

### 2. Usunięcie przyczyny

Kliknij **Zobacz tę przyczynę**. Asystent mówi, co sprawdzić. Tutaj jest to adres systemu docelowego: kliknij **Otwórz ustawienia eksportu**, popraw adres i zapisz.

<figure><img src="../../../.gitbook/assets/flow-rescue-cause-20261224-pl.png" alt="Szczegóły przyczyny z radą, aby sprawdzić adres, przyciskiem Otwórz ustawienia eksportu i listą dokumentów"><figcaption><p>Rada zależy od przyczyny.</p></figcaption></figure>

### 3. Wysłanie jednego dokumentu jako testu

Kliknij **Przygotuj listę**, a następnie **Wyślij jeden dokument jako test**. Pozostałe dokumenty czekają. Jeśli dokument testowy się nie powiedzie, nic więcej nie zostało wysłane.

<figure><img src="../../../.gitbook/assets/flow-rescue-test-20261224-pl.png" alt="Lista po teście: część dokumentów wysłano, pozostałe czekają"><figcaption><p>Test został wysłany, pozostałe dokumenty czekają.</p></figcaption></figure>

### 4. Wysłanie pozostałych

Kliknij **Wyślij pozostałe (…)**. Widzisz wynik każdego dokumentu i w każdej chwili możesz wstrzymać wysyłanie. Po trzech błędach z rzędu asystent zatrzymuje się sam. Gdy wszystkie dokumenty zostaną wysłane, zobaczysz **Zakończono. Nic już nie oczekuje.**

## Dlaczego niektóre dokumenty trzeba sprawdzić w ERP

Jeśli system docelowy wyraźnie odrzucił dokument, nic nie dotarło i dokument można wysłać ponownie. We wszystkich innych przypadkach część lub cały dokument może już być w ERP. Ponowne wysłanie mogłoby zaksięgować go dwa razy.

Asystent wstrzymuje te dokumenty. Wyszukaj każdy z nich w ERP i zaznacz **… nie znajduje się w ERP** tylko wtedy, gdy naprawdę go brakuje.

{% hint style="warning" %}
Nigdy nie zaznaczaj dokumentu, którego nie sprawdzono. DocBits wie, co wysłał, ale nie wie, co zaksięgował ERP.
{% endhint %}

## Przyczyny

| Przyczyna | Co zrobić |
|---|---|
| **System docelowy odrzucił dane** | Przeczytaj komunikat i popraw mapowanie lub pole w dokumencie. |
| **Logowanie do systemu docelowego nie powiodło się** | Odnów dane logowania w ustawieniach eksportu. |
| **Nie znaleziono systemu docelowego** | Sprawdź adres lub folder w ustawieniach eksportu. |
| **Dokument może już być w systemie ERP** | Wyszukaj go w ERP. Jeśli tam jest, nie wysyłaj go ponownie. |
| **System docelowy nie odpowiedział** | Dokument mógł dotrzeć. Najpierw sprawdź w ERP. |
| **System ERP zgłosił błąd** | Część mogła zostać zaksięgowana. Najpierw sprawdź w ERP. |

## Warto wiedzieć

* Lista mieści do 200 dokumentów. Potem wczytaj przyczyny ponownie dla pozostałych.
* Przygotowana lista jest ważna przez dwie godziny.
* Dokument, który w międzyczasie wyeksportowano lub zmieniono, jest pomijany.

## Powiązane strony

* [Asystent ustawień: co potrafi czat](settings-assistant-chat.md)
* [Go-live krok po kroku](go-live-step-by-step.md)
