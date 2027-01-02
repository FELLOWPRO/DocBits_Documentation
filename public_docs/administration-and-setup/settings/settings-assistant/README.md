# Settings Assistant

**Settings Assistant** to panel czatu w obszarze Settings. Zadajesz pytanie zwykłym językiem, a asystent odczytuje konfigurację Twojej organizacji, odpowiada i zabiera Cię prosto do właściwego ustawienia. Może też ostrzec Cię, gdy coś w Twojej konfiguracji przestało działać, i, po Twoim potwierdzeniu, zmienić ustawienie za Ciebie. Znajduje również pasującą stronę pomocy na docs.docbits.com.

Najbardziej pomaga, gdy wiesz, **co** chcesz osiągnąć („przestań dzielić dokumenty według kodów kreskowych"), ale nie wiesz, **gdzie** jest ustawienie, albo gdy zastanawiasz się, **dlaczego** coś się nie dzieje („Dlaczego PO matching nie jest aktywny?").

<figure><img src="../../../.gitbook/assets/settings-assistant-panel-open-pl.png" alt="Panel Settings Assistant po prawej stronie obszaru Settings z powitaniem dla bieżącej strony, trzema przykładowymi pytaniami i polem pytania"><figcaption><p>Settings Assistant na stronie Company Information: powitanie dla bieżącej strony, trzy przykładowe pytania i pole pytania.</p></figcaption></figure>

O tym, o co możesz pytać i co asystent może zmienić, mówi strona [Settings Assistant: co potrafi czat](settings-assistant-chat.md).

## Kto może z niego korzystać

* **Administrator organizacji** włącza lub wyłącza asystenta dla całej organizacji. Domyślnie jest **wyłączony**.
* Po włączeniu każdy administrator, który może otworzyć **Settings**, może pokazać lub ukryć panel dla siebie.
* Zmiany (zastosowanie rekomendacji, wyłączenie lub usunięcie połączenia importu, utworzenie reguły) są ograniczone do **administratorów organizacji**. Inni użytkownicy dostają komunikat _Available to administrators only._

## Włączenie

1. Przejdź do **Settings → Organization & Access → Company Information**.
2. Otwórz sekcję **Assistants**.
3. Włącz **Enable the settings assistant**.

<figure><img src="../../../.gitbook/assets/settings-assistant-org-switch-pl.png" alt="Sekcja Assistants w Company Information z przełącznikami asystenta ustawień, asystenta walidacji i lektora wyjaśnień"><figcaption><p>Sekcja Assistants. Asystent ustawień ma własny przełącznik; asystent walidacji i lektor wyjaśnień to osobne funkcje.</p></figcaption></figure>

Krótki komunikat potwierdza **Settings assistant enabled**. Dopóki przełącznik jest wyłączony, panel i jego przycisk nie pojawiają się nigdzie.

{% hint style="warning" %}
**Validation assistant** w tej samej sekcji to inna funkcja. Wyjaśnia pola blokujące wewnątrz dokumentu i nie może zmienić żadnego ustawienia. Przełączenie jednego z dwóch nie wpływa na drugi.
{% endhint %}

## Otwieranie i zamykanie panelu

Na każdej stronie obszaru Settings mały **przycisk z lampą dżina** obok pola wyszukiwania ustawień pokazuje lub ukrywa asystenta.

<figure><img src="../../../.gitbook/assets/settings-assistant-in-company-settings-pl.png" alt="Strona Company Information w Settings z nawigacją ustawień po lewej, stroną pośrodku i panelem Settings Assistant po prawej"><figcaption><p>Asystent znajduje się po prawej stronie każdej strony Settings. Przycisk do jego pokazywania i ukrywania to ikona lampy obok <strong>Search Settings</strong> u góry nawigacji.</p></figcaption></figure>

* Panel zapamiętuje Twój wybór dla każdego użytkownika.
* Na szerokim ekranie (1280 pikseli i więcej) znajduje się obok strony, a jego krawędź można przeciągnąć, aby zmienić szerokość. Na wąskim ekranie otwiera się jako nakładka; zamyka ją **Esc** lub kliknięcie poza nią.
* **New chat** (ikona dymka w nagłówku) czyści rozmowę. Rozmowa przetrwa ponowne załadowanie strony, ale nie zamkniętą kartę przeglądarki.

## Zadaj pierwsze pytanie

1. Otwórz **Settings** i przejdź do obszaru, w którym potrzebujesz pomocy. Jeśli panel jest ukryty, wybierz przycisk lampy.
2. Kliknij jedno z trzech sugerowanych pytań dla bieżącej strony albo napisz własne pytanie i naciśnij **Enter**. Na przykład: „Gdzie mogę zmienić reguły walidacji faktur?"
3. Przeczytaj odpowiedź. Użyj **Open setting**, aby przejść do ustawienia, albo linku do dokumentacji, aby poznać pełną procedurę.

Wspomnij o ustawieniu lub zadaniu, które chcesz wykonać. Jeśli odpowiedź nie ma użytecznego źródła, sformułuj pytanie bardziej szczegółowo lub przeszukaj bezpośrednio [dokumentację DocBits](https://docs.docbits.com/polish).

## Co wie asystent

* **Twoja konfiguracja.** Odczytuje ustawienia Twojej organizacji, aby odpowiadać na pytania takie jak „Czy import e-mail jest u nas aktywny?". Nie odczytuje treści przesłanych faktur ani innych dokumentów biznesowych. Aby je przeszukiwać, użyj [Fulltext Search](../document-processing/module/fulltext-search.md).
* **Publiczne strony pomocy.** Linki do dokumentacji prowadzą do docs.docbits.com. Wyszukiwanie dokumentacji korzysta ze stron pomocy w języku **angielskim** i **niemieckim**; gdy interfejs DocBits używa innego języka, asystent wraca do wyników angielskich, a podlinkowana strona pokazuje własny język. Nowo opublikowana strona może pojawić się w asystencie z krótkim opóźnieniem.

## Rozwiązywanie problemów

| Problem | Przyczyna i rozwiązanie |
|---|---|
| W obszarze Settings nie ma przycisku lampy | Przełącznik organizacji jest wyłączony. Administrator organizacji włącza go w **Company Information → Assistants**. |
| W Company Information brakuje sekcji **Assistants** | Widzą ją tylko administratorzy organizacji. |
| Panel pokazuje **The assistant is being set up** | Funkcja nie jest jeszcze dostępna w Twoim środowisku. |
| Panel jest, ale odpowiedzi brzmią _Available to administrators only._ | Twoje konto nie jest administratorem organizacji. |

## Powiązane strony

* [Settings Assistant: co potrafi czat](settings-assistant-chat.md)
* [Informacje o firmie](../global-settings/company-information/README.md)

**Dlaczego nie widzę żarówki?** · [Połączenia i dostęp](../../../practice/50-cases.md#set-4)
