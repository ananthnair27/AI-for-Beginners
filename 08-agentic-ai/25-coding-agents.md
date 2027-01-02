# Coding agents: instructions, hooks and plans

> **In one line:** A coding agent is only as good as what surrounds it: a short file about your project, a plan before big changes, tests it can run, and hooks for what must never happen.

Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI and others differ in their names and details. The ideas below are the same.

## An analogy: a very good temp

Tomorrow someone starts who types incredibly fast, knows every programming language, and has never seen your company. And who forgets everything overnight. What do you prepare? One page about the house. Keys for the right rooms. A talk before large jobs. And an alarm on the door to the server room, because a note on that door isn't enough.

**Where the analogy breaks:** the temp asks when something is odd. An agent often builds something odd, and builds it very neatly.

## Five ways to steer

| Way | Loaded or run | Binding? | For |
| --- | --- | --- | --- |
| **Project instructions** | Always | No, a strong request | How to build and test, house rules |
| **Rules for some files** | When such files are touched | No | "In `/api`, every function checks the login" |
| **[Skills](24-skills.md)** | When the task fits | No | How we do a release |
| **Commands** | When you type them | No | A prompt with a name, such as `/review` |
| **Hooks and rights** | At fixed moments, by the program | **Yes, within their reach** | Never touch `.env`. Tests before finishing |

## 1. Project instructions

