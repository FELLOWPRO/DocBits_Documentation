# Uw eerste factuur in 15 minuten

Werk in een testomgeving zonder automatische goedkeuring, verzending of export naar productie. Zonder uploadrechten kunt u het bestand en de opgeslagen resultaten offline controleren.

## 0–3 min · Workflow-oefenpakket

Download het oefenpakket en open de voorbeeldfactuur. Controleer nummer en valuta. De factuur is fictief en mag niet worden betaald.

**WF-TRAINING-001** · EUR · `training-invoice.pdf` · [Workflow-oefenpakket](../administration-and-setup/workflow/workflow-training-kit.md)

[Klant · facturen ontbreken](50-cases.md#chat-1)

## 3–6 min · Handmatige Import

Importeer de pdf één keer in de testorganisatie. Noteer het document-ID. Duurt het langer dan verwacht, bekijk dan de historie en zoek op nummer voordat u opnieuw uploadt.

[Handmatige Import](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) · [Documentstatus](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) · [Documentstroom](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

[Junior consultant · creditnota’s instellen](50-cases.md#chat-2)

## 6–10 min · Validatiescherm

Vergelijk beide regels met het origineel. Controleer bij verschillen achtereenvolgens de OCR-tekst, de veldkoppeling en de validatieregel.

| Regels | Netto | Belasting | Totaal |
| --- | --- | --- | --- |
| 10 × 100 + 5 × 100 | 1 500 EUR | 285 EUR | 1 785 EUR |

[Koptekstveldcontrole: waar de gegevens vandaan komen](../end-user-and-partner-section/end-user-section/validation-screen/header-field-check.md) · [Automatische controles op het validatiescherm](../end-user-and-partner-section/end-user-section/validation-screen/automatic-checks-on-the-validation-screen.md) · [Ontbrekend Tekst in OCR Extractie](../end-user-and-partner-section/end-user-section/validation-screen/troubleshooting/missing-text-in-ocr-extraction.md)

[Senior consultant · een regel controleren](50-cases.md#chat-3)

## 10–15 min · Advanced-praktijkvoorbeeld: factuurrouting

Bekijk de opgeslagen testresultaten. Bedragen boven 1.000 EUR gaan ter controle, ook deze factuur. Een simulatie bewijst geen goedkeuring of boeking in het ERP.

[Organisatiebeheerder · QR-code-extractie wijzigen](50-cases.md#chat-5)

[Advanced-praktijkvoorbeeld: factuurrouting](../administration-and-setup/workflow/advanced-workflow-case-study.md) · [Factuurgoedkeuringen configureren en testen](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md) · [Goedkeuringsgeschiedenis](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

## Acceptatietests

Valideer de structuur voordat u de werking test. Elk JSON-geval varieert de invoer afzonderlijk. Controleer alle zeven opgeslagen resultaten met het meegeleverde script.

| JSON | EUR | Verwacht resultaat |
| --- | --- | --- |
| `above` | 1 785 | `REVIEW` |
| `below` | < 1 000 | `STANDARD` |
| `boundary` | 1 000 | `STANDARD` |
| `just-above` | 1 000.01 | `REVIEW` |
| `missing` · `invalid-number` | — | `DATA_ERROR` |
| `other-invoice` | — | `failed_condition` |

[Workflow-oefenpakket](../administration-and-setup/workflow/workflow-training-kit.md) · `python3 verify_results.py` · `acceptance-record-template.json`

Korte video · [Een Workflow valideren](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/36815467f9d6d7ef/index.html?v=short-workflow-validate) · [Ondertiteling](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/nl.vtt)

* `00:00` · Valideren controleert de opbouw van de Workflow
* `00:16` · Klik op een melding om de kaart te vinden
* `00:26` · Geen meldingen: de Workflow is geldig
* `00:33` · Eerst valideren, dan testen

## Het doelsysteem na goedkeuring controleren

**M3** · Vergelijk bedrijf, factuurnummer, bedrag en transactierespons. [Diagnosehandleiding voor M3-API-export](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

**LN** · Controleer de toewijzing van belastingen en regels en het externe nummer. [LN-configuratie](../infor-integration-and-configuration/exporting-to-infor/ln/ln-configuration.md)

**IDM** · Zoek in het archief op type en sleutel. Een gevonden document bewijst geen boeking. [Exporteren naar IDM](../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md)

[Checklist voor LN- en CSD-integraties](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) · [Mapping voor documentexport](../infor-integration-and-configuration/exporting-to-infor/document-export-mapping.md)

Volgende stap · [50 praktijkvoorbeelden per taak](50-cases.md) · [Wat wilt u doen in DocBits?](README.md)
