# Defining the App-Color

## Overview

The **App-Color** setting lets an administrator define the primary colour of the DocBits interface for the organisation. Its main use is to tell environments apart, for example a test, sandbox and production environment: when each one looks different, users notice immediately which environment they are working in and are less likely to perform a critical action in the wrong one.

App-Color is one card of the **Appearance** page. Appearance also controls the complete colour theme, corner radius, density, shadow and font; see [Appearance](../../appearance.md). This page describes the App-Color card only. It is no longer part of the Company Information page.

## Where to find it

Open **Settings → Organization & Access → Appearance** (organisation administrators only) and find the card **App-Color** (*Customize app colors and branding for different environments*). The card sits below **Templates** and above **General**.

## Set the App-Color

1. Click the eyedropper icon at the right of the **Color** field. A colour picker opens. Alternatively, type a hex value into the field: three or six hexadecimal digits, with or without the leading `#` (for example `#2388AE` or `2388ae`); upper and lower case both work.
2. Pick the colour. The **Color** field shows the hex value of the selected colour. While you type or pick, DocBits applies the colour live to the application in your own browser session, so you can judge it straight away. Other users see nothing yet. If you leave the page without saving, the previous colour is restored.
3. Click the **Save** button in the header bar of the Appearance page. There is no separate save for the App-Color: the same button also saves any theme changes you made. After saving, the interface uses the new colour.

To go back to the default colour **#2388AE**, click **Reset** on the App-Color card. This only puts the default into the field (the button is disabled while the default is already set); the change takes effect once you click **Save**. The **Reset theme** button in the page header does not touch the App-Color; see [Appearance](../../appearance.md#save-and-reset).

<figure><img src="../../../../.gitbook/assets/appearance-app-color-20261207.png" alt="App-Color card on the Appearance page with the colour picker open"><figcaption><p>The App-Color card with the colour picker opened by the eyedropper icon.</p></figcaption></figure>

If the notice "Organisation themes are not available for this organisation" is shown on the Appearance page, only the theme part is locked. The App-Color can still be changed and saved.

## Choose colours that tell environments apart

* Give every environment its own clearly different colour, for example a warm colour such as yellow or orange for a test environment, blue for a sandbox, and the default colour for production.
* Choose colours with enough contrast against white text and white backgrounds. A very light colour (white or light grey) can make buttons and text hard to read.
* Agree the colour scheme with your team and write it down, so that every new environment follows it.

## Related pages

* [Appearance](../../appearance.md)
* [Company Information](README.md)
