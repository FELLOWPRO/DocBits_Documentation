# Regular expressions (Regex)

A regular expression (regex) describes a text pattern, for example a word such as "Gutschrift" or the shape of an order number. DocBits uses regular expressions in two places: to classify documents with the Regex Manager, and inside scripts to read or clean up values.

## Classify documents with the Regex Manager

The Regex Manager classifies a document by searching its text for a pattern. If the pattern matches, the document gets the document type (and, for an origin pattern, the origin) that the pattern belongs to. A pattern for "Gutschrift" can, for example, classify a document as a credit note.

You work with it when you create a custom document type: choose **Regex** instead of **Auto** in the creation step. There is no separate Regex entry on the document-type cards. The steps are described in [Regex Manager](../../../../setup/document-types/regex-manager.md).

## Use regular expressions in scripts

Scripts can search and replace text with the functions `re_search`, `re_sub` and `re_findall`, for example to extract an order number from the document text or to remove unwanted characters from an invoice number. See [Utility Functions](../script/scripting-in-docbits/utility-functions.md) and [Scripting in DocBits](../script/scripting-in-docbits/README.md).

## Writing and testing a pattern

1. Write down what the pattern must find and collect real examples, including values that must **not** match.
2. Keep the pattern as simple as possible. Use `\d` for a digit, `\w` for a letter, digit or underscore, `\s` for a space, `.` for any character, `?` for zero or one, `+` for one or more and `*` for any number of repeats. Escape special characters such as `.` with a backslash if you mean the character itself.
3. Be specific enough to avoid false matches, for example `Order number:\s*(\d+)` instead of `\d+`.
4. Test with documents of different suppliers and layouts before you rely on the pattern. In a customer environment, test in a test organization first.
5. Document what the pattern is for, so that colleagues can maintain it.

If a pattern matches too much, check greedy parts such as `.*` and make them more specific. If it matches nothing, check spaces, line breaks and special characters in the text of the document.