A text file in the project, read at the start of every session. Many tools read `AGENTS.md`, and Claude Code reads `CLAUDE.md`, which can [include the other](https://raw.githubusercontent.com/Taiizor/agents-md-cookbook/790e0ba0d9c7fc9b96992bd68f08e9bfcb4c217e/COMPATIBILITY.md). Usually, a file in a subfolder adds to the one above it or overrides it. *Checked January 2027. Support changes quickly.*

```markdown
# Shop

## Commands
- Test one file: `pytest tests/test_cart.py -q`. The full run takes 12 minutes, so leave it to CI
- Check style: `ruff check .`

## Rules that surprise people
- Amounts are in cents, as whole numbers. Never use floats for money
- `legacy/` is used by a partner. Don't change it without asking
- New tables need a migration in `db/migrations`

## Done means
- a test for the new behavior, and the old ones pass
```

**Less is more.** A [study](https://arxiv.org/abs/2602.11988) found that such files generally *didn't* raise the success rate, but raised the cost by more than 20%. Agents did follow the instructions. So overviews such as "this folder contains the components" are wasted, because the agent can see that. What helps is what it *can't* see: unusual commands and unusual rules.

Would a good new colleague get it wrong without this line? If not, delete it.

## 2. Plan first

For larger changes, let the agent read and think before it's allowed to write. Many tools have a **plan mode** for that, in which writing is blocked.

```mermaid
graph TD
    A["Task"] --> B{"More than one or two files, or unclear?"}
    B -->|"no"| E["Do it"]
    B -->|"yes"| C["Explore: read only"]
    C --> D["Plan: files, steps, tests, open questions"]
    D --> P{"You read it"}
    P -->|"change this"| C
    P -->|"good"| E
    E --> T["Run the tests"]
    T -->|"red"| E
    T -->|"green"| R["Review the diff"]
```

Correcting ten lines of plan takes a minute. Correcting 800 lines of code takes an afternoon.

## 3. Hooks

A **hook** is a small program that runs at a fixed moment, no matter what the model thinks:

| Moment | Typical use |
| --- | --- |
| The session starts | Load the current ticket |
| **Before** a tool runs | Refuse, or change the input |
| **After** a tool ran | Format the code, check the style |
| The agent wants to **stop** | "Not yet: the tests haven't run" |
| Before the history is shortened | Save notes |

From [examples/42_hooks.py](../examples/42_hooks.py):

```text
agent: read_file .env
   REFUSED: .env is protected. Ask a person to change it.
agent: write_file cart.py
   ok | note from the formatter: use spaces, and not tabs
agent: I'm finished.
   hook: You changed something after the last test run. Run the tests.
agent: shell pytest
   1 failed, 1 passed
agent: I'm finished.
   hook: Tests fail. Fix them, or explain why you can't.
```

The reason goes back to the model, so it can find another way. In [Claude Code](https://code.claude.com/docs/en/hooks) and [Codex](https://learn.chatgpt.com/docs/hooks.md), for example, a hook receives the planned call as JSON, and the exit code 2 before a tool means "no".

**Hooks aren't a prison.** They see only certain tools, and there are a hundred ways to write "delete this folder". Real limits are a [sandbox](../11-guardrails-and-security/06-guardrails-for-agents.md), few rights, and no secrets in reach. And a "stop" hook needs an exit, or an agent that *can't* fix a test goes on forever.

## 4. Large codebases

No context holds a million lines. What works:

1. **Search, don't read.** First names and places, then only the right 50 lines.
2. **Follow one thread:** from the button to the database. This beats reading folder by folder.
3. **[Helpers](20-deep-agents.md) for searching.** "Where are discounts calculated?" They read 40 files, and return five lines with file names.
4. **Write notes** to a file, so that the next session doesn't start from zero.
5. **Small steps,** each with its own tests and commit.
6. **One task, one session.** Start fresh for the next one. [Long sessions](23-long-chats-and-their-cost.md) get expensive and forgetful.

For the same change in 300 files: do three by hand with the agent, make a recipe of it, run the rest in separate sessions, and check samples.

**Your part:** quick tests, clear names, and types help an agent just as much as a person.

## 5. In the pipeline (CI/CD)

Many agents also run without a screen: one prompt in, text or JSON out. Good uses: a first review of a pull request, explaining why a build failed, sorting new issues, drafts for release notes.

**This is the most dangerous place for an agent.** It reads text from *strangers*, such as a pull request, and stands next to your *secrets*. A [study](https://arxiv.org/html/2606.09935) attacked the agents of four vendors in such pipelines, and in the tested settings, each could be beaten at least once. The best way in was a changed *instruction file* inside the pull request.

| Rule | Why |
| --- | --- |
| Take instruction files from the main branch, and never from the pull request | They're commands from a stranger |
| Read-only rights, and a token only for what's needed | A hijacked agent can do little |
| No secrets in the same step. Don't leave the Git login on disk | What isn't there can't leak |
| Don't start by itself for strangers | A person looks first |
| The agent suggests, and people merge | It may be wrong, or fooled |
| Limits on time, steps and money | Somebody opens 500 pull requests |
| Fixed versions | No surprises overnight |

And use a **second, fresh session for reviews**. Whoever wrote the code overlooks the same mistake again. Ask for findings with file, line and reason, and "nothing found" must be allowed, or it invents something.

## Build your own

The same machinery exists as a library, such as the [Claude Agent SDK, the OpenAI Agents SDK or Deep Agents](07-agent-frameworks.md): loop, file tools, helpers, rights, hooks. It pays off when your agent works with files and commands. For a chat with two tools, it's too much.

## Working with one, every day

- **Give it a way to check itself:** a test, a command, a picture of the goal. That's the greatest single help.
- **Say what you want and why,** and name a similar place in the code.
- **Interrupt early.** After the second failed attempt, start again with a better prompt.
- **Commit often,** so that going back is easy.
- **Read the diff.** All of it. It's your name on it.
- **Look at the tests first.** Were any removed or weakened?

## Common mistakes

- **The endless instruction file.** With 800 lines, no line matters.
- **"Never do X!" in the text** for something that mustn't happen. Use a right or a hook.
- **Approving everything without asking,** on a computer with all your passwords. Only in a sandbox.
- **Trusting "all tests pass"** without having seen it.

## Key points

- Write down what the agent can't see, and nothing else.
- Plan before large changes, and give it a way to check itself.
- Text asks, and hooks, rights and sandboxes enforce. In CI, treat every pull request as an attack.

---

**Next:** [Tool calling in depth](26-tool-calling-in-depth.md) · [Section overview](README.md) · [Home](../README.md)
