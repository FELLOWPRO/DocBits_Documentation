# Pierwszy i Sąsiedni

Ta polityka jest przeznaczona do łańcuchów zatwierdzania opartych na miejscu powstawania kosztów i zamawiającym. Zwraca dwa wyniki: wynik pierwszej reguły, której warunki są prawdziwe, oraz wynik drugiej reguły, powiązanej z pierwszą poprzez **zamawiającego (requisitioner)**.

Jak to działa:

1. Reguły są sprawdzane od góry do dołu. Pierwsza reguła, której wszystkie warunki są prawdziwe, daje pierwszy wynik, zazwyczaj użytkownika.
2. DocBits szuka następnie reguły, która ma warunek na polu **requisitioner** o wartości równej użytkownikowi zwróconemu przez pierwszą regułę i której pozostałe warunki są również prawdziwe. Jej wynik staje się drugim wynikiem, na przykład kolejną osobą zatwierdzającą w łańcuchu.
3. Jeśli w kroku 1 żadna reguła nie pasuje, drzewo decyzyjne zgłasza, że nie znaleziono pasujących warunków dla miejsca powstawania kosztów i użytkownika.

Ponieważ polityka zależy od pól **requisitioner** i miejsca powstawania kosztów, używaj jej tylko dla drzew łańcuchów zatwierdzania tego rodzaju. Dla wszystkich innych decyzji użyj polityki [Pierwszy](first-policy.md), [Kolejność reguł](rule-order-policy.md) lub innej.

Aby uzyskać pierwsze dopasowanie i po prostu regułę bezpośrednio pod nim, użyj zamiast tego polityki **First & Next**.
