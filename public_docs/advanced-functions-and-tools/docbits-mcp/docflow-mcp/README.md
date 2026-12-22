# DocFlow MCP

DocFlow udostępnia serwer **Model Context Protocol (MCP)**, który pozwala asystentom AI programowo zarządzać przepływami pracy i kartami partnerskimi. Każdy klient zgodny z MCP — Claude Code, Claude Desktop, OpenAI Codex lub niestandardowe integracje — może się połączyć i korzystać z tych narzędzi.

## Co możesz zrobić?

Dzięki DocFlow MCP możesz:

- **Wyświetlać, tworzyć, aktualizować i usuwać** zaawansowane przepływy pracy
- **Testować przepływy pracy** przy użyciu prawdziwych lub symulowanych dokumentów
- **Budować niestandardowe karty** przy użyciu Partner Card SDK
- **Walidować, testować, zatwierdzać i zarządzać** zgłoszeniami kart partnerskich
- **Importować karty** bezpośrednio z repozytoriów GitHub

## Przegląd narzędzi

DocFlow MCP dzieli swoje narzędzia na następujące kategorie. Same przepływy pracy są tworzone i edytowane w projektancie DocFlow; MCP odczytuje, testuje, uruchamia i usuwa je. Większość narzędzi przepływów pracy i Card SDK odwzorowuje istniejące punkty końcowe REST — ich opis znajdziesz w dokumentacji API. Poniższe kategorie obejmują funkcje specyficzne dla MCP oraz koncepcje przepływów pracy potrzebne do korzystania z nich.

### Zarządzanie przepływami pracy

| Narzędzie | Opis |
|------|-------------|
| `list_workflows` | Wyświetla wszystkie przepływy pracy dla bieżącej organizacji |
| `get_workflow` | Pobiera szczegóły określonego przepływu pracy według ID |
| `delete_workflow` | Usuwa przepływ pracy według ID |
| `list_workflow_variables` / `set_workflow_variable` | Odczytuje i ustawia zmienne przepływu pracy |

### Testowanie przepływów pracy

| Narzędzie | Opis |
|------|-------------|
| `test_advanced_workflow` | Testuje wykonanie zaawansowanego przepływu pracy z opcjonalnym dokumentem |
| `run_workflow_with_assertions` | Inicjalizuje zmienne, uruchamia przepływ pracy za pomocą rzeczywistego egzekutora i sprawdza wynik |
| `list_test_scenarios` | Wyświetla wszystkie scenariusze testowe przepływu pracy |
| `list_cards` | Wyświetla dostępne karty/akcje przepływu pracy |
| `search_workflow_logs` / `get_workflow_log_detail` | Wyszukuje i sprawdza uruchomienia przepływu pracy |

### Zarządzanie Card SDK

| Narzędzie | Opis |
|------|-------------|
| `sdk_list_submissions` | Wyświetla wszystkie zgłoszenia kart partnerskich |
| `sdk_get_submission_status` | Pobiera status walidacji zgłoszenia |
| `sdk_approve_card` | Zatwierdza zwalidowaną kartę partnerską (administrator) |
| `sdk_reject_card` | Odrzuca zgłoszenie karty partnerskiej (administrator) |
| `sdk_delete_submission` | Dezaktywuje lub usuwa zgłoszenie (administrator) |
| `sdk_list_cards_picker` | Wyświetla wszystkie włączone karty z flagami ról |

### Rozwój Card SDK

| Narzędzie | Opis |
|------|-------------|
| `sdk_create_card` | Tworzy nową kartę partnerską na podstawie kodu źródłowego |
| `sdk_validate_card` | Uruchamia potok walidacji bez zapisywania |
| `sdk_test_card` | Wykonuje kartę w środowisku sandbox |
| `sdk_import_github` | Importuje aplikację partnerską z GitHub |

## Pierwsze kroki

1. [Skonfiguruj swojego klienta MCP](setup-and-configuration.md)
2. Zapoznaj się z [Narzędziami przepływów pracy](workflow-tools.md)
3. Odkryj [Narzędzia Card SDK](card-sdk-tools.md)
4. Poznaj kompleksowe [Przykłady](examples.md) od początku do końca

{% hint style="info" %}
DocFlow MCP korzysta z transportu **Streamable HTTP**. Punkt końcowy serwera to `/v3/mcp/` na hoście DocFlow (na przykład `https://docflow.docbits.com/v3/mcp/`). Pełną listę adresów URL znajdziesz w [Konfiguracji i instalacji](setup-and-configuration.md).
{% endhint %}
