---
description: >-
  Znajdź dostawcę, którego dokumenty są najczęściej poprawiane, i zamień
  powtarzającą się korektę w przetestowaną regułę.
---

# Ulepszanie dostawcy

Jeśli u tego samego dostawcy ciągle poprawiane jest to samo pole, może to robić reguła. Asystent ustawień znajduje takie korekty, proponuje regułę i testuje ją na wcześniejszych dokumentach, zanim ją włączysz.

## Zanim zaczniesz

* Masz uprawnienia administratora swojej organizacji.
* Istnieje co najmniej 10 zakończonych dokumentów dostawcy z ostatnich 60 dni, a co najmniej 5 z nich poprawiono.

## Otwieranie optymalizacji dostawców

Otwórz Asystenta ustawień i wpisz `/suppliers` albo zapytaj na przykład „Który dostawca powoduje najwięcej korekt?” i kliknij **Znajdź dostawcę z największą liczbą korekt**.

## Przykład: zawsze brakuje warunku płatności

### 1. Wybór dostawcy

Lista pokazuje dostawców z największą liczbą korekt z ostatnich 60 dni. W przykładzie wszystkie 12 korekt dotyczy _Musterlieferant GmbH_. Kliknij **Pokaż przyczyny**.

<figure><img src="../../../.gitbook/assets/flow-supplier-list-20261224-pl.png" alt="Korekty według dostawcy z Musterlieferant GmbH, 12 korekt w 12 dokumentach"><figcaption><p>Dostawca z największą liczbą korekt jest na górze.</p></figcaption></figure>

### 2. Zapoznanie się z proponowaną regułą

Asystent pokazuje pola poprawiane najczęściej. Tutaj ktoś w każdej fakturze wpisał _30 days net_ jako **Payment Terms**. Korekty mają stały wzorzec, dlatego asystent proponuje regułę. Dotyczy ona tylko tego dostawcy.

<figure><img src="../../../.gitbook/assets/flow-supplier-rule-20261224-pl.png" alt="Proponowana reguła: ustaw Payment Terms na 30 days net, tylko dla tego dostawcy, z testem na wcześniejszych dokumentach"><figcaption><p>Proponowana reguła i jej test.</p></figcaption></figure>

Jeśli nie ma stałego wzorca, asystent informuje o tym i niczego nie proponuje.

### 3. Sprawdzenie testu

Asystent stosuje regułę do wcześniejszych dokumentów, nie zmieniając ich, i liczy, ile z nich byłoby lepszych, bez zmian lub gorszych.

**Gorzej** oznacza, że reguła zastąpiłaby poprawną wartość. Obejrzyj każdy z tych dokumentów i zaznacz **Ten dokument został przeze mnie obejrzany**. Dopiero wtedy możesz włączyć regułę.

### 4. Włączenie reguły

Kliknij **Utwórz regułę i włącz ją**. Jeśli reguły dla tego typu dokumentu były wyłączone, również zostaną włączone. Asystent informuje, które inne reguły zaczną przez to działać.

<figure><img src="../../../.gitbook/assets/flow-supplier-active-20261224-pl.png" alt="Reguły utworzone tutaj z nową regułą i przyciskiem Cofnij"><figcaption><p>Reguła jest aktywna.</p></figcaption></figure>

W sekcji **Reguły utworzone tutaj** zobaczysz później, jak często pole było poprawiane wcześniej i od tego czasu. Potrzeba do tego co najmniej 10 zakończonych dokumentów po uruchomieniu.

## Wycofanie reguły

Kliknij **Cofnij** obok reguły. Reguła zostanie wyłączona. Dokumenty już przetworzone pozostają bez zmian.

## Jeśli nie ma propozycji

| Komunikat | Co oznacza |
|---|---|
| Zakończone dokumenty: … | Reguła wymaga co najmniej 10 zakończonych dokumentów dostawcy. Dokumenty zakończone niedawno są liczone nieco później. |
| DocBits nie odczytuje tego dostawcy niezawodnie | Reguły nie dałoby się ograniczyć do tego dostawcy. Najpierw sprawdź numer i nazwę dostawcy. |
| Korekty nie mają stałego wzorca | Mimo to możesz samodzielnie utworzyć regułę przez **Otwórz reguły**. |

## Powiązane strony

* [Asystent ustawień: co potrafi czat](settings-assistant-chat.md)
