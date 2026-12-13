# Automatyczny eksport przy zgodności z PO wynoszącej 100%

## Przegląd

Przełącznik **Automatyczny eksport, jeśli zamówienie zostało dopasowane w 100%** decyduje, czy **Auto Match** na ekranie dopasowania zamówienia zakupu może również wyeksportować fakturę. Jest to przełącznik dla całej organizacji i pozostaje wyłączony, dopóki go nie włączysz. Zamówienie zakupu jest tylko punktem odniesienia do porównania; ta opcja nie eksportuje samego zamówienia.

## Jak to działa

Przy **włączonym** przełączniku otwarcie ekranu dopasowania zamówienia zakupu dla faktury (przyciskiem **PO** na ekranie walidacji lub z dashboardu) automatycznie uruchamia dopasowanie. Gdy wynikiem jest pełne dopasowanie (lub status „brak pozycji PO do dopasowania”) i żadna kwota nie czeka na rozstrzygnięcie, DocBits od razu eksportuje fakturę, bez dodatkowego kliknięcia. Przy **wyłączonym** przełączniku ta akcja niczego nie eksportuje; użytkownik sprawdza dopasowanie i eksportuje ręcznie. Kontrola jest egzekwowana także po stronie serwera: żądanie eksportu opierające się na auto match jest odrzucane, dopóki przełącznik jest wyłączony.

Przełącznik **nie** zmienia automatycznego eksportu podczas importu ani w workflowie DocFlow. Tam decydują wynik dopasowania PO i ustawienia typu dokumentu. Dla typu dokumentu uprawnienie **Auto Match and Export permission** (typ dokumentu **More settings → Purchase Order**) jest drugą kontrolą tej akcji, więc jeśli faktura nie jest eksportowana zgodnie z oczekiwaniami, sprawdź obie.

{% hint style="warning" %}
Gdy ta opcja jest włączona, faktury spełniające warunki są eksportowane bez dalszej ręcznej kontroli dopasowania do PO. Upewnij się, że kryteria dopasowania PO są wiarygodne, zanim ją włączysz. Ustawienie jest wyłączone, dopóki go nie włączysz.
{% endhint %}

## Korzyści

Mniej kroków ręcznych przy fakturach w pełni zgodnych z PO: dopasowanie i eksport odbywają się w jednej akcji.

## Użycie

1. **Włączenie funkcji:**
   * Otwórz **Ustawienia** → **Moduł** → **Zamówienia i finanse** → **Zamówienie zakupu** (grupa na pasku bocznym **Przetwarzanie dokumentów**). Tę stronę mogą otworzyć tylko administratorzy.
   * Włącz przełącznik **Automatyczny eksport, jeśli zamówienie zostało dopasowane w 100%**. Zapisuje się od razu; nie ma przycisku **Zapisz**.

<figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-pl.png" alt="Strona Zamówienia i finanse z otwartą kartą Zamówienie zakupu; Automatyczny eksport, jeśli zamówienie zostało dopasowane w 100% to pierwszy przełącznik."><figcaption><p><strong>Automatyczny eksport, jeśli zamówienie zostało dopasowane w 100%</strong> to pierwszy przełącznik karty Zamówienie zakupu.</p></figcaption></figure>

2. **Monitorowanie przetwarzania:**
   * Otwórz ekran dopasowania zamówienia zakupu dla faktury i sprawdź status jej dopasowania i eksportu.
   * Jeśli nie została wyeksportowana mimo zgodności 100%, sprawdź konfigurację eksportu typu dokumentu, **Auto Match and Export permission** i oczekujące zadania.
3. **Kontrola konfiguracji:**
   * Upewnij się, że kryteria dopasowania i ustawienia eksportu odpowiadają zamierzonemu procesowi.
   * Regularnie przeglądaj wyeksportowane faktury i wyjątki.

## Kiedy używać tej funkcji?

Użyj jej przy dużych wolumenach rutynowych zakupów, w których ilości i ceny są spójne, na przykład przy cyklicznych dostawach od tych samych dostawców, oraz gdy w pełni dopasowane faktury mają być eksportowane bez dalszej kontroli. Przełącznik jest przeznaczony dla administratora finansowego, który ufa regułom dopasowania PO.

**Powiązane instrukcje** · [Moduł](README.md)
