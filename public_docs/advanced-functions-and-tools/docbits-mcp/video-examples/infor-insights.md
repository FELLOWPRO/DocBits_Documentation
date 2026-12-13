---
description: Połącz DocBits z Claude'em, aby pytać o zsynchronizowane dane ERP, porównywać zamówienia z dostawami i fakturami oraz tworzyć wykresy i raporty.
---

# Twoje dane ERP w Claude

Poproś Claude'a o porównanie tego, co zamówiono, co dostarczono i co zafakturowano. Korzysta on z rekordów ERP zsynchronizowanych z DocBits, dzięki czemu możesz dopytać o różnicę w ilości, poprosić o dokumenty źródłowe i zamienić wynik w wykres.

## Połącz DocBits z Claude'em

1. Dodaj DocBits MCP jako connector niestandardowy w Claude. [Szybkie połączenie](../quick-connect.md) zawiera punkt końcowy dla Twojego regionu i środowiska. Na firmowym koncie Claude może być konieczne, aby administrator najpierw dodał connector.
2. Połącz się swoim loginem DocBits i zatwierdź dostęp.
3. Rozpocznij nowy czat z włączonym connectorem DocBits. Zapytaj Claude'a, jakie dane może odczytać, a następnie zadaj pytanie o znane Ci zamówienie.

Claude korzysta z uprawnień Twojego konta DocBits. Rekordy ERP, o które możesz pytać, to te dostępne w DocBits.

## Analizy ERP · London

Zacznij od zamówienia zakupu i poproś Claude'a o sprawdzenie go względem dokumentów dostawy i faktur. W tej samej rozmowie możesz dopytać o każdą różnicę i zapytać, których dokumentów użył.

*Język filmu · angielski*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.mp4" %}

[Obejrzyj z angielskimi napisami](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.html)

> Porównaj zamówienie zakupu [numer] z jego dokumentami dostawy i fakturami. Pokaż ilości dla każdej pozycji na wykresie i wyjaśnij wszelkie różnice. Różne jednostki trzymaj osobno i wymień porównane dokumenty.

## Szukaj powtarzających się problemów z dostawcami

Możesz też zapytać o wzorzec powtarzający się w wielu zamówieniach:

> Którzy dostawcy wielokrotnie dostarczyli mniej, niż zamówiliśmy? Porównaj zamówienia z zapisami dostaw i fakturami. Pokaż różnice według dostawcy i wymień rekordy, które powinienem sprawdzić.

Jeśli Twoje rekordy zawierają uzgodnione terminy dostaw i faktyczne daty odbioru, spróbuj:

> Którzy dostawcy dostarczyli po uzgodnionym terminie? Pokaż opóźnione dostawy na wykresie. Wymień rekordy, w których brakuje dat, abym wiedział, czego nie mogłeś zweryfikować.

## Analizy Infor i poranne przeglądy: objaśnienie

*Język filmu · angielski*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.mp4" %}

[Otwórz odtwarzacz wideo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.html)

## Wypróbuj to pytanie

> Którymi problemami z eksportem Infor powinienem zająć się najpierw? Pogrupuj odpowiedzi zapisane w DocBits według przyczyny i pokaż je na wykresie. Powiedz mi, co zrobić dalej, i uwzględnij, kiedy dane zostały zapisane.

Zanim zaczniesz działać na podstawie wyniku, sprawdź, kiedy dane zostały ostatnio zapisane lub zsynchronizowane.

## Zamień przegląd w rutynę

Gdy masz już raport, który Ci odpowiada, możesz użyć tych samych pytań do codziennego przeglądu:

> Przygotuj przegląd w dni robocze o 08:00 w [strefie czasowej]. Uwzględnij różnice w ilościach, opóźnione dostawy, które możesz zweryfikować, oraz faktury, które powinienem przejrzeć w pierwszej kolejności. Dodaj wykresy i wymień dokumenty stojące za każdym problemem.

Użyj [zaplanowanych zadań Claude'a](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) na obsługiwanym koncie Cowork lub Claude, aby to skonfigurować. Przed zapisaniem sprawdź proponowany harmonogram, strefę czasową i dostęp do DocBits. 08:00 to planowana godzina rozpoczęcia; gotowy raport może dotrzeć później.

## Czytaj dalej w dokumentacji

- [Polecenia do analityki i raportowania](../examples.md#analytics-and-reporting)
- [Połącz DocBits MCP](../setup-and-configuration.md)
- [Zobacz wszystkie przykłady wideo](README.md)
