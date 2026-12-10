# Include earlier documents

DocBits records a Touchless result **while a document moves through processing**. A document that was finished before Touchless Intelligence was switched on has no result yet, so it is missing from every figure in the report. The scan described here rebuilds those results from the document history, so the report also covers the time before the feature was switched on.

You need this only once. After the scan, every new document receives its result live.

## Start the scan

An administrator starts it in the settings, not in the report:

1. Open **Settings → Document Processing → Module → Dashboards & Analytics**.
2. Make sure **Analytics dashboard** is on. The scan card only appears while it is on.
3. In the card **Include earlier documents in the Touchless report**, select **Scan earlier documents**.

<figure><img src="../../../.gitbook/assets/touchless-earlier-documents-en-20261210.png" alt="The card Include earlier documents in the Touchless report with the button Scan earlier documents and the state Not run yet"><figcaption><p>The scan card in the settings of the Dashboards &#x26; Analytics module before the first run.</p></figcaption></figure>

The scan covers the **last 12 months**. It only reads the document history and adds report data. It changes no document and no setting. If you are not allowed to start the scan, DocBits answers with the message **You do not have permission to start the scan.**

## What you see while it runs

| Display | Meaning |
| --- | --- |
| **Not run yet** | The scan was never started. |
| **Scanning…** | Documents are being read. A bar and a percentage show the progress, and a line such as **1,200 of 4,000 documents scanned** gives the numbers. |
| **Scanned – calculating the results** | All documents are read. The line **n documents are still being calculated** counts down while the report figures are derived. |
| **Completed** | Done. The line **n earlier documents are part of the report** names how many were added. |
| **Cancelled – documents already scanned are kept** | You selected **Cancel scan**. Nothing that was already scanned is lost. |
| **Stopped responding – you can start it again** | The scan stopped, for example because a service restarted. Select **Continue scan**. |
| **Failed** | The scan could not be completed. Select **Continue scan** to try again. |

**Cancel scan** is available while the scan runs. **Continue scan** appears after a cancel, a failure or a stop, as long as documents are still missing, and picks up where the scan ended. When every document of the 12 months has its result, there is nothing left to start.

If the line **n documents could not be scanned** appears, DocBits could not rebuild the result of those documents. They are counted separately and do not stop the scan. If the number is large, contact DocBits support with the number.

## How a result is rebuilt

DocBits replays the recorded history of each document through **the same rules that judge a live document**. A reconstructed document and a live document are therefore sorted into the outcomes (Pure touchless, Approval only, Manual intervention, Process exceptions) by one set of rules. DocBits stores a reconstructed result marked as reconstructed, so it can be told apart from a live observation.

### What the history cannot show

* **A correction that never changed the status.** If a person corrected a field or a table and the document status did not change, the history holds no trace. Such a document can look touchless although it was not.
* **Documents without a usable history.** For these DocBits uses the user who saved the document last. A wrong guess here can only count a document as touched, never as touchless.

Treat the figures for the reconstructed period as a **good estimate, not an exact count**. Figures from the time after the scan are exact, because they are recorded live. When you compare a period before and after the feature was switched on, mention that the earlier part is reconstructed.

## Read the report afterwards

After **Completed**, select **90D** in the report. The earlier documents are included in the key figures and in the trend. A document that finished long ago and is counted as **Process exceptions** with the reason **Stuck in the pipeline** is explained under [Stuck in the pipeline](touchless-dashboard.md#stuck-in-the-pipeline).

## Related pages

* [Touchless Intelligence](./)
* [Use the dashboard](touchless-dashboard.md)
* [Metrics and calculation](touchless-metrics.md)
