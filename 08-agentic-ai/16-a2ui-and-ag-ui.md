# A2UI and AG-UI: agents that show screens

> **In one line:** A2UI describes *what* to show, AG-UI carries *what's happening* between the agent and the app, and both exist because chat is a poor way to pick a date.

## The problem

> **Agent:** Which day?
> **You:** Friday.
> **Agent:** At what time?
> **You:** What's free?
> **Agent:** 6, 6:30, 7:15, 8...

A calendar with free times would take one tap. So agents need a way to show forms, cards and charts. But letting a model write code that runs in your app is dangerous: one hidden instruction, and it draws a fake login window.

## An analogy: furniture from a catalog

The agent is a designer who may order only from *your* catalog. The designer sends a list: "one card, one date picker, one button". Your own people build it, from your own parts, in your own style. Nobody lets the designer bring a saw.

**Where the analogy breaks:** furniture stands still. These screens report back, so what a person types becomes input for the agent.

## Who does what

```mermaid
graph TD
    U["Person"] <--> F["Your app"]
    F <-->|"AG-UI: the live line"| A["Agent"]
    A -->|"A2UI: what to show"| F
    A <-->|"MCP"| T["Tools"]
    A <-->|"A2A"| B["Other agents"]
```

| | Answers the question | Made by |
| --- | --- | --- |
| **A2UI** | Which components, with which data? | Started by Google |
| **AG-UI** | What is the agent doing right now? | Started by CopilotKit |
| **MCP Apps** | How can a *tool* bring its own small web page? | Extension of MCP |

They can work together: an A2UI description can travel over AG-UI or A2A.

## A2UI: what to show

The agent sends data, and never code. Each message does one thing. First, open a **surface** (an area on the screen) and name the **catalog** of allowed parts:

```json
{"version": "1.0", "createSurface": {"surfaceId": "booking",
  "catalogId": "https://a2ui.org/specification/v1_0/catalogs/basic/catalog.json"}}
```

Then say what's on it. It's a flat list, where parts point to each other by `id`:

```json
{"version": "1.0", "updateComponents": {"surfaceId": "booking", "components": [
  {"id": "root", "component": "Column", "children": ["title", "name", "send"]},
  {"id": "title", "component": "Text", "text": {"@path": "/title"}},
  {"id": "name", "component": "TextField", "label": "Name", "value": {"@path": "/form/name"}},
  {"id": "send_label", "component": "Text", "text": "Book"},
  {"id": "send", "component": "Button", "child": "send_label",
   "action": {"event": {"name": "book", "context": {"name": {"@path": "/form/name"}}}}}
]}}
```

And fill in the data. `@path` connects the two, so a new value needs no new screen:

```json
{"version": "1.0", "updateDataModel": {"surfaceId": "booking", "path": "/",
  "value": {"title": "Friday, 7:15", "form": {"name": ""}}}}
```

When the person taps the button, the app answers:

```json
{"version": "1.0", "action": {"name": "book", "surfaceId": "booking",
  "sourceComponentId": "send", "timestamp": "2027-01-08T18:02:11Z", "context": {"name": "Ana"}}}
```

The same messages can become a web page, an iPhone screen or an Android screen, since each app brings its own parts. Why a flat list? A model writes it bit by bit, and the app can show the first parts before the last ones arrive.

## AG-UI: what's happening

A chat with an agent is more than text. It starts work, calls tools, changes its plan, and waits for you. AG-UI turns this into a stream of small events:

| Group | Events | The app shows |
| --- | --- | --- |
| **Run** | `RUN_STARTED`, `RUN_FINISHED`, `RUN_ERROR` | A spinner, or an error |
| **Text** | `TEXT_MESSAGE_START`, `..._CONTENT`, `..._END` | Words as they arrive |
| **Tools** | `TOOL_CALL_START`, `..._ARGS`, `..._END`, `..._RESULT` | "Searching flights..." |
| **State** | `STATE_SNAPSHOT`, `STATE_DELTA` | A shared plan or document that both can change |

`STATE_DELTA` sends only what changed. If a run needs a person, it ends with an *interrupt*, and a new run carries the answer.

Without such a standard, each app and each agent framework invents its own events.

## MCP Apps: a tool with its own page

Here an MCP server sends a small web page, and the app shows it in a closed-off frame. It can look like anything, such as a map or a 3D model. The price is that it looks like *their* design, and it's real code, so the closed frame matters.

## Which one?

| You want... | Use |
| --- | --- |
| A chat window for your own agent, with live steps | AG-UI, or what your framework offers |
| Forms and cards in your own design, on web and phone | A2UI |
| Your service to show something inside other people's AI apps | MCP Apps |
| One fixed form in your own app | **None.** Build the form, and let the agent fill it in |

The last row is the most common case. These standards pay off when the agent has to *choose* the screen.

## Keep it safe

- **Only parts from the catalog.** Refuse the rest, in code.
- **Check what comes back** like any form on the internet. The agent's button doesn't prove that the person may do this.
- **Show who's asking.** A form drawn by an agent must never look like your login or payment page.
- **Never ask for passwords** in a screen made by an agent.
- **Test with a screen reader.** The catalog is the right place to get this right once.

> **Changing quickly.** A2UI 1.0, its [first stable version](https://www.copilotkit.ai/blog/introducing-a2ui-1-0), came out in late 2026. The messages above follow the [1.0 specification](https://a2ui.org/specification/v1.0-a2ui/), and we haven't run them in an app. Event names are from the [AG-UI documentation](https://docs.ag-ui.com/concepts/events). *Checked January 2027.*

## Key points

- A2UI is a description of a screen, built from parts that your app already has.
- AG-UI is the live line between the agent and the app.
- Data, never code. And if one fixed form will do, build the form.

---

**Next:** [Load balancing and scaling agents](17-load-balancing-and-scaling-agents.md) · [Section overview](README.md) · [Home](../README.md)
