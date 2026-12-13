# Konfigurowanie powiadomień e-mail

Powiadomienia e-mail mogą informować odbiorców, gdy dokument osiągnie wybrany status. Zanim utworzysz powiadomienie, upewnij się, że istnieje [szablon e-mail](../e-mail-templates.md) dla typu dokumentu, którego chcesz użyć.

## Otwórz listę powiadomień

W **Settings** wybierz **Communication & Notifications → Email Notification**. Lista pokazuje istniejące reguły wraz z typem dokumentu, statusem, priorytetem, opóźnieniem, odbiorcą i datą ostatniej zmiany. Wybierz **New**, aby utworzyć regułę.

<figure><img src="../../../../.gitbook/assets/dbdc181-notification-list-en.png" alt="Lista ustawień Email Notification z przyciskiem New nad tabelą reguł"><figcaption><p><em>Ilustracja · angielski</em> — Wybierz New, aby skonfigurować powiadomienie e-mail.</p></figcaption></figure>

## Skonfiguruj regułę

Okno **New** zawiera następujące elementy:

| Element | Co wpisać |
| --- | --- |
| **Name** | Nazwa, którą rozpoznasz na liście powiadomień. Używaj liter, cyfr i spacji. |
| **Document Type** | Typ dokumentu, którego dotyczy reguła. Wybierz go przed wyborem szablonu. |
| **Select email template** | Szablon dla wybranego typu dokumentu. Selektor jest niedostępny, dopóki nie zostaną załadowane pasujące szablony. |
| **Status** | Status dokumentu, który wyzwala powiadomienie. |
| **Priority** | **Low**, **Medium** lub **High**. Wartość jest zapisywana z regułą i wyświetlana w kolumnie **Priority** listy powiadomień, aby odróżnić reguły pilne od rutynowych. |
| **Time Unit** i **Delay** | Jak długo czekać przed wysłaniem. Jednostką czasu są minuty, godziny lub dni. E-mail jest wysyłany tylko wtedy, gdy po opóźnieniu status dokumentu nadal się nie zmienił. Dla minut opóźnienie musi wynosić co najmniej pięć; wpisz liczbę całkowitą. |
| **Do not Repeat / Repeat** | Włącz **Repeat**, jeśli powiadomienie ma być wysyłane ponownie, dopóki warunek nadal obowiązuje, na przykład jako przypomnienie o dokumencie, który pozostaje w danym statusie. |
| **Send Email to Assigned User/Group** | Wysyła do przypisanego odbiorcy dokumentu zamiast na stały adres. Ukrywa pole **Email Address**. |
| **Email Address** | Wpisz prawidłowy adres, gdy opcja przypisanego odbiorcy jest wyłączona. |
| **Resend notification on reassignment** | Wysyła ponownie, jeśli dokument zostanie przypisany komuś innemu, aby nowy odbiorca również został poinformowany. |

<figure><img src="../../../../.gitbook/assets/dbdc181-notification-create-en.png" alt="Formularz nowego powiadomienia e-mail z nazwą, typem dokumentu, szablonem, statusem, priorytetem, czasem, odbiorcą i przyciskiem Save"><figcaption><p><em>Ilustracja · angielski</em> — Wybierz typ dokumentu i jego szablon e-mail, a następnie zdefiniuj wyzwalacz i odbiorcę.</p></figcaption></figure>

Po wybraniu **Send Email to Assigned User/Group** stałe pole **Email Address** znika. Przełącznik powtarzania zmienia etykietę z **Do not Repeat** na **Repeat**.

<figure><img src="../../../../.gitbook/assets/dbdc181-notification-recipient-repeat-en.png" alt="Formularz powiadomienia z włączonym Repeat i wybranym Send Email to Assigned User/Group"><figcaption><p><em>Ilustracja · angielski</em> — Użyj opcji przypisanego odbiorcy, gdy e-mail ma otrzymać właściciel dokumentu.</p></figcaption></figure>

Wybierz **Save**, aby dodać regułę do listy, lub **Cancel**, aby odrzucić wersję roboczą. Jeśli **Select email template** nie ma żadnych opcji, najpierw utwórz szablon dla wybranego typu dokumentu, a potem wróć do tego okna.

## Wskazówki dla dobrych reguł powiadomień

* **Wybieraj wyzwalacze z namysłem.** Twórz reguły tylko dla statusów, w których ktoś musi coś zrobić, aby nie zasypywać odbiorców e-mailami.
* **Opóźnienia i powtarzania używaj oszczędnie.** Krótkie opóźnienie wraz z **Repeat** może wysłać wiele e-maili dla tego samego dokumentu. Zacznij od dłuższego opóźnienia i w razie potrzeby je skróć.
* **Preferuj przypisanego użytkownika lub grupę** zamiast stałego adresu e-mail, aby zmiany odpowiedzialności nie wymagały zmiany reguły.
* **Aktualizuj stałe adresy**, gdy używasz **Email Address**, na przykład po zmianach w zespole.
* **Testuj każdą nową regułę** na dokumencie testowym w wybranym statusie i sprawdź wynik w [dziennikach reguły](managing-notifications.md).
