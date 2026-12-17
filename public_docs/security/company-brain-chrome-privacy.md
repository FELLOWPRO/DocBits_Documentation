# Privacy policy for DocBits Company Brain for Chrome

Effective 17 December 2026 · Version 1.2.1

DocBits Company Brain lets you search your organisation’s knowledge base, ask questions and save web clips or notes from Chrome’s side panel. **Opening the panel does not send the page you are viewing to DocBits.** You decide what to capture. Check the preview and the selected workspace before saving.

## What happens when you use the extension

- **Sign-in.** Choose Sandbox (Test), Prod (EU) or Prod (US). You sign in on the DocBits website. The extension does not receive your password. Chrome returns an authorisation code, which the extension exchanges for an access token using OAuth with PKCE. DocBits processes your account profile, organisation memberships, permissions and workspace and knowledge base names and IDs to show the content available to you.
- **Search and chat.** When you submit a query, the extension sends it and your selection of workspace and knowledge base to DocBits. For questions, it also sends the conversation ID and answer mode. DocBits can use earlier messages and relevant passages to generate an answer with sources. Conversations can be stored on the server.
- **Web clips.** When you request a capture, the extension temporarily reads the active tab’s title, URL and, depending on your choice, selected text, a page region or article text. It removes query parameters and fragments from captured URLs. Titles, paths and text can still contain personal information. Saving sends the previewed text, title and any displayed source link, or the selected URL, to DocBits. For URL imports, the DocBits server requests the page from the destination website. Its operator receives the requested path and the server’s network address.
- **Notes.** Saving a note sends its title and Markdown text to the selected knowledge base. People with access to that knowledge base can find and read saved notes and clips.
- **Shortcuts.** Chrome passes the invoked command to the extension to open the panel, start a question or prepare a clip. The extension does not monitor browsing history or record keystrokes on web pages.

## Where processing takes place

The optional Chrome AI filter selects paragraphs from the preview on your device. It does not send that text to a remote AI service. DocBits processes searches, indexing and chat on its servers. Depending on your organisation’s configuration, contracted hosting, indexing and AI providers may process the content needed for those functions, including questions, excerpts and conversation context.

The extension connects over HTTPS to the DocBits authentication and API services for the environment you select. Those services receive connection data such as your IP address and request time to deliver and secure the service. DocBits uses DigitalOcean infrastructure in Frankfurt for EU production and San Francisco for US production. Use only a region approved by your organisation and sample data in Sandbox. Ask your administrator about the providers, processing locations and safeguards for any transfers outside the European Economic Area under your organisation’s agreement.

## Storage and deletion

Chrome stores the selected environment and public OAuth client ID locally until the extension’s data is cleared or the extension is removed. Pending shortcuts use temporary session storage for the command, tab and window identifiers and time. The extension keeps access tokens and unsaved drafts in memory. Closing the panel ends the local session. Signing out also requests token revocation.

Signing out or removing the extension leaves server-side chats, notes, clips and search indexes in place. Your organisation controls their retention under its DocBits agreement, subject to legal obligations. Ask your workspace administrator to remove saved content or conversations. Backup copies expire on the applicable backup schedule. See [Data storage, retention and deletion](data-storage-and-retention.md) for details about hosting, logs and backups.

## Limited use

FELLOWPRO AG’s use and transfer of user data, including information received through Google APIs, complies with the [Chrome Web Store User Data Policy and its Limited Use requirements](https://developer.chrome.com/docs/webstore/program-policies/limited-use). We use data only to provide, secure and improve the functions described here. We do not sell it or use it for advertising, credit assessments or lending. We share it only as permitted by the policy. Staff and service providers may read content only with your specific consent, for security or legal reasons, or in aggregated and anonymised form for permitted internal operations.

## Responsibility, rights and contact

FELLOWPRO AG, Anzinger Straße 21a, 85586 Poing, Germany, provides the extension. Your organisation determines the purpose and legal basis for processing its workspace content. Where FELLOWPRO processes that content on its behalf, we act as a processor under the applicable data processing agreement. For our own account and security operations, we rely, where applicable, on performance of a contract with you and our legitimate interest in preventing misuse and securing access (Article 6(1)(b) and (f) GDPR).

Depending on applicable law, you can request access, correction, erasure, restriction or portability, object to processing, withdraw consent for the future and lodge a complaint with a data protection authority. Contact your organisation about workspace data. For assistance, contact [FELLOWPRO Compliance](mailto:compliance@fellowpro.com) or our [data protection officer](mailto:info@datenbeschuetzerin.de). Do not send passwords or access tokens.
