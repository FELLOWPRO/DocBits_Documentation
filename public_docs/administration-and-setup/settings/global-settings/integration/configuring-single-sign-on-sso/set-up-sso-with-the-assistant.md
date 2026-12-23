---
description: >-
  Settings Assistant przeprowadzi Cię przez konfigurację SSO: wartości, pliki,
  prawdziwe logowanie testowe i, na życzenie, później ostrzejsze logowanie.
---

# Konfigurowanie SSO za pomocą Settings Assistant

Settings Assistant prowadzi Cię przez jednokrotne logowanie (SSO) krok po kroku. Pokazuje wartości DocBits potrzebne u dostawcy tożsamości, sprawdza plik, który od niego otrzymasz, czeka na prawdziwe logowanie testowe, a potem proponuje zabezpieczenie logowania. Każdy krok wykonany u dostawcy potwierdzasz. DocBits niczego nie zmienia bez Twojego kliknięcia.

Wolisz zrobić to ręcznie? Zobacz [Konfigurowanie jednokrotnego logowania (SSO)](README.md).

## Zanim zaczniesz

* Jesteś administratorem swojej organizacji w DocBits.
* Ty lub ktoś z Twojego zespołu ma dostęp administratora do dostawcy tożsamości: Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID lub innego dostawcy SAML 2.0.
* Masz użytkownika testowego z **tym samym adresem e-mail** w DocBits i u dostawcy.

## Rozpocznij konfigurację

Otwórz Settings Assistant i zapytaj na przykład:

* „Skonfiguruj SSO”
* „Jak połączyć Infor SSO?”
* „Użytkownicy mają logować się tylko przez SSO”

Następnie kliknij pod odpowiedzią **Skonfiguruj SSO krok po kroku**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-chat-20261223-pl.png" alt="Odpowiedź Settings Assistant na pytanie o SSO z przyciskiem Skonfiguruj SSO krok po kroku"><figcaption><p>Asystent proponuje konfigurację z przewodnikiem pod swoją odpowiedzią.</p></figcaption></figure>

Możesz też otworzyć **Settings → System & Administration → Integration & SSO** i kliknąć **Skonfiguruj SSO z asystentem**. Najszybszy sposób: wpisz `/sso` na czacie, a konfiguracja otworzy się od razu.

Asystent prosi o potwierdzenie tego, co zostało zrobione u dostawcy, i oznacza każdy ukończony krok znacznikiem. Kliknij ukończony krok, aby zobaczyć go ponownie. Możesz przerwać w dowolnej chwili: asystent wznowi pracę od kroku, na którym skończono.

{% hint style="info" %}
Jeśli widzisz komunikat _Konfiguracja SSO nie jest jeszcze dostępna dla tej organizacji_, skorzystaj z [instrukcji ręcznej](README.md).
{% endhint %}

## Przykład: łączenie z Infor OS Portal V2

W tym przykładzie Anna jest administratorką firmy demonstracyjnej, a Ben użytkownikiem testowym.

### 1. Wybierz dostawcę

Wybierz **Infor OS Portal V2** i kliknij **Dalej**. Od tego wyboru zależą wszystkie kolejne kroki, nazwy pól i ścieżki w menu.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-provider-20261223-pl.png" alt="Wybór dostawcy z opcjami Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID i Inny dostawca SAML"><figcaption><p>Wybierz dostawcę tożsamości swojej organizacji.</p></figcaption></figure>

### 2. Pobierz wartości z DocBits

Asystent pokazuje **Entity ID**, **SSO URL** i **SLO URL** Twojej organizacji oraz udostępnia certyfikat i metadane jako pliki.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-values-20261223-pl.png" alt="Wartości DocBits z Entity ID, SSO URL i SLO URL oraz linkami Pobierz certyfikat i Pobierz metadane"><figcaption><p>Wartości i pliki DocBits dla Twojego dostawcy.</p></figcaption></figure>

### 3. Utwórz DocBits w Infor

