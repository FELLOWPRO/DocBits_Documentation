# Układy według źródła

{% embed url="https://youtu.be/-m45XGiIeig" %}
Ustawienie Origin w DocBits wyjaśnione: Standardy krajowe dla formatów dat i liczb
{% endembed %}

DocBits doskonale radzi sobie z dostosowywaniem układów dokumentów zgodnie z ich pochodzeniem geograficznym, jednocześnie standaryzując elementy takie jak formaty walut na podstawie ustawień przeglądarki użytkownika. Przyjrzyjmy się, jak można wykorzystać Layout Builder do dostosowania układów dla różnych pochodzeń, takich jak USA i Niemcy.

{% hint style="info" %}
Ta strona opisuje kreator oparty na pochodzeniu. Jest używany dla typów dokumentów, dla których **Manage Layouts** jest wyłączone: link **Layouts** na karcie typu dokumentu otwiera **Layouts & Selection Rules**, a układy otwierają się w tym kreatorze z selektorem pochodzenia w lewym górnym rogu. Jeśli **Manage Layouts** jest włączone, układ wybierają reguły wyboru, a pochodzenie jest tylko jednym z wielu warunków; zobacz [Reguły wyboru układu](../../settings/global-settings/document-types/layout-manager/layout-selection-rules.md).
{% endhint %}

<figure><img src="../../../.gitbook/assets/s150-origin_layout_1-pl.png" alt="Kreator układów z polskimi elementami sterowania."><figcaption><p>Kreator układów z polskimi elementami sterowania.</p></figcaption></figure>

## **Zrozumienie dostosowania opartego na pochodzeniu**

* Standaryzacja waluty i formatu: Niezależnie od waluty lub formatu oryginalnego dokumentu, DocBits konwertuje te elementy na standardowy format ISO na serwerze, zgodnie z ustawieniami przeglądarki użytkownika.
* Dostosowanie układu geograficznego: System umożliwia dostosowanie układów dokumentów na podstawie ich pochodzenia geograficznego. Oznacza to, że możesz definiować określone pola i formaty dla dokumentów z różnych krajów.

## **Przykład: układy USA vs. Niemcy**

* Układ USA: Dla faktury amerykańskiej możesz uwzględnić pola dla podatku miejskiego (city tax), zgodnie z powszechną strukturą podatkową w USA.
* Układ Niemcy: W przeciwieństwie do tego, niemiecki układ faktury może pomijać pole podatku miejskiego, ponieważ nie jest to standardowa opłata w Niemczech.

## **Korzystanie z Layout Builder**

* Wybierz Origin Layout: W Layout Builder wybierz pochodzenie w selektorze w lewym górnym rogu. Wczytuje to układ tego pochodzenia; jeśli jeszcze go nie ma, DocBits go tworzy. Jeśli masz niezapisane zmiany, DocBits najpierw o to zapyta.
* Dostosuj pola: Dostosuj układ, dodając lub usuwając pola. Na przykład dodaj „City Tax" dla układu USA.
* Zastosuj i przetestuj: Po dostosowaniu zastosuj układ do swoich dokumentów i przetestuj, aby zapewnić dokładność.

<figure><img src="../../../.gitbook/assets/origin_layout_2.svg" alt="Czterokrokowy przepływ: wybierz układ pochodzenia, dostosuj pola, zastosuj układ, przetestuj dokładność"><figcaption></figcaption></figure>

## **Wskazówki dotyczące skutecznego dostosowania**

* Zrozum różnice regionalne: Zapoznaj się z niuansami podatkowymi i formatowymi różnych regionów.
* Konsekwentne aktualizacje: Regularnie aktualizuj swoje układy, aby odzwierciedlać wszelkie zmiany w przepisach regionalnych.
* Opinie użytkowników: Wykorzystuj opinie użytkowników z różnych regionów, aby dalej udoskonalać układy.

## Zastosowanie układu domyślnego do wielu pochodzeń

Gdy chcesz zastosować układ domyślny do wielu pochodzeń, wybierz ikonę **Apply Default layout to Origins** w nagłówku kreatora.

<figure><img src="../../../.gitbook/assets/s150-origin_layout_3-pl.png" alt="Wybór pochodzenia w Layout Builder; skonfigurowane nazwy pochodzeń pozostają bez zmian."><figcaption><p>Wybór pochodzenia w Layout Builder; skonfigurowane nazwy pochodzeń pozostają bez zmian.</p></figcaption></figure>

Pojawi się okno popup, w którym możesz wybrać pochodzenia, do których chcesz zastosować układ domyślny. Możesz użyć **Select All** lub **Unselect All**, aby szybko zarządzać wyborem. Okno popup wyświetla liczbę aktualnie wybranych pochodzeń.

<figure><img src="../../../.gitbook/assets/s150-origin_layout_4-pl.png" alt="Okno zastosowania układu domyślnego do wybranych pochodzeń."><figcaption><p>Okno zastosowania układu domyślnego do wybranych pochodzeń.</p></figcaption></figure>

Po dokonaniu wyboru kliknij **Apply to Origins**. Komunikat o sukcesie potwierdzi, że pochodzenia zostały zaktualizowane.
