# IDM ACL Updater

## Przegląd

ACL (Access Control List, lista kontroli dostępu) w Infor IDM określa, kto może widzieć dokument lub z nim pracować. Moduł IDM ACL Updater zarządza listami ACL dokumentów, które DocBits eksportuje do Infor IDM. Przechowuje mapowanie z typu dokumentu Infor i jego dotychczasowego statusu ACL na nowy status ACL, dzięki czemu wyeksportowany dokument otrzymuje właściwe prawa dostępu.

Na przykład mapowanie może określać, że dokumenty jednego typu dokumentu IDM ze statusem ACL „A” otrzymują po eksporcie status „B” (wartości są przykładowe; użyj nazw ACL zdefiniowanych w Twoim IDM).

## Instrukcje aktywacji

Aby aktywować moduł ACL-Updater, wykonaj następujące kroki:

1. Przejdź do **Ustawienia → Przetwarzanie dokumentów → Moduł → Document Integration** (grupa na pasku bocznym **Przetwarzanie dokumentów**).
2. W sekcji **Typ dokumentu** włącz **IDM ACL Updater**.

Po aktywowaniu modułu możesz wybrać **ION plik mapowania** do użycia.

<figure><img src="../../../../.gitbook/assets/IDM-ACL-UPDATER1.png" alt=""><figcaption></figcaption></figure>

### Dodawanie informacji ACL

Aby dodać informację ACL, kliknij przycisk **Dodaj**. Następnie możesz określić następujące szczegóły:

* **IDM Document Type**
* **Current IDM ACL Status**
* **New IDM ACL Status**

<figure><img src="../../../../.gitbook/assets/IDM-ACL-UPDATER2.png" alt="" width="563"><figcaption></figcaption></figure>

{% hint style="warning" %}
Błędne mapowanie nadaje wyeksportowanym dokumentom niewłaściwe prawa dostępu w Infor IDM. Najpierw przetestuj mapowanie na mało krytycznym typie dokumentu.
{% endhint %}

**Powiązane instrukcje** · [Moduł](README.md)