Asystent podaje ścieżkę w menu Infor i wymienia każde pole wraz z wartością. Skopiuj każdą wartość do pola o tej samej nazwie i użyj pobranego certyfikatu jako **Signing Certificate**. Gdy dostawca usług zostanie zapisany w Infor, kliknij **Tak, utworzono**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-register-20261223-pl.png" alt="Tabela z polami Infor, wartością DocBits dla każdego pola i przyciskami kopiowania, z otwartym tekstem pomocy"><figcaption><p>Każde pole Infor z wartością DocBits. <strong>Potrzebuję pomocy</strong> otwiera wyjaśnienie.</p></figcaption></figure>

{% hint style="info" %}
Nazwy pól i ścieżki w menu są podane po angielsku, tak jak używa ich dostawca. Pod każdym polem przeczytasz, co ono oznacza.
{% endhint %}

### 4. Wyeksportuj metadane w Infor

W Infor otwórz zapisanego dostawcę usług i wybierz **View → Export SAML Metadata**. Zapisz plik i kliknij **Tak, wyeksportowano**.

### 5. Prześlij metadane do DocBits

Wpisz **Identyfikator tenanta** i wybierz plik z kroku 4. DocBits sprawdza plik i pokazuje wystawcę, adres logowania oraz datę wygaśnięcia certyfikatu. Jeśli się zgadzają, kliknij **Zapisz metadane**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-upload-20261223-pl.png" alt="Wynik sprawdzenia pliku z wystawcą, adresem logowania i datą wygaśnięcia certyfikatu oraz przyciskiem Zapisz metadane"><figcaption><p>DocBits sprawdza plik, zanim go zapiszesz.</p></figcaption></figure>

Jeśli wybierzesz niewłaściwy plik, asystent o tym poinformuje. Najczęściej zamiast właściwego pliku trafia tu plik DocBits z kroku 2:

<figure><img src="../../../../../.gitbook/assets/sso-assistant-wrong-file-20261223-pl.png" alt="Komunikat, że wybrany plik to plik DocBits z kroku 2 i że potrzebne są metadane dostawcy"><figcaption><p>Wybrano plik DocBits zamiast pliku Infor.</p></figcaption></figure>

Przez 15 minut możesz cofnąć przesłanie przyciskiem **Cofnij**.

### 6. Domena SSO

Domena SSO to część adresów e-mail Twoich użytkowników po znaku @, na przykład _firma.pl_. **DocBits dodaje ją i potwierdza**, więc ten krok Cię nie wstrzymuje. Jeśli brakuje domeny, skontaktuj się z pomocą techniczną DocBits.

### 7. Przypisz użytkownika testowego

Przyznaj Benowi w Infor dostęp do DocBits i kliknij **Tak, przypisano**.

### 8. Przetestuj logowanie

Skopiuj link logowania i otwórz go w **oknie prywatnym**, aby Twoja sesja pozostała otwarta. Ben loguje się firmowym loginem. Asystent sam zauważa logowanie.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-test-20261223-pl.png" alt="Krok testowy z linkiem logowania i komunikatem, że asystent czeka na logowanie testowe"><figcaption><p>Asystent czeka na prawdziwe logowanie.</p></figcaption></figure>

