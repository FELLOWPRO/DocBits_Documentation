# Approvals and access levels

The DocBits assistant can do more than answer. It can create an agent, set up an automation or fill in a form. Before it changes anything, it asks you, unless you chose otherwise. This page explains the three access levels and how to approve or reject a change.

The assistant acts as you. It sees and changes exactly what your role in the workspace allows. The access level only narrows this further and never widens it.

## The three access levels

| Level | What the assistant does |
| --- | --- |
| **Read only** | Looks, never changes anything. |
| **Ask first** | Asks you before every change or deletion. |
| **Auto** | Makes recoverable changes directly. It still asks before it deletes. |

## Choose your level

1. Open **Company Brain** → **Settings** and stay on **My settings**.
2. Open the tab **Assistant**.
3. Under **Your preferences**, choose the **Access level**.

You can also switch the level below the input box of the assistant.

<figure><img src="../../.gitbook/assets/cb-access-level-en.png" alt="Company Brain Settings, tab Assistant, My settings: the note that the assistant can only do what you can, and the access level with the choices Read only, Ask first and Auto"><figcaption><p>The access level under Settings, Assistant. In this example the workspace administrator capped it at "Ask first", so Auto is not available.</p></figcaption></figure>

The same page lets you choose where the assistant opens from (**Entry point**: **Page edge** or **Command palette only**) and its **Layout** (**Docked** or **Floating**). The command palette opens the assistant at any time.

### The ceiling set by your administrator

A workspace administrator sets the **Highest access level** members may pick, under **Workspace** on the same page. If your administrator capped it at "Ask first", **Auto** is not available and the page says so. With the ceiling **Read only** the assistant changes nothing in the workspace. Administrators can also give the assistant a name that every member sees (**Assistant name**).

## Approve or reject a change

At level **Ask first**, a change pauses and the chat shows an approval card with the heading **Approval** or **Needs your review**. The card names what the assistant wants to do and its arguments.

* **Approve & run** carries out the change.
* **Reject** discards it.
* **Allow this for the rest of the conversation** approves the same kind of change for the current conversation.

Several open requests appear one after the other in a bar with **Previous** and **Next**. A request that nobody answers waits in the background. You can answer later.

## Approvals in automations

An automation runs without you, so it cannot ask questions. At level **Ask first**, each change pauses the run and notifies you ("Automation needs approval"). At level **Auto**, reversible changes run directly, and deletions and similar actions still pause the run. At level **Read only**, the automation only reads.

* The field **Approval wait** limits how long a run waits. A run still waiting after this time fails.
* **Standing approvals** list the calls you allowed for later runs. Each covers specific resources. They lapse when the agent setup of the automation, your role or the access ceiling changes, when they expire or when they stay unused for a long time. Tools that always need approval never appear there.

See [Automations](automations.md).

## What approvals do not cover

An approval controls changes the assistant makes. It does not check whether an answer is right. Open the source of every answer before you act on it. See [Chat with sources](chat-with-sources.md).

<!-- Belegstand: Zugriffsstufen, Obergrenze, Freigabekarte, Standing approvals aus agent.ts (Frame-Code, locales en-US) und Oberfläche dev (Settings, Assistant, Access level mit Hinweis "Your workspace admin capped it at Ask first"). Freigabekarte im Chat selbst nicht in einem Lauf im Browser gesehen. -->
