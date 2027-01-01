# Integracje z rozwiązaniami innych firm

**Integracje z rozwiązaniami innych firm** umożliwiają połączenie DocBits z systemami zewnętrznymi, takimi jak Infor ION i Vertex Tax. Tylko administratorzy organizacji mogą zmieniać ustawienia połączeń.

Otwórz **Ustawienia**. W menu bocznym w sekcji **System i administracja** wybierz **Integracje z rozwiązaniami innych firm**. Każda integracja ma własną kartę. Podczas dodawania integracji zobaczysz, które typy są dostępne i dla których istnieje już połączenie.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-sidebar-pl.png" alt="Pozycja Integracje z rozwiązaniami innych firm zaznaczona w menu bocznym pod pozycją Integracja i SSO" width="381"><figcaption></figcaption></figure>

## Infor ION

Wybierz **Infor ION**. Za pośrednictwem bramy Infor ION API Gateway system DocBits może odczytywać dane z systemów ERP Infor M3, LN lub CSD i wyszukiwać dokumenty w Infor Document Management (IDM). Pole **Nazwa połączenia** jest opcjonalne. Nazwa taka jak `Infor PROD` ułatwia zespołowi rozpoznanie połączenia.

### Wybór typu połączenia

W sekcji **How should DocBits connect to Infor?** wybierz sposób uwierzytelniania DocBits w systemie Infor.

| Typ połączenia | Wymaganie | Uwierzytelnianie |
|---|---|---|
| **Infor APIs** | Infor API Gateway | Jedno konto usługi dla całej organizacji |
| **Infor MCP servers** | Infor Velocity Suite | Każdy użytkownik korzysta z własnego konta Infor |

Na karcie widoczny jest aktualny typ połączenia. W danej chwili aktywny może być tylko jeden typ. Zmiana zacznie obowiązywać po kliknięciu przycisku **Zapisz**. DocBits zachowa ustawienia poprzedniego typu, więc możesz do niego wrócić.

### Konfiguracja interfejsów API Infor

1. Jeśli chcesz, nadaj połączeniu nazwę.
2. Przeciągnij plik `.ionapi` udostępniony przez Infor ION API do obszaru **Referencje** lub kliknij ten obszar, aby wybrać plik. DocBits przyjmuje wyłącznie pliki z tym rozszerzeniem i przesyła je na serwer bez wyświetlania zawartości. Plik możesz później zastąpić lub usunąć.
3. W sekcji **Infor systems** włącz systemy, z których DocBits ma odczytywać dane.
   * **Infor LN** udostępnia zamówienia, przyjęcia, pozycje i dane partnerów handlowych.
   * **Infor M3** udostępnia zamówienia, dostawy, pozycje i dane dostawców.
   * **Infor Document Management (IDM)** umożliwia wyszukiwanie szczegółów dokumentów w połączeniu z każdym z tych systemów.
4. Podaj firmę dla każdego włączonego systemu oraz w razie potrzeby oddział M3. Identyfikator firmy w CSD może zawierać do ośmiu liter lub cyfr. Aby usunąć zapisaną wartość, wyczyść pole i zapisz zmiany.
5. Kliknij **Zapisz**, a następnie **Test połączenia**. Test korzysta z ostatnio zapisanych ustawień.

Dotychczasowe połączenia z **Infor CSD** (CloudSuite Distribution, dawniej SX.e) pozostają aktywne. Nie można jeszcze włączać poszczególnych interfejsów API CSD.

Karta **Status połączenia** wskazuje, czy połączenie działa, czeka na test, zgłasza błąd lub wymaga konfiguracji. Pokazuje też dzierżawcę Infor, hosta, czas ostatniego testu i stan szyfrowania danych uwierzytelniających. Jeśli na serwerze brakuje klucza szyfrowania, DocBits przechowuje te dane w postaci jawnej. Gdy klucz będzie dostępny, DocBits zaszyfruje dane przy kolejnym zapisie połączenia.

### Wybór interfejsów API do odczytu danych

Po zmianie wyboru w sekcji **Infor systems** kliknij **Zapisz**, aby odświeżyć listę **Dostępne interfejsy API**. Domyślnie wszystkie interfejsy są wyłączone. Przy każdym widoczny jest poziom ryzyka, który może być niski, średni lub wysoki. Interfejsy wysokiego ryzyka umożliwiają odczyt poufnych danych, takich jak ceny i informacje o płatnościach. Włączaj je tylko wtedy, gdy są potrzebne.

**DocBits natychmiast zapisuje każdą zmianę po włączeniu lub wyłączeniu interfejsu API.** Nie musisz klikać przycisku **Zapisz**. DocBits korzysta z konta usługi przypisanego do połączenia i ma dostęp tylko do odczytu. Administratorzy organizacji mogą odczytywać dane przez interfejs MCP systemu DocBits.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-apis-pl.png" alt="Dostępne interfejsy API z informacją o dostępie tylko do odczytu i natychmiastowym zapisywaniu zmian" width="800"><figcaption></figcaption></figure>

### Konfiguracja serwerów MCP Infor

Wybierz **Infor MCP servers**. Włącz potrzebne serwery spośród dostępnych w Twoim środowisku Infor.

* **Infor LN** udostępnia zamówienia, pozycje i dane partnerów handlowych.
* **Infor M3** zapewnia dostęp do danych M3. Najpierw włącz odpowiednie narzędzia w Infor.
* **Infor IDM** umożliwia wyszukiwanie dokumentów.

Kliknij **Zapisz**. Każdy użytkownik loguje się na własne konto Infor. Plik `.ionapi` nie jest potrzebny.

### Usuwanie połączenia

Przycisk **Usuń** usuwa dane uwierzytelniające i ustawienia interfejsów API Infor. Aby ponownie korzystać z połączenia, trzeba je skonfigurować od nowa. Jeśli organizacja korzysta z serwerów MCP Infor, pozostają one aktywne.

## Vertex Tax

Otwórz **Ustawienia** → **Integracje z rozwiązaniami innych firm** → **Vertex Tax** i wykonaj czynności opisane na stronie [Weryfikacja Vertex Tax](global-settings/document-types/more-settings/vertex-tax-verification.md).
