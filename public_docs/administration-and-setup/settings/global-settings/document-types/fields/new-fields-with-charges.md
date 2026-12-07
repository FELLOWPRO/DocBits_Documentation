# Nowe pola z dodatkowymi opłatami

Niektóre kwoty na dokumencie nie są zwykłymi pozycjami — fracht, dopłata paliwowa, opłata dodatkowa. DocBits może je przechwycić w **osobnym polu** i zmapować to pole na **element kosztowy**, dzięki czemu kwota trafia do Twojego ERP jako właściwa opłata, a nie jako ogólna pozycja.

Ta strona pokazuje, jak dodać takie pole do typu dokumentu. Pola w ogóle opisano w [Pola](README.md) i [Dodawanie i edytowanie pól](adding-and-editing-fields.md).

## Krok 1 — Otwórz ustawienia pól typu dokumentu

1. Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.
2. Na karcie typu dokumentu kliknij **Pola**.

Otworzy się strona **Ustawienia pola** tego typu dokumentu. U góry znajdują się suwaki **OCR** i **WYNIK DOPASOWANIA** oraz **Przywróć ustawienia domyślne**, a poniżej pola pogrupowane według obszaru dokumentu: *Szczegóły faktury*, *Szczegóły płatności*, *Zamówienie zakupu* i tak dalej. Każda grupa ma własny przycisk **Utwórz pole**.

<figure><img src="../../../../../.gitbook/assets/s150-docbits_fields_overview-pl.png" alt="Strona Ustawienia pola typu dokumentu"><figcaption><p>Grupy pól typu dokumentu, każda z własnym przyciskiem Utwórz pole</p></figcaption></figure>

Każdy wiersz to jedno pole. Obok nazwy pola znajdziesz przełączniki **WYMAGANY**, **TYLKO DO CZYTANIA**, **UKRYTY** i **WYMUSZENIE WALIDACJI**, wybór **Użyj sztucznej inteligencji** oraz progi **OCR** i **WYNIK DOPASOWANIA**.

## Krok 2 — Utwórz pole i włącz opłatę

1. Kliknij **Utwórz pole** w grupie, do której należy nowe pole, na przykład *Szczegóły faktury*.
2. W oknie **Szczegóły pola dokumentu** wpisz **Nazwę** — nazwę techniczną pola. Musi zaczynać się od litery, może zawierać tylko litery, cyfry i podkreślenia (maksymalnie 64 znaki), musi być unikalna i nie można jej później zmienić.
3. Wpisz **Tytuł** — nazwę widoczną dla użytkowników w interfejsie.
4. Wybierz typ danych w **Wybierz typ pola**. Jego również nie można zmienić po utworzeniu pola.
5. Zaznacz **Włącz element opłat**. Pojawi się lista **Proszę wybrać mapowanie kosztów**.
6. Wybierz typ opłaty, do którego należy kwota. Mapowanie kosztów jest wymagane, gdy zaznaczony jest element opłat.

<figure><img src="../../../../../.gitbook/assets/s150-docbits_add_field_with_charges_2-pl.png" alt="Okno Szczegóły pola dokumentu z zaznaczoną opcją Włącz element opłat"><figcaption><p>Zaznaczenie opcji Włącz element opłat otwiera listę mapowania kosztów</p></figcaption></figure>

{% hint style="info" %}
Lista elementów kosztowych nie jest częścią ustawień pól — pochodzi z Twoich danych głównych i jest wypełniana tylko wtedy, gdy dla Twojej organizacji włączona jest ekstrakcja tabel dla elementów kosztowych. Opłaty, które chcesz zmapować, muszą być skonfigurowane przed utworzeniem pola: zob. [Table Extraction for Costing Element](../../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md).
{% endhint %}

## Krok 3 — Zapisz

1. Kliknij **Zapisz** w oknie. Pole jest tworzone natychmiast i pojawia się w swojej grupie; **Z powrotem** zamyka okno bez tworzenia pola.
2. **Zapisz ustawienia** jest potrzebne tylko dla późniejszych zmian w wierszach pól.

Od tej chwili pole jest wyodrębniane razem z dokumentem i niesie swój typ opłaty.

## Efekt i ograniczenia

* Kwota pola jest przekazywana z wybranym typem opłaty zamiast jako ogólna pozycja. Elementy kosztowe pochodzą z Twoich danych głównych; jeśli lista jest pusta, najpierw je skonfiguruj (zob. wskazówkę powyżej).
* Nazwy i typu danych nie można zmienić później. Mapowanie kosztów wybierz starannie podczas tworzenia pola.

Edycję pól, grup, wyszukiwanie, **OCR** i **WYNIK DOPASOWANIA** dla pola oraz **Ustawienia danych głównych** opisano w [Pola](README.md) i [Dodawanie i edytowanie pól](adding-and-editing-fields.md).
