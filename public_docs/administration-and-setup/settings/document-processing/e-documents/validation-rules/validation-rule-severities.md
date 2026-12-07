# Poziomy ważności reguł

> W tej wersji niektóre teksty interfejsu mogą nadal być po angielsku lub mieć błędne tłumaczenie. Instrukcja wyjaśnia ich znaczenie; zrzuty pokazują niezmieniony interfejs.

Każda reguła walidacji ma poziom ważności. Możesz zmienić poziom ważności każdej reguły dla swojej organizacji. Ta strona należy do sekcji [Walidacja e-faktury](./). Poziomy ważności mogą zmieniać tylko administratorzy organizacji.

<figure><img src="../../../../../.gitbook/assets/einvoice-rule-table-pl.png" alt="Tabela reguł z rzeczywistymi etykietami interfejsu. W tej wersji niektóre teksty interfejsu mogą nadal być po angielsku lub mieć błędne tłumaczenie. Instrukcja wyjaśnia ich znaczenie; zrzuty pokazują niezmieniony interfejs."><figcaption><p>Tabela reguł z rzeczywistymi etykietami interfejsu. W tej wersji niektóre teksty interfejsu mogą nadal być po angielsku lub mieć błędne tłumaczenie. Instrukcja wyjaśnia ich znaczenie; zrzuty pokazują niezmieniony interfejs.</p></figcaption></figure>

Tabela reguł wymienia każdą regułę walidacji. Filtruj według **Layer** (grupa kontroli, do której należy reguła), **Profile** (profil e-faktury) lub **Version** albo wyszukuj według kodu lub pola. Dla każdej reguły możesz nadpisać **Severity** z listy rozwijanej, aby dopasować ją do polityki swojej organizacji. Na przykład obniżenie reguły z `ERROR` do `WARNING` oznacza, że wynik tej reguły nie zatrzymuje już dokumentu; pojawia się tylko w raporcie walidacyjnym.

Znaczenie poziomów **FATAL**, **ERROR**, **WARNING** i **INFO** opisano na stronie [Konfiguracja walidacji i akceptowane wersje](validation-setup.md#poziomy-ważności). Zmieniony poziom ważności pojawia się też w [raporcie walidacyjnym](validation-report.md), w kolumnie **Your organisation**.

{% hint style="warning" %}
Obniżaj regułę tylko wtedy, gdy masz pewność, że wynik jest nieszkodliwy dla Twojego procesu. Reguły pochodzą z oficjalnych standardów. Jeśli obniżysz poziom ważności reguły, faktury łamiące standard będą akceptowane, co może mieć znaczenie, jeśli faktura musi być prawnie ważna, na przykład do celów podatkowych.
{% endhint %}

Poziomy ważności zdefiniowane przez standardy są wartościami domyślnymi. Ustawione przez Ciebie nadpisania obowiązują tylko dla Twojej organizacji, a każda zmiana jest zapisywana w [dzienniku zmian](validation-change-log.md).
