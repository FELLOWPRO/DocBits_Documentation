# Poziomy ważności reguł

Każda reguła walidacji ma poziom ważności. Możesz zmienić poziom ważności każdej reguły dla swojej organizacji, na przykład aby tolerować drobny problem z formatowaniem u dobrego dostawcy. Ta strona należy do sekcji [Walidacja e-faktur](./). Poziomy ważności mogą zmieniać tylko administratorzy organizacji.

<figure><img src="../../../../../.gitbook/assets/einvoice-rule-table-pl.png" alt="Pełna tabela reguł z ustawieniem poziomu ważności dla każdej reguły"><figcaption><p>Pełna tabela reguł z ustawieniem poziomu ważności dla każdej reguły</p></figcaption></figure>

## Tabela reguł

Tabela reguł na dole zakładki **Zasady i polityka** wymienia każdą regułę walidacji (ponad 1600). Zawęź ją filtrami:

| Filtr | Zastosowanie |
| ----- | ------------ |
| **Check level** | Grupa kontroli, do której należy reguła, na przykład _PDF format L0_. |
| **Profile** | Profil e-faktury, którego dotyczy reguła. |
| **Version** | Wersja standardu, której dotyczy reguła. |
| **Search code or field** | Wyszukaj regułę według jej kodu lub pola faktury, które sprawdza. |

Każdy wiersz pokazuje **Check Level**, **Code**, **Profile**, **Version**, **Field** oraz **Severity**. Otwórz strzałkę **Details** na początku wiersza, aby przeczytać, co reguła sprawdza.

## Zmiana poziomu ważności

Wybierz nową wartość na liście rozwijanej **Severity** danej reguły. Dostępne opcje to **Fatal error**, **Error**, **Warning** i **Information**. Pod listą rozwijaną tabela pokazuje poziom **Default** reguły, więc zawsze widzisz, do czego możesz wrócić.

* **Cel:** dostosowanie rygoru pojedynczych reguł do Twojego procesu i dostawców.
* **Skutek:** zmiana dotyczy tylko Twojej organizacji i nowych kontroli. Na przykład obniżenie reguły z **Error** do **Warning** oznacza, że wynik tej reguły nie zatrzymuje już dokumentu; pojawia się tylko w raporcie walidacyjnym. Zapisane już raporty nie zmieniają się.
* **Poziom minimalny:** niektórych reguł nie można obniżyć poniżej **Fatal error** lub **Error**. Tabela pokazuje wtedy wskazówkę „Minimum level Fatal error/Error: a lower level would let an unchecked document count as valid.". Te reguły zatrzymują samą kontrolę, więc niższy poziom pozwoliłby przejść dokumentowi, który nie został sprawdzony.
* **Wartość domyślna:** poziomy ważności zdefiniowane przez standardy. Każda zmieniona reguła jest zapisywana w [dzienniku zmian](validation-change-log.md).

## Reset

Czerwony link **Reset all rule adjustments (n)** nad tabelą przywraca każdej zmienionej regule wartość domyślną. `n` to liczba zmienionych przez Ciebie reguł. Użyj go, jeśli ustawienia stały się niejasne. Usunięte korekty pojawiają się w [dzienniku zmian](validation-change-log.md) z akcją **Override removed**.

{% hint style="warning" %}
Obniżaj regułę tylko wtedy, gdy masz pewność, że wynik jest nieszkodliwy dla Twojego procesu. Reguły pochodzą z oficjalnych standardów. Jeśli obniżysz poziom ważności reguły, faktury łamiące standard będą akceptowane, co może mieć znaczenie, jeśli faktura musi być prawnie ważna, na przykład do celów podatkowych.
{% endhint %}

## Znaczenie poziomów ważności

Znaczenie poziomów **Fatal error**, **Error**, **Warning** i **Information** opisano na stronie [Konfiguracja walidacji i akceptowane wersje](validation-setup.md#poziomy-ważności) oraz na karcie **What do these severities mean?** na stronie. Zmieniony poziom ważności pojawia się też w [raporcie walidacyjnym](validation-report.md), w kolumnie **Your organisation**.

Uwaga: ponowne uruchomienie kreatora konfiguracji [zastępuje wszystkie ręczne zmiany poziomów ważności](validation-setup.md#konfiguracja-walidacji).
