# Grupy, użytkownicy i uprawnienia

Te trzy obszary odpowiadają na trzy różne pytania: **kto** może się zalogować (Users), **w której jednostce firmy** pracuje (Sub-Organizations) oraz **co** może robić i widzieć (Groups and Permissions). Wszystkie znajdziesz w **Settings → Organization & Access**.

| Jeśli chcesz… | Otwórz… |
| --- | --- |
| Dodać lub edytować konto osoby, nadać lub odebrać prawa administratora | **Settings → Organization & Access → Users**; przeczytaj [Użytkownicy](users/README.md). |
| Rozdzielić osoby i dokumenty według jednostek firmy | **Settings → Organization & Access → Sub-Organizations**; przeczytaj [Podorganizacje](sub-organizations/README.md). |
| Kontrolować, co zespół może widzieć i robić, dla każdego typu dokumentu i pola | **Settings → Organization & Access → Groups and Permissions**; przeczytaj [Grupy i uprawnienia](groups-and-permissions/README.md). |

## Film: tworzenie grupy i sprawdzanie dostępu do dokumentów

Przy włączonych już uprawnieniach grupowych film tworzy wydzieloną grupę sprawdzającą i dodaje użytkownika testowego bez uprawnień administratora. Grupa może wyświetlać na liście, przeglądać i edytować przypisane faktury; usuwanie, zmiany zbiorcze i zatwierdzanie pozostają niedostępne. Po zapisaniu i ponownym otwarciu ustawień zwykły użytkownik widzi przypisaną fakturę i nie widzi nieprzypisanego dokumentu kontrolnego.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/pl.mp4" %}

[Obejrzyj z napisami](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/pl.html)

## Jeśli użytkownik nie widzi dokumentu lub akcji

Najpierw sprawdź konto użytkownika i jego organizację. Następnie sprawdź uprawnienia grup użytkownika: zobacz [Kontrola Dostępu](groups-and-permissions/access-control.md) i [Rozwiązywanie problemów](groups-and-permissions/troubleshooting.md). Zanim zmienisz działającą organizację, użyj konta testowego bez uprawnień administratora, aby potwierdzić dostęp, jaki faktycznie będzie miał zwykły użytkownik, ponieważ administratorzy nigdy nie są ograniczani przez uprawnienia grup. Włączanie i wyłączanie całego systemu uprawnień opisano w [Aktywacja uprawnień](groups-and-permissions/activating-permissions.md).
