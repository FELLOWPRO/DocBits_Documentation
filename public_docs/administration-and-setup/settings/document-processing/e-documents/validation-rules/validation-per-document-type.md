# Validatie voor elk documenttype

Beheerders bepalen per documenttype of DocBits binnenkomende e-facturen valideert en of een mislukte controle het document blokkeert. Elke wijziging wordt bevestigd en vastgelegd in het [wijzigingslogboek](validation-change-log.md).

> Alleen **organisatiebeheerders** kunnen deze instellingen wijzigen.

## De tabel

Ga naar **Instellingen → Documentverwerking → E-documenten → Validatie van elektronische facturen**. Het tabblad **Regels en beleid** begint met de tabel **Validatie voor elk documenttype**.

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-settings-nl-20261104.png" alt="Validatie en blokkering per documenttype"><figcaption><p>De tabel met de schakelaars Ingeschakeld en Blokkeren.</p></figcaption></figure>

De tabel heeft vier kolommen: **Document Type**, **Ingeschakeld**, **Blokkeren** en **Accepted Versions And Profiles**. Documenttypen worden met hun weergavenaam getoond, bijvoorbeeld Invoice of Credit Note.

| Schakelaar | Wat hij doet |
| --- | --- |
| **Ingeschakeld** | DocBits valideert elke binnenkomende e-factuur van dit documenttype en slaat een [validatierapport](validation-report.md) op. |
| **Blokkeren** | Een bevinding die een fout is, stopt het document. Het krijgt de status **Error**. Als blokkeren uit staat, slaat DocBits het rapport op en gaat het document verder. U kunt **Blokkeren** alleen inschakelen als **Ingeschakeld** aan staat. |

Beide schakelaars tonen **On** of **Off**. De kolom **Accepted Versions And Profiles** toont de geaccepteerde XRechnung-versies en ZUGFeRD- / Factur-X-profielen die voor het documenttype gelden, zoals ingesteld bij [Validatie-instellingen en geaccepteerde versies](validation-setup.md). Heeft een documenttype instellingen voor subtypen, dan toont de tabel ernaast de opmerking "Subtype-instellingen hebben voorrang op dit beleid.".

Wanneer wijzigen: schakel **Ingeschakeld** in voor documenttypen die regelmatig als e-factuur binnenkomen. Schakel **Blokkeren** in zodra u de regels vertrouwt en ongeldige facturen wilt tegenhouden voordat ze uw proces bereiken. Risico van **Blokkeren**: facturen met een fout worden pas verwerkt nadat ze zijn gecorrigeerd of afgewezen; begin dus met **Blokkeren** uit als u twijfelt (zie **Migratie / Testen** in de installatiewizard).

## Een instelling wijzigen

1. Selecteer de schakelaar die u wilt wijzigen.
2. DocBits toont **Bevestig de wijziging in de validatie** met het documenttype en de wijziging, bijvoorbeeld _Invoice: Blocking → On_, en een regel die aangeeft wat er gebeurt, bijvoorbeeld "New documents of this type are checked.".

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-confirm-nl.png" alt="Het dialoogvenster Bevestig de wijziging in de validatie"><figcaption><p>Elke wijziging vraagt om een bevestiging</p></figcaption></figure>

3. Lees de opmerking: **Reeds opgeslagen rapporten blijven ongewijzigd.** De wijziging geldt alleen voor nieuwe controles, ook wanneer u de verwerking van een document opnieuw start.
4. Selecteer **Wijziging bevestigen**, of **Cancel** om de oude instelling te behouden.

Als u de rechten niet hebt, toont DocBits een melding dat een organisatiebeheerder vereist is, en verandert er niets.

## Gerelateerde pagina's

* [Validatie van elektronische facturen](./)
* [Wijzigingslogboek](validation-change-log.md)
* [Validatie-instellingen en geaccepteerde versies](validation-setup.md)
* [Validatierapport](validation-report.md)
* [E-factuurvalidatie in- of uitschakelen](../#e-factuurvalidatie-in--of-uitschakelen)
