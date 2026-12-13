# Stream for Cloud Customers

#### To Enable Stream Settings in DocBits <a href="#to-enable-stream-settings-in-docbits" id="to-enable-stream-settings-in-docbits"></a>

Go to **Settings → Document Processing → Module → Document Integration** and open the card **BOD Connection Stream** (marked "Cloud only feature").

<figure><img src="../../.gitbook/assets/image (317).png" alt="BOD Connection Stream setting switched off with a Cloud only feature note"><figcaption></figcaption></figure>

Switching **BOD Connection Stream** on opens a confirmation dialog; confirm it to create the connection. DocBits then shows a **Stream Name**. The field is read-only; use the copy icon next to it to copy the name. Now you need to head over to Infor _→ OS → ION → Data Flows._ Here you need to set up a new data flow that uses the Stream Name. It should look something like the following:

<figure><img src="../../.gitbook/assets/image (319).png" alt="ION data flow diagram from an M3 step through Clean Line Numbers to a DocBits Sandbox step"><figcaption></figcaption></figure>

**Related guides** · [Exporting to INFOR](README.md)
