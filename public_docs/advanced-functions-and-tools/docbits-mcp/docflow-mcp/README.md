# DocFlow MCP

DocFlow stellt einen **Model Context Protocol (MCP)**-Server bereit, mit dem KI-Assistenten Workflows und Partner-Workflow-Karten programmatisch verwalten können. Jeder MCP-kompatible Client – Claude Code, Claude Desktop, OpenAI Codex oder eigene Integrationen – kann sich verbinden und diese Tools nutzen.

## Was können Sie tun?

Mit DocFlow MCP können Sie:

- **Erweiterte Workflows auflisten, erstellen, aktualisieren und löschen**
- **Workflows testen** mit echten oder simulierten Dokumenten
- **Eigene Workflow-Karten erstellen** mit dem Partner Card SDK
- **Einreichungen von Partner-Workflow-Karten validieren, testen, genehmigen und verwalten**
- **Workflow-Karten importieren** direkt aus GitHub-Repositories

## Tools-Übersicht

DocFlow MCP gruppiert seine Tools in die folgenden Kategorien. Die Workflows selbst werden im DocFlow Designer erstellt und bearbeitet; das MCP liest, testet, führt sie aus und löscht sie. Die meisten Workflow- und Card-SDK-Tools bilden bestehende REST-Endpunkte ab – siehe die API-Referenz. Die folgenden Kategorien decken die MCP-spezifische Oberfläche und die Workflow-Konzepte ab, die Sie für die Nutzung benötigen.

### Workflow-Verwaltung

| Tool | Beschreibung |
|------|-------------|
| `list_workflows` | Alle Workflows der aktuellen Organisation auflisten |
| `get_workflow` | Details eines bestimmten Workflows anhand der ID abrufen |
| `delete_workflow` | Einen Workflow anhand der ID löschen |
| `list_workflow_variables` / `set_workflow_variable` | Workflow-Variablen lesen und setzen |

### Workflow-Tests

| Tool | Beschreibung |
|------|-------------|
| `test_advanced_workflow` | Eine erweiterte Workflow-Ausführung mit optionalem Dokument testen |
| `run_workflow_with_assertions` | Variablen vorbelegen, einen Workflow mit dem echten Executor ausführen und das Ergebnis prüfen |
| `list_test_scenarios` | Alle Workflow-Testszenarien auflisten |
| `list_cards` | Verfügbare Workflow-Karten/Aktionen auflisten |
| `search_workflow_logs` / `get_workflow_log_detail` | Workflow-Läufe finden und untersuchen |

### Card SDK Verwaltung

| Tool | Beschreibung |
|------|-------------|
| `sdk_list_submissions` | Alle Einreichungen von Partner-Workflow-Karten auflisten |
| `sdk_get_submission_status` | Validierungsstatus einer Einreichung abrufen |
| `sdk_approve_card` | Eine validierte Partner-Workflow-Karte genehmigen (Admin) |
| `sdk_reject_card` | Eine Einreichung einer Partner-Workflow-Karte ablehnen (Admin) |
| `sdk_delete_submission` | Eine Einreichung deaktivieren oder löschen (Admin) |
| `sdk_list_cards_picker` | Alle aktivierten Workflow-Karten mit Rollen-Flags auflisten |

### Card SDK Entwicklung

| Tool | Beschreibung |
|------|-------------|
| `sdk_create_card` | Eine neue Partner-Workflow-Karte aus Quellcode erstellen |
| `sdk_validate_card` | Validierungs-Pipeline ohne Speichern ausführen |
| `sdk_test_card` | Eine Workflow-Karte in einer Sandbox-Umgebung ausführen |
| `sdk_import_github` | Eine Partner-App von GitHub importieren |

## Erste Schritte

1. [MCP-Client einrichten](setup-and-configuration.md)
2. Mehr über die [Workflow-Tools](workflow-tools.md) erfahren
3. Die [Card SDK Tools](card-sdk-tools.md) erkunden
4. Den End-to-End-[Beispielen](examples.md) folgen

{% hint style="info" %}
DocFlow MCP verwendet **Streamable HTTP**-Transport. Der Server-Endpunkt ist `/v3/mcp/` auf dem DocFlow-Host (z. B. `https://docflow.docbits.com/v3/mcp/`). Die vollständige URL-Liste finden Sie unter [Setup & Configuration](setup-and-configuration.md).
{% endhint %}
