# Poziomy ważności reguł

Każda reguła walidacji ma poziom ważności. Możesz zmienić poziom ważności każdej reguły dla swojej organizacji, na przykład aby tolerować drobny problem z formatowaniem u dobrego dostawcy. Ta strona należy do sekcji [Walidacja e-faktur](./). Poziomy ważności mogą zmieniać tylko administratorzy organizacji.

<figure><img src="../../../../../.gitbook/assets/einvoice-severity-legend-20261207-pl.png" alt="Karta Co oznaczają te stopnie powagi? oraz tabela reguł z filtrami, linkiem resetu i listą Powaga przy każdej regule"><figcaption><p>Objaśnienie poziomów ważności i tabela reguł z listą Powaga przy każdej regule.</p></figcaption></figure>

## Tabela reguł

Tabela reguł na dole zakładki **Zasady i polityka** wymienia każdą regułę walidacji (ponad 1600). Zawęź ją filtrami:

| Filtr | Zastosowanie |
| ----- | ------------ |
| **Warstwa** | Grupa kontroli, do której należy reguła, na przykład _Format PDF L0_. |
| **Profil** | Profil e-faktury, którego dotyczy reguła. |
| **Wersja** | Wersja standardu, której dotyczy reguła. |
| **Wyszukaj kod lub pole** | Wyszukaj regułę według jej kodu lub pola faktury, które sprawdza. |

Każdy wiersz pokazuje **Warstwa**, **Kod**, **Profil**, **Wersja**, **Pole** oraz **Powaga**. Otwórz strzałkę **Bliższe dane** na początku wiersza, aby przeczytać, co reguła sprawdza.

## Zmiana poziomu ważności

Wybierz nową wartość na liście rozwijanej **Powaga** danej reguły. Dostępne opcje to **Błąd krytyczny**, **Błąd**, **Ostrzeżenie** i **Informacje**. Pod listą rozwijaną tabela pokazuje poziom **Default** reguły, więc zawsze widzisz, do czego możesz wrócić.

* **Cel:** dostosowanie rygoru pojedynczych reguł do Twojego procesu i dostawców.
* **Skutek:** zmiana dotyczy tylko Twojej organizacji i nowych kontroli. Na przykład obniżenie reguły z **Błąd** do **Ostrzeżenie** oznacza, że wynik tej reguły nie zatrzymuje już dokumentu; pojawia się tylko w raporcie walidacyjnym. Zapisane już raporty nie zmieniają się.
* **Poziom minimalny:** niektórych reguł nie można obniżyć poniżej **Błąd krytyczny** lub **Błąd**. Tabela pokazuje wtedy wskazówkę „Poziom minimalny Błąd krytyczny: niższy poziom spowoduje, że niesprawdzony dokument zostanie uznany za prawidłowy." (dla reguł z poziomem minimalnym **Błąd** analogicznie z nazwą **Błąd**). Te reguły zatrzymują samą kontrolę, więc niższy poziom pozwoliłby przejść dokumentowi, który nie został sprawdzony.
* **Wartość domyślna:** poziomy ważności zdefiniowane przez standardy. Każda zmieniona reguła jest zapisywana w [dzienniku zmian](validation-change-log.md).

## Reset

Czerwony link **Zresetuj wszystkie zmiany reguł (n)** nad tabelą przywraca każdej zmienionej regule wartość domyślną. `n` to liczba zmienionych przez Ciebie reguł. Użyj go, jeśli ustawienia stały się niejasne. Usunięte korekty pojawiają się w [dzienniku zmian](validation-change-log.md) z akcją **Nadpisanie usunięte**.

{% hint style="warning" %}
Obniżaj regułę tylko wtedy, gdy masz pewność, że wynik jest nieszkodliwy dla Twojego procesu. Reguły pochodzą z oficjalnych standardów. Jeśli obniżysz poziom ważności reguły, faktury łamiące standard będą akceptowane, co może mieć znaczenie, jeśli faktura musi być prawnie ważna, na przykład do celów podatkowych.
{% endhint %}

## Znaczenie poziomów ważności

Znaczenie poziomów **Błąd krytyczny**, **Błąd**, **Ostrzeżenie** i **Informacje** opisano na stronie [Konfiguracja walidacji i akceptowane wersje](validation-setup.md#poziomy-ważności) oraz na karcie **Co oznaczają te stopnie powagi?** na stronie. Zmieniony poziom ważności pojawia się też w [raporcie walidacyjnym](validation-report.md), w kolumnie **Your organisation**.

Kreator zachowuje ręcznie ustawione poziomy ważności. Przed zapisaniem sprawdź wersje, profile, blokadę i powiadomienia. Wcześniejsze raporty pozostają bez zmian. [Konfiguracja walidacji i akceptowane wersje](validation-setup.md)
