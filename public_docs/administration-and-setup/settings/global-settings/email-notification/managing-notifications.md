# Zarządzanie powiadomieniami

Otwórz **Settings → Communication & Notifications → Email Notification**, aby zobaczyć reguły swojej organizacji. Reguła łączy status dokumentu z szablonem e-mail i odbiorcą. Poniższy przykład pokazuje regułę dla faktur.

## Przykład: faktura jest gotowa do walidacji

Zanim utworzysz regułę, przygotuj szablon e-mail dla typu **Invoice** w **Settings → Communication & Notifications → Email Templates**. Szablon dostarcza temat i treść wiadomości.

1. Wybierz **+ New** na stronie **Email Notification**.
2. Wpisz nazwę, na przykład **Invoice ready for validation**, wybierz **Invoice** jako typ dokumentu i wskaż przygotowany szablon e-mail.
3. Wybierz **Ready for validation** jako status i **Medium** jako priorytet. Ustaw **Time Unit** na **MINUTES** i **Delay** na **10**. Minimalne opóźnienie dla minut wynosi pięć.
4. Wybierz **Send Email to Assigned User/Group**. Włącz **Do not Repeat**, jeśli wiadomość ma zostać wysłana tylko raz. Sprawdź odbiorcę i czas, a następnie wybierz **Save**.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-form-pl-20261011-readable.png" alt="Wypełniona reguła powiadomień dla Invoice, Ready for validation, opóźnienie dziesięciu minut i przypisany użytkownik lub grupa"><figcaption><p>Przykładowa reguła otwarta do edycji. Jej wartości pokazują, kiedy i do kogo wysyłane jest powiadomienie.</p></figcaption></figure>

Reguła pojawia się teraz na liście. Zanim aktywujesz regułę, sprawdź nazwę, typ dokumentu, status, opóźnienie i odbiorcę. Nieaktywna reguła pokazuje w menu **Actions** pozycję **Activate**.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-list-pl-20261011-readable.png" alt="Lista Email Notification z przykładową regułą dla Invoice"><figcaption><p>Reguła pojawia się na liście.</p></figcaption></figure>

## Edytuj, aktywuj lub usuń regułę

Otwórz menu **Actions** wiersza. **Edit** otwiera regułę z jej bieżącymi wartościami. **Activate** włącza nieaktywną regułę; aktywna reguła oferuje zamiast tego **Deactivate**. **Logs** otwiera historię powiadomień reguły: dla każdego powiadomienia pokazuje nazwę dokumentu, czas wyzwolenia, odbiorcę i status, dzięki czemu możesz sprawdzić, czy i kiedy dla dokumentu wysłano e-mail. **Delete** usuwa regułę po potwierdzeniu. Przed aktywacją lub zmianą reguły sprawdź odbiorców i czas: krótkie opóźnienie w połączeniu z **Repeat** może prowadzić do wielu e-maili dla tego samego dokumentu.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-actions-pl-20261011-stable.png" alt="Menu Actions nieaktywnej reguły powiadomienia z Edit, Activate, Logs i Delete"><figcaption><p>Dostępne akcje zależą od tego, czy reguła jest aktywna.</p></figcaption></figure>

Jeśli lista pokazuje **No Record Found!**, najpierw utwórz regułę. Jeśli lista **Document Type** lub szablonów e-mail jest pusta, skonfiguruj aktywny typ dokumentu i pasujący szablon, zanim wrócisz do tego formularza.

Więcej o początkowej konfiguracji znajdziesz w [Konfigurowanie powiadomień](configuring-notifications.md). Jeśli e-maile nie docierają zgodnie z oczekiwaniami, zobacz [Rozwiązywanie problemów](troubleshooting.md).
