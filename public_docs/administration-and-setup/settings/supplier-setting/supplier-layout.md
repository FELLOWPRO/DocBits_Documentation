# Układ dostawcy

<figure><img src="../../../.gitbook/assets/supplier-layout-type-pl.png" alt="Wybierz odbiorcę zewnętrznego lub wewnętrznego przed zapisaniem nowego układu."><figcaption><p>Wybierz odbiorcę zewnętrznego lub wewnętrznego przed zapisaniem nowego układu.</p></figcaption></figure>

Układy dostawców definiują formularze dla dostawców i dla wewnętrznych pracowników zarządzających dostawcami. Nie definiują wydruku faktury ani nie trenują ekstrakcji faktur. Potrzebujesz dostępu administratora i uzgodnionych wymagań informacyjnych dla każdej grupy odbiorców.

W skrócie: użyj układu dostawcy, aby zdecydować, które pola dostawca wypełnia podczas rejestracji i które pola widzą Twoi pracownicy w rekordzie dostawcy, oraz aby oznaczyć każde pole jako **Required**, **Read Only** lub **Hidden**.

Dwa przykłady:

* **Uczynienie pola obowiązkowym.** Aby każdy nowy dostawca podał numer podatkowy, otwórz pole w **Supplier Fields**, włącz **Required** i umieść je w układzie dla **Supplier User**.
* **Zachowanie pola wewnętrznym.** Aby przechowywać wartość, którą powinni widzieć tylko Twoi pracownicy, na przykład uwagę wewnętrzną, dodaj pole do układu **Supplier Management** i pomiń je w układzie **Supplier User** albo oznacz je tam jako **Hidden**.

## Wybierz odbiorcę

1. Otwórz **Settings → Supplier Settings → Supplier Layout**.
2. Przejrzyj istniejące układy; przed utworzeniem kolejnego otwórz właściwy.
3. Dla nowego układu wybierz **New**, wpisz rozpoznawalny **Title** i wybierz **Document Name**: **Supplier User** dla dostawców lub **Supplier Management** dla pracowników wewnętrznych.
4. Zapisz definicję, otwórz jej układ z listy i sprawdź odbiorcę.

## Skonfiguruj pola i formularz

1. Otwórz **Supplier Fields**. Sprawdź tytuł, **ERP Field Name**, listę wartości oraz ustawienia **Required**, **Read Only** i **Hidden**.
2. Wybierz **Create Field** dla nowej definicji. Podaj nazwę, tytuł i typ. Pola wyboru/wyszukiwania/radio wymagają odpowiedniej listy wartości. Pola plików wymagają swojego typu dokumentu; w innych polach sprawdź nazwę pola ERP.
3. Zapisz poprawne ustawienia pól. Definicje i rozmieszczenie w układzie to odrębne kroki.
4. We właściwym układzie użyj **Elements** i **Fields**, aby rozmieścić grupy i pola. Wybierz element i sprawdź jego dostępne **Properties**.
5. Podaj poprawne nazwy i tytuły grup. Nie zostawiaj wymaganego pola ukrytego lub tylko do odczytu bez odpowiedniej istniejącej wartości lub procesu.
6. Zapisz i ponownie otwórz układ, aby sprawdzić zapisane rozmieszczenie. **Cancel** opuszcza edytor. **Use default template** może zastąpić bieżące rozmieszczenie; używaj go świadomie.

## Przetestuj obu odbiorców

Na fikcyjnym dostawcy i testowym koncie dostawcy sprawdź osobno rejestrację dostawcy i wewnętrzne Supplier Details. Zweryfikuj komunikaty o wymaganych polach, wybieralne wartości, przesyłanie plików oraz zachowanie pól ukrytych i tylko do odczytu. Zapis w edytorze nie dowodzi udanej rejestracji, zatwierdzenia ani eksportu do ERP.

W przypadku brakujących pól sprawdź definicję, ustawienie ukrycia, układ i odbiorcę. W przypadku brakujących wartości ERP sprawdź także mapowanie eksportu dostawcy.

Zobacz [Portal dostawców](../../setup/supplier-portal/README.md), [Ogólne ustawienia dostawcy](supplier-general-settings.md) i [Uprawnienia dostawcy](supplier-permissions.md).
