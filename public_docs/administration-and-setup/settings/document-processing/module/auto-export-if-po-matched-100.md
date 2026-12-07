# Automatyczny eksport przy zgodności z PO wynoszącej 100%

## Przegląd

Opcja **Auto Export if PO matched 100%** w module zamówień zakupu (PO) pozwala, aby pełna zgodność z PO umożliwiła dalsze przetwarzanie bieżącej faktury lub dokumentu w kierunku automatycznego eksportu. Zamówienie zakupu stanowi punkt odniesienia do porównania; ta opcja nie eksportuje samego zamówienia.

## Jak to działa

Po włączeniu opcji sprawdzany jest wynik dopasowania bieżącego dokumentu do PO. Zgodność wynosząca 100% spełnia ten warunek dopasowania, ale nie gwarantuje natychmiastowego eksportu. Walidacja dokumentu, skonfigurowany proces eksportu, wymagane zatwierdzenia i oczekujące zadania mogą nadal blokować lub opóźniać eksport. Niepełne dopasowanie normalnie blokuje automatyczny eksport na podstawie tego warunku. Oddzielny atrybut typu dokumentu, `ALLOW_AUTO_EXPORT_FOR_NON_MATCHABLE_PO_LINES`, może dopuścić status `NO_MATCHABLE_PO_LINES`; nie jest częścią strony Module i nie zezwala ogólnie na eksport przy innych stanach niepełnego dopasowania.

{% hint style="warning" %}
Gdy ta opcja jest włączona, faktury spełniające warunki są eksportowane bez dalszej ręcznej kontroli dopasowania do PO. Upewnij się, że kryteria dopasowania PO są wiarygodne, zanim ją włączysz. Ustawienie jest wyłączone, dopóki go nie włączysz.
{% endhint %}

## Korzyści

Mniej kroków ręcznych przy fakturach w pełni zgodnych z PO i spełniających pozostałe wymagania przetwarzania. Termin zależy od pozostałych warunków procesu.

## Użycie

1. **Włączenie funkcji:**
   * Otwórz **Ustawienia** → **Przetwarzanie dokumentów** → **Moduł** → **Zamówienie zakupu** (grupa na pasku bocznym **Przetwarzanie dokumentów**).
   * Włącz przełącznik **Auto Export if PO matched 100%**.

<figure><img src="../../../../.gitbook/assets/po-match-100.png" alt=""><figcaption></figcaption></figure>

2. **Monitorowanie przetwarzania:**
   * Sprawdź status dopasowania, walidacji i eksportu bieżącej faktury.
   * Jeśli nie została wyeksportowana mimo zgodności 100%, sprawdź konfigurację eksportu, wymagane zatwierdzenia i oczekujące zadania.
3. **Kontrola konfiguracji:**
   * Upewnij się, że kryteria dopasowania i ustawienia eksportu odpowiadają zamierzonemu procesowi.
   * Regularnie przeglądaj wyeksportowane faktury i wyjątki.

## Kiedy używać tej funkcji?

Użyj jej przy dużych wolumenach rutynowych zakupów, w których ilości i ceny są spójne, na przykład przy cyklicznych dostawach od tych samych dostawców, oraz gdy kwalifikujące się faktury mają przechodzić dalej automatycznie po spełnieniu wszystkich wymaganych warunków.
