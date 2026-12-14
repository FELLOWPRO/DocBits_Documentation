# DocBits Data Analyst · Calculating with tables

Procurement needs the total value of affected purchase orders. The rows for P8 and cancelled orders would distort the total.

## How to prepare the exercise

[Download exercise package (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/P7-V57-en.zip)

The ZIP contains six fictional PDFs and one CSV file. Unzip it. For the first attempt, K57.pdf is sufficient. To compare all five agents, you need your own exercise knowledge base.

**Files** · B57.csv · B57.pdf

1. Open the knowledge bases in Company Brain. Create a document-based knowledge base and name it P7 Demo · V57. Use a test area with restricted access.
2. Open the advanced settings before uploading. Enable RAG search for text passages and, for the wiki exercise, additionally enable automatic creation of wiki pages. For relationships, follow the knowledge graph guide first.

Save the knowledge base. Add the seven unzipped files as documents and start processing. Check the file list. Check the wiki and graph separately. They may take longer to appear than the searchable text.

## Try it in chat

1. Open a new chat. Click on the current agent below the input field and select the name from the table. Type @V57 and select the knowledge base in the results list. A single file match limits the question to that file.
2. Before sending, check the name above the input field. Click × to remove unrelated sources. Set access permissions for the knowledge base separately.
3. Select the knowledge base with B57.csv. Read the calculation rule in B57.pdf. Ask about product, status, quantity, and unit price. Ask for the rows used and compare the total with the original table.

**DocBits Data Analyst** ↔ DocBits Datenanalyst

If you only see individual files, check whether you are in the correct organization and have read permissions for the knowledge base. Among the results, select the collection with the folder icon.

```text
What is the confirmed net value for P7 per plant and in total? Multiply quantity by unit price and exclude cancellations. Answer in English in up to three short sentences with sources.
```

<figure><img src="../../../.gitbook/assets/cb-select-en-in4.png" alt="Initial question · DocBits Data Analyst"><figcaption><p>Initial question · DocBits Data Analyst</p></figcaption></figure>

## Answer from the test

The screenshot shows a test with the German originals of the exercise files. In the download you will find the version in your language. File identifiers and numbers remain the same. Wording and source locations may differ.

<figure><img src="../../../.gitbook/assets/cb-select-en-out4.png" alt="DocBits Data Analyst · B57.csv · B57.pdf"><figcaption><p>DocBits Data Analyst · B57.csv · B57.pdf</p></figcaption></figure>

Open the cited source and compare the answer with the reference solution. If a source link is missing, open the file directly in the knowledge base. An answer alone does not yet show which tool the agent actually used.

### Reference solution

For P7, B01 and B02 at Plant North total 1900 EUR. B03 at Plant South totals 1200 EUR. The confirmed net value is 3100 EUR. B04 is cancelled and B05 belongs to P8. The amount is an order value, not a forecast for additional costs.

The CSV contains numbers only. B57.pdf specifies that the unit prices are in euros.

Only confirmed orders for P7 count toward the affected net value. The quantity column contains piece counts. The unit price is stated in EUR. Cancelled lines do not count.

| Purchase Order | Plant | Product | Status | Quantity | Unit Price (EUR) |
| --- | --- | --- | --- | --- | --- |
| B01 | North | P7 | Confirmed | 10 | 120 |
| B02 | North | P7 | Confirmed | 5 | 140 |
| B03 | South | P7 | Confirmed | 8 | 150 |
| B04 | North | P7 | Cancelled | 3 | 120 |
| B05 | West | P8 | Confirmed | 2 | 200 |

**B01 + B02 + B03** · 10 × 120 + 5 × 140 + 8 × 150 = **3100 EUR**

### If something is missing

If the table is not found, check the import of the CSV or Excel file and the column names. B57.pdf alone contains no amounts. In case of a discrepancy, check status, product, and number format.

## Ten questions to copy

The first question corresponds to the test. The remaining nine questions are exercises for your own knowledge base. The source references in the records refer to the sample data.

1. What is the confirmed net value for P7 per plant and in total? Multiply quantity by unit price and exclude cancellations.
2. How many confirmed orders for P7 does the table contain?
3. How many units of P7 are confirmed per plant?
4. What is the value of the cancelled order?
5. Which rows did you use for the confirmed value of P7?
6. What is the confirmed net value of P8?
7. What is the difference between the confirmed values of P7 and P8?
8. What share of the confirmed P7 value applies to Plant South?
9. What would the result for P7 be if the cancellation were incorrectly included?
10. Do the plant totals match the overall value of all confirmed orders?

## When you should switch

If you want to know whether the order is covered by the amendment, switch to the contract comparison. For the link between the order and the line, you additionally need the equipment register.

[Standard](standard.md) · [Thorough](thorough.md) · [Wiki Questioner](wiki-questioner.md) · [Knowledge Graph Expert](knowledge-graph-expert.md)

## Continue working in a team

For recurring checks, you can set up your own agent with the required read access. Test the task in chat first. Limit any later automation to an internal draft and review the history before each regular use.

### Instruction for your own agent

```text
For each new order list, calculate the confirmed net values per product and plant. Output the filter, the rows used, and a control total. Submit incomplete rows for review.
```

[Collaboration of multiple agents](../multi-agent.md) · [Set up your own agents](../agents.md) · [Automations](../automations.md) · [Knowledge base and search](../knowledge-bases-and-search.md)

[Back to selection](../choose-the-right-agent.md)
