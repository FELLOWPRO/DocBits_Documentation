# Rozwiązywanie typowych problemów

| Objaw | Prawdopodobna przyczyna i co zrobić |
| --- | --- |
| **Configure** nie zapisuje dostawcy tożsamości. | Nie wybrano pliku metadanych. Najpierw wybierz plik XML dostawcy tożsamości przyciskiem **Import**; samo Tenant ID nie wystarcza. |
| Konfiguracja jest przyjęta, ale logowanie się nie udaje. | Być może przesłano metadane dostawcy usług DocBits zamiast metadanych dostawcy tożsamości. Wyeksportuj plik XML ze swojego dostawcy tożsamości i zaimportuj ten plik. |
| Dostawca tożsamości odrzuca żądanie. | Porównaj Entity ID, SSO Url (adres konsumenta asercji) i SLO Url u dostawcy tożsamości z wartościami w **SSO Service Provider Settings**. Każdy adres musi być kompletny, wraz ze schematem, hostem i ścieżką. |
| Logowanie działa, ale użytkownik trafia do niewłaściwej organizacji lub ma niewłaściwy dostęp. | Sprawdź, czy adres e-mail użytkownika u dostawcy tożsamości odpowiada użytkownikowi DocBits, oraz sprawdź przypisanie użytkownika u dostawcy tożsamości. |
| SSO wcześniej działało i przestało. | Certyfikat lub metadane dostawcy tożsamości mogły wygasnąć lub zostać odnowione. Wyeksportuj aktualne metadane i zaimportuj je ponownie. |
| Wylogowanie nie kończy sesji w innych aplikacjach. | Single Log-Out działa tylko wtedy, gdy zarówno dostawca tożsamości, jak i DocBits je obsługują i mają je skonfigurowane. |

Jeśli nie możesz znaleźć przyczyny, zachowaj sesję administratora, zanotuj czas nieudanego logowania i użytkownika oraz skontaktuj się z pomocą techniczną DocBits lub administratorem swojego dostawcy tożsamości.

Przewodniki konfiguracji znajdziesz w [Konfigurowanie jednokrotnego logowania (SSO)](configuring-single-sign-on-sso/README.md).
