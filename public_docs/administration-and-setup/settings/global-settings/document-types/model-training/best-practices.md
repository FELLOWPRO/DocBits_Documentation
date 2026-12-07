# Najlepsze praktyki

* **Używaj reprezentatywnych próbek.** Importuj kilka dokumentów na każdy układ i dostawcę, których przetwarzasz, a nie wiele kopii tego samego. Upewnij się, że każda próbka naprawdę należy do trenowanego typu dokumentu.
* **Importuj tylko pliki PDF** i wybierz w narzędziu przesyłania odpowiedni **Amount & Date Format**. Zob. [Import przykładowych dokumentów](import-data-model-training.md).
* **Trzymaj dokumenty testowe osobno.** Nigdy nie testuj na dokumentach użytych do treningu. Zob. [Testowanie modelu](testing-the-model.md).
* **Sprawdzaj po każdym treningu.** Uruchom **Test klasyfikacji** na dokumentach głównych typów, a nie tylko tego, który trenowałeś.
* **Porządkuj listę.** Usuwaj próbki, które są błędne lub nie są już reprezentatywne (Delete nie można cofnąć), i trenuj ponownie. Zob. [Zarządzanie danymi treningowymi](manage-training-data.md).
* **Najpierw trenuj w organizacji testowej**, gdy pracujesz dla środowiska klienta, a na produkcji dopiero po uzyskaniu dobrych wyników.
