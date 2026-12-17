# Appearance

**Appearance** lets an administrator give the organisation's copy of DocBits its own look: the primary app colour, a colour theme for light and dark mode, corner radius, density, shadows and font. Everyone in the organisation sees the result after their next page load. It never changes layout or what a feature does, only how it is drawn.

> **Access:** Appearance is an admin-only page. Open **Settings → Organization & Access → Appearance**.

## Who can change it

Only organisation admins can open the page and save or reset a theme. Everyone else in the organisation only sees the result.

## Page layout

The header bar at the top right holds four buttons that apply to the whole page:

| Button | What it does |
|---|---|
| **Import JSON** | Loads a theme file (`.json`) into the editor. Nothing is saved until you click **Save**. |
| **Export** | Downloads the theme currently shown in the editor as a `.json` file. Disabled while the theme has an error (for example an invalid override line). |
| **Reset theme** | Removes the saved organisation theme after a confirmation. Disabled while no theme has been saved for the organisation. |
| **Save** | Saves the page: the App-Color and the theme in one step. Disabled until something has changed. |

Below the header the page shows these cards, from top to bottom. On wide screens (1280 px and more) they sit in a column on the left and the **Preview** stays visible on the right; on narrower screens the preview moves below the cards.

| Card | What it holds |
|---|---|
| **Templates** | Three ready-made starter themes (DocBits Default, Christmas, Purple Glossy). **Apply** loads one into the editor (not saved yet); **Download** saves its `.json` file. |
| **App-Color** | The primary colour of the interface, used for example to tell test, sandbox and production environments apart. See [Defining the App-Color](global-settings/company-information/defining-app-color-in-company-settings.md). |
| **General** | Theme name (up to 64 characters), **Font**, **Corner radius**, **Density** and **Shadow**. |
| **Colours** | **Light** and **Dark** tabs with one colour field per colour, grouped into Surfaces, Brand, Neutrals, Status, Charts and, where present, Other. A collapsed, read-only **Derived colours** list shows colours DocBits computes from the ones above (hover states, focus rings and similar). |
| **Advanced overrides** | One `--token: value` line per entry, for the rare case that the controls above do not cover. |

One **Save** covers all cards. There is no separate save for the App-Color.

<figure><img src="../../.gitbook/assets/appearance-page-20261207.png" alt="Appearance page with the header bar, the Templates, App-Color, General and Colours cards and the Preview panel"><figcaption><p>The Appearance page: header bar with Import JSON, Export, Reset theme and Save, the cards on the left and the Preview on the right.</p></figcaption></figure>