Jeśli w ciągu pięciu minut nie nadejdzie logowanie, asystent wymienia typowe przyczyny. Zobacz [Gdy test się nie powiedzie](#gdy-test-się-nie-powiedzie).

### 9. Dodaj kafelek w portalu (opcjonalnie)

Tylko dla Infor OS Portal V2: dodaj DocBits jako kafelek. Użyj zwykłego adresu DocBits, a nie SSO URL. Jeśli nie potrzebujesz kafelka, kliknij **Dalej (dodano lub niepotrzebne)**.

### 10. Potwierdź wynik

Asystent pokazuje, kto się zalogował i kiedy. Jeśli to się zgadza, kliknij **Tak, zgadza się**. SSO jest teraz skonfigurowane.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-confirm-20261223-pl.png" alt="Potwierdzenie, że SSO działa, z nazwą użytkownika testowego i czasem logowania"><figcaption><p>Logowanie testowe dotarło.</p></figcaption></figure>

## Zabezpiecz logowanie

Po potwierdzeniu asystent proponuje cztery punkty. Każdy z nich jest opcjonalny.

| Punkt | Działanie |
|---|---|
| **Administratorzy awaryjni** | Pokazuje, którzy administratorzy nadal mogą logować się hasłem. Musi pozostać co najmniej jeden, aby można było dostać się do DocBits, gdy Twój dostawca jest niedostępny. |
| **Tylko SSO** | Wybrani użytkownicy nie mogą już używać hasła. |
| **Nowi użytkownicy** | Nowi użytkownicy logujący się przez SSO mogą od początku używać tylko SSO. |
| **Wymóg logowania dwuskładnikowego** | Użytkownicy muszą skonfigurować logowanie dwuskładnikowe. |

**Przykład.** Anna chce, aby wszyscy poza administratorami awaryjnymi używali tylko SSO:

1. W punkcie **Tylko SSO** klika **Przełącz**. Administratorzy awaryjni są już zaznaczeni: znacznik oznacza, że użytkownik **zachowuje** hasło.
2. Klika **Podgląd**. Asystent wymienia każdego użytkownika, który zostanie przełączony, i podaje, dlaczego kogoś nie można przełączyć, na przykład dlatego, że użytkownik należy również do innej organizacji.
3. Klika **Tak, wykonaj**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-secure-20261223-pl.png" alt="Cztery punkty bezpiecznego logowania z podglądem, który przełącza dwóch użytkowników na tylko SSO"><figcaption><p>Podgląd wymienia każdego użytkownika, zanim cokolwiek się zmieni.</p></figcaption></figure>

{% hint style="warning" %}
Użytkownicy przełączeni na tylko SSO są natychmiast wylogowywani. Następnie logują się przez Twojego dostawcę tożsamości.
{% endhint %}

Przez 15 minut możesz wycofać zmianę przyciskiem **Cofnij**. Później zmieniaj pojedynczych użytkowników tak, jak opisano w [Logowanie tylko przez SSO](../../company-information/sso-only-sign-in.md).

Na koniec asystent pokazuje podsumowanie: co jest aktywne, a co jeszcze zostało do zrobienia.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-summary-20261223-pl.png" alt="Podsumowanie SSO z liczbą użytkowników z tylko SSO, administratorami awaryjnymi i ustawieniem dla nowych użytkowników"><figcaption><p>Podsumowanie na końcu konfiguracji.</p></figcaption></figure>

## Różnice u innych dostawców

| Dostawca | Co jest inne |
|---|---|
| Infor Ming.le Portal V1 | Ścieżka w menu w kroku 3 to **User Management → Security Administration → Service Provider**. Nie ma kroku z kafelkiem. |
| Microsoft Entra ID | Tworzysz aplikację dla przedsiębiorstw z logowaniem SAML. W kroku 4 pobierasz **Federation Metadata XML**. Nie ma kroku z kafelkiem. |
| Inny dostawca SAML | Nazwy pól mogą się różnić. Poszukaj „IdP metadata” lub „SAML metadata”, aby uzyskać plik do kroku 5. |

## Gdy test się nie powiedzie

| Przyczyna | Co zrobić |
|---|---|
| SSO URL i SLO URL są zamienione miejscami | Porównaj oba pola u dostawcy z krokiem 3. |
| Przesłano niewłaściwy plik | Kliknij **Prześlij inny plik metadanych** i wybierz plik od dostawcy. |
| Adres e-mail jest inny | Użyj tego samego adresu dla użytkownika w DocBits i u dostawcy. |
| Użytkownik nie jest przypisany | Przyznaj użytkownikowi u dostawcy dostęp do DocBits. |

## Powiązane strony

* [Konfigurowanie jednokrotnego logowania (SSO)](README.md)
* [Logowanie tylko przez SSO](../../company-information/sso-only-sign-in.md)
* [Settings Assistant: co potrafi czat](../../../settings-assistant/settings-assistant-chat.md)
