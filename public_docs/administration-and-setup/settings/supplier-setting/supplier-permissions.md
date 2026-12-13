# Uprawnienia dostawcy

Grupy dostawców i przypisanie do nich Twoich użytkowników decydują, którzy z Twoich pracowników mogą uzyskiwać dostęp do których dostawców i nimi zarządzać. Skonfiguruj je przed zaproszeniem dostawców, aby każdym dostawcą od początku zajmowały się właściwe osoby.

Obie strony znajdują się w **Settings → Supplier Settings**: **Supplier Group** i **User and Supplier Group Mapping**. Zmieniać je mogą tylko administratorzy.

## Supplier Group

<figure><img src="../../../.gitbook/assets/prior-t015-pl.png" alt="Grupy dostawców z ukrytymi nazwami."><figcaption><p>Grupy dostawców z ukrytymi nazwami.</p></figcaption></figure>

Grupy dostawców kategoryzują dostawców, na przykład według typu, regionu lub roli. Grupa jest opisana dwiema nazwami:

| Pole | Znaczenie |
| --- | --- |
| **Group API Name** | Nazwa techniczna używana przez integracje. |
| **Group Name** | Nazwa wyświetlana użytkownikom. |

* Kliknij **+ New**, aby utworzyć grupę.
* Użyj menu z trzema kropkami w każdym wierszu, aby edytować lub usunąć grupę.

{% hint style="warning" %}
**Group API Name** jest używana przez integracje. Zanim zmienisz nazwę grupy lub ją usuniesz, sprawdź, gdzie jest używana.
{% endhint %}

## User and Supplier Group Mapping

<figure><img src="../../../.gitbook/assets/prior-t016-pl.png" alt="Przypisywanie użytkowników do grup dostawców."><figcaption><p>Przypisywanie użytkowników do grup dostawców.</p></figcaption></figure>

Mapowanie przypisuje Twoich użytkowników do grup dostawców. Kontroluje to, którzy pracownicy mogą uzyskiwać dostęp do których zestawów dostawców i nimi zarządzać. Na przykład kierownik zakupów może być przypisany do wszystkich grup dostawców, a kierownik projektu tylko do grup dostawców należących do jego projektów.

Każda grupa jest pokazana jako rozwijana sekcja z listą przypisanych użytkowników i liczbą członków.

* Kliknij **+ New** w obrębie grupy, aby dodać mapowanie użytkownika.
* Użyj menu z trzema kropkami, aby usunąć mapowanie.

Jeśli użytkownik nie widzi dostawców, za których odpowiada, sprawdź, czy jest przypisany do odpowiedniej grupy dostawców.

**Powiązane instrukcje** · [Ustawienia Dostawcy](README.md)