{% hint style="warning" %}
**Organisation themes are not available for this organisation.** If the page shows this notice, the theme service does not answer for your organisation, which happens when the organisation is not on the Nova [release channel](global-settings/company-information/README.md#release-channel). Applying templates, saving and resetting the theme are then disabled and the DocBits default theme stays active. The App-Color card keeps working and can still be saved.
{% endhint %}

### Changing colours

Each colour has a swatch (click it to open your browser's colour picker) and a hex field next to it that you can type or paste into. Leave a colour empty to keep the DocBits default for that colour: the field shows the default as placeholder, and the swatch has a dashed border while empty. The clear button next to a field empties it again. Switch the **Light** / **Dark** tab to set the other mode; a colour you do not set for dark mode keeps its own DocBits default for dark and does not copy the light value.

<figure><img src="../../.gitbook/assets/appearance-colours-dark-20261207.png" alt="Colours card on the Dark tab next to the Preview"><figcaption><p>The Colours card on the Dark tab. The Preview shows the result in dark mode.</p></figcaption></figure>

{% hint style="info" %}
Colours are entered as hex: `#rrggbb` or `#rrggbbaa` (with alpha). Names and `rgb()` values are not accepted, even though the error message of the field mentions `rgb()`.
{% endhint %}

### Corner radius, density, shadow and font

* **Corner radius**: `None`, `Small`, `Medium` (default), `Large` or `Extra large`. Controls how rounded cards, buttons, inputs and dialogs are, app-wide.
* **Density**: `Compact`, `Comfortable` (default) or `Spacious`. Controls the height of buttons, inputs and table rows, and the base text size.
* **Shadow**: `None`, `Subtle`, `Default` or `Strong`. Controls how pronounced the shadows of raised elements are.
* **Font**: a short list of bundled fonts (Geist is the DocBits default; also Inter, Roboto, IBM Plex Sans, Source Sans 3, Nunito Sans, Manrope, Kanit, or **System**, the visitor's own system font). Every font is already bundled, so there is nothing to upload.

### Advanced overrides

For a design token the controls above do not expose directly (for example a specific table row height), add a line under **Advanced overrides**:

```
--table-row-h: 30px
```

One override per line, `--token: value`, at most 100 lines, each value up to 64 characters. A line that is invalid (wrong syntax, a duplicate token, an unknown token, a token that cannot be customised, a forbidden or too long value, or a value that does not fit what the token expects) is listed as an error under the box. **While any line is invalid, the theme cannot be saved or exported**: fix or delete the line first. A changed App-Color can still be saved in the meantime.

<figure><img src="../../.gitbook/assets/appearance-overrides-error-20261207.png" alt="Advanced overrides field with an invalid line, the error message and the Save button disabled"><figcaption><p>An invalid override line shows an error and keeps Save disabled.</p></figcaption></figure>

## Preview

Changes to the theme update the **Preview** panel immediately, without affecting what anyone else sees. The preview has its own tabs (Overview, Buttons, Forms, Surfaces, Indicators) so you can check contrast and legibility across the parts of the interface most sensitive to colour. If a change makes the theme invalid, the preview keeps showing the last valid version.

The one exception is the **App-Color**: while you type or pick a colour, DocBits applies it live to the real application in your own browser session (header, buttons, tabs), not only to the preview. Other users see nothing until you click **Save**. If you leave the page without saving, the previous colour is restored.

## Save and reset

* **Save** writes the App-Color and the theme for the whole organisation. It is greyed out until something has changed. The theme part is only saved when it is valid and organisation themes are available. After a successful save, everyone sees the change after their next page load.
* **Reset theme** asks for confirmation ("Remove the organisation theme and return to the default look?"), then removes the saved organisation theme and returns everyone to the DocBits default theme. It does **not** change the App-Color; use the **Reset** button of the App-Color card for that. A reset cannot be undone from the page: the colours have to be entered again or re-imported.

<figure><img src="../../.gitbook/assets/appearance-reset-dialog-20261207.png" alt="Confirmation dialog for removing the organisation theme"><figcaption><p>The Reset theme confirmation dialog. Cancel leaves the saved theme untouched.</p></figcaption></figure>
* A save or reset that fails lists the problem above the editor and leaves the page as it was.

There are no contrast checks before saving; see [Tips](#tips).

## Export and import

* **Export** downloads the theme currently shown in the editor (saved or not) as a `.json` file named after the theme. The file contains only the colours you have set plus radius, density, font and, if changed, shadow and overrides. It is **not** a full palette. To get a file or editor state with the complete palette, apply the **DocBits Default** template first.
* **Import JSON** reads a `.json` theme file and loads it into the editor. It still has to be reviewed and saved to take effect. An invalid file, or one over 32 KB, is rejected with an error and nothing changes. The App-Color is not part of the theme file.

Export is a convenient way to back up a theme before experimenting, or to copy one organisation's look to another.

## What users see

Once saved, the theme applies to the whole application, every page in both light and dark mode, for every member of the organisation after their next page load (not instantly for sessions that are already open). Sub-organisations and supplier accounts inherit the theme of their parent organisation. Resetting returns everyone to the DocBits default look on their next page load, as if no organisation theme had ever been set.

## Tips

* **Check contrast in both modes.** The editor does not warn about low-contrast combinations (for example a light brand colour with light text). Use the preview's Light and Dark tabs to check that text stays readable before saving.
* **Leave status colours alone unless you have a reason to change them.** Error, success, warning and info colours keep their meaning across the whole application; changing them can make an error look like a success at a glance.
* **Start from a full palette.** Apply the **DocBits Default** template to get a value for every base colour to edit from, instead of guessing which colours exist.
* **A theme change affects every user in the organisation on their next page load.** There is no preview for a subset of users; test the result yourself in light and dark mode before telling the team it is ready.
