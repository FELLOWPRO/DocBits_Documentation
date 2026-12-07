---
description: >-
  Jak znaleźć i utworzyć klucze API, które dają innym systemom dostęp do DocBits
---

# Zarządzanie kluczami API

Klucz API pozwala innemu systemowi — Twojemu ERP, skryptowi albo aplikacji partnera — rozmawiać z DocBits bez logowania się użytkownika. Twoja organizacja może mieć tyle kluczy, ile potrzebujesz, a każdy z nich jest zarządzany osobno: nadaj mu własną nazwę, zdecyduj, czy ma wygasać, i unieważnij go pojedynczo, jeśli kiedykolwiek zostanie ujawniony.

Ponieważ każda integracja może mieć własny klucz, możesz wyłączyć jeden bez zakłócania pozostałych.

## Otwieranie zarządzania kluczami API

Przejdź do **Settings → System & Administration → Integration & SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t020-pl.png" alt="Dostęp do zarządzania kluczami API."><figcaption><p>Dostęp do zarządzania kluczami API.</p></figcaption></figure>

Sekcja **API Key** na górze strony wymienia każdy klucz, jaki ma Twoja organizacja.

<figure><img src="../../../../.gitbook/assets/prior-t017-pl.png" alt="Lista kluczy API; klucze i powiązane nazwy są ukryte."><figcaption><p>Lista kluczy API; klucze i powiązane nazwy są ukryte.</p></figcaption></figure>

## Jak czytać listę

<figure><img src="../../../../.gitbook/assets/s150-api-key-list-row-pl.png" alt="Lista kluczy API; klucze i dane kont są ukryte."><figcaption><p>Lista kluczy API; klucze i dane kont są ukryte.</p></figcaption></figure>

| Kolumna | Co oznacza |
| --- | --- |
| **Key** | Kilka pierwszych znaków klucza, po których następuje `****`. Ikona kopiowania obok kopiuje ten widoczny prefiks, a nie cały klucz. Reszta nigdy nie jest pokazywana ponownie po utworzeniu — zobacz [Tworzenie klucza API](#tworzenie-klucza-api). |
| **Name** | Nazwa nadana kluczowi, a pod nią jego opis. |
| **Expires** | Data, w której klucz przestaje działać, albo **Never**, jeśli nie ustawiono żadnej. |
| **Last Used** | Kiedy ostatnio nadeszło żądanie z tym kluczem. **Never used** oznacza, że żaden system jeszcze go nie użył — przydatne do wychwytywania kluczy, które można bezpiecznie usunąć. |
| **Status** | **Active** oznacza, że klucz działa. Unieważniony klucz jest wyłączony na stałe. |
| **Actions** | Menu z trzema kropkami: **Edit** zmienia nazwę i opis, **Revoke** wyłącza klucz na stałe, a **Delete** usuwa klucz, który został już unieważniony. |

Jeśli masz więcej kluczy, niż mieści się na jednej stronie, użyj elementów stronicowania na dole listy.

{% hint style="info" %}
**Last Used** to najszybszy sposób na znalezienie kluczy, których już nikt nie potrzebuje. Klucz, który nigdy nie był używany albo nie był używany od miesięcy, to dobry kandydat do unieważnienia.
{% endhint %}

## Tworzenie klucza API

1. Kliknij **+ Create API Key** w prawym górnym rogu sekcji API Keys.
2. Wypełnij okno dialogowe:

<figure><img src="../../../../.gitbook/assets/prior-t018-pl.png" alt="Okno tworzenia klucza API przed zapisaniem."><figcaption><p>Okno tworzenia klucza API przed zapisaniem.</p></figcaption></figure>

| Pole | Co wpisać |
| --- | --- |
| **Key Name** | Wymagane. Nazwij go od systemu, który będzie go używać — `M3 Production`, `Invoice Import Script` — żebyś później wiedział, do której integracji należy dany klucz. |
| **Description** | Opcjonalne. Miejsce na notatkę o tym, do czego służy klucz albo kto go skonfigurował. |
| **Expiration** | Wybierz datę wygaśnięcia albo zostaw **Never expires**. Data wygaśnięcia to bezpieczniejszy wybór: klucz wycofa się sam, jeśli o integracji kiedyś się zapomni. |

3. Kliknij **Create**. DocBits pokaże Ci nowy klucz jednorazowo, w oknie z ikoną kopiowania.
4. Skopiuj klucz ikoną kopiowania i wklej go prosto do systemu, który będzie go używać, albo do swojego menedżera haseł.
5. Zaznacz **I have copied and saved this key** i kliknij **Done**.

{% hint style="danger" %}
**Pełny klucz jest pokazywany tylko raz.** DocBits zapisuje jednokierunkowy skrót klucza i krótki prefiks identyfikacyjny. Ani Twoi administratorzy, ani pomoc techniczna DocBits nie mogą odzyskać pełnego oryginalnego klucza z tego skrótu. Jeśli go utracisz, unieważnij klucz i utwórz nowy.
{% endhint %}

Traktuj klucz jak hasło. Każdy, kto go ma, może działać na dokumentach i danych Twojej organizacji.

Informacje o haszowaniu haseł, TLS, widoczności dla dostawcy oraz o różnicy między kluczami DocBits a danymi uwierzytelniającymi połączonych systemów znajdziesz w [Bezpieczne przechowywanie danych uwierzytelniających](../../../../security/secure-storage-of-credentials.md).

## Unieważnianie lub usuwanie klucza

* **Revoke** klucz, gdy tylko zostanie ujawniony lub integracja zostanie wycofana. DocBits prosi o potwierdzenie i ostrzega, że *this action cannot be undone*; klucz przestaje działać natychmiast.
* **Delete** jest dostępne tylko dla kluczy, które zostały unieważnione. Usuwa klucz z listy na stałe i nie można tego cofnąć.
* Po unieważnieniu klucza utwórz nowy i zaktualizuj integrację, która go używała. Używaj jednego klucza na system i wymieniaj klucze regularnie, tworząc najpierw nowy klucz, a dopiero potem unieważniając stary.
