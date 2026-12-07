# Rozwiązywanie problemów

Jeśli oczekiwany e-mail nie dociera, przejdź przez poniższą tabelę. Najpierw sprawdź regułę, potem dokument, a na końcu odbiorcę.

| Objaw | Prawdopodobna przyczyna | Co zrobić |
| --- | --- | --- |
| Brak jakiegokolwiek e-maila | Reguła nie jest aktywna. | W **Settings → Communication & Notifications → Email Notification** otwórz menu **Actions** reguły i wybierz **Activate**. |
| Brak e-maila dla dokumentu | Dokument nigdy nie osiągnął statusu reguły albo jego typ różni się od typu reguły. | Porównaj status i typ dokumentu z regułą. |
| E-mail dociera później, niż oczekiwano | Opóźnienie reguły jeszcze nie minęło. Minimalne opóźnienie wynosi pięć minut. | Sprawdź **Time Unit** i **Delay** reguły. |
| Brak e-maila mimo upływu opóźnienia | Status dokumentu zmienił się przed końcem opóźnienia. E-mail jest wysyłany tylko wtedy, gdy po opóźnieniu status pozostaje niezmieniony. | Otwórz **Logs** reguły, aby zobaczyć, które powiadomienia zostały wyzwolone. |
| Nie można wybrać szablonu w regule | Brak szablonu e-mail dla typu dokumentu. | Utwórz szablon dla typu dokumentu w **Settings → Communication & Notifications → Email Templates**, a następnie wróć do reguły. Zobacz [Szablony e-maili](../e-mail-templates.md). |
| Odbiorca nie dostaje e-maila | **Send Email to Assigned User/Group** jest włączone, ale nikt nie jest przypisany do dokumentu, albo stały adres e-mail jest błędny. | Sprawdź przypisanie dokumentu lub **Email Address** reguły. Poproś też odbiorcę o sprawdzenie folderu spamu. |
| Zbyt wiele e-maili | **Repeat** jest włączone przy krótkim opóźnieniu. | Przełącz na **Do not Repeat** lub wydłuż opóźnienie. |

## Sprawdź dzienniki

Otwórz menu **Actions** reguły i wybierz **Logs**. Dziennik pokazuje nazwę dokumentu, czas wyzwolenia, odbiorcę i status każdego powiadomienia. Jeśli dokumentu nie ma w dzienniku, reguła nie została dla niego wyzwolona. Jeśli jest, e-mail został wyzwolony, a kolejnym krokiem jest sprawdzenie adresu odbiorcy i folderu spamu.
