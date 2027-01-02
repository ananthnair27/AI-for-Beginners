# Voice agents

> **In one line:** A voice agent is a normal agent with ears, a mouth and a stopwatch, and the stopwatch changes everything.

[Speech](../05-generative-ai-and-llms/11-speech.md) explains how machines listen and talk. This lesson puts an agent in between.

## An analogy: a walkie-talkie and a phone

With a walkie-talkie, you say "over" and wait. Early voice systems were like that. On the phone, people overlap, say "mhm", interrupt and correct themselves. People expect the phone.

**Where the analogy breaks:** on the phone, a pause means that somebody is thinking. With a machine, people think it's broken.

## The stopwatch

In conversations between people, the next person starts after about [a fifth of a second on average](https://pmc.ncbi.nlm.nih.gov/articles/PMC2705608), in ten languages that were studied. Machines don't reach that yet. Up to about 0.8 seconds feels acceptable. After that, people ask "hello?".

## Two ways to build it

```mermaid
graph TD
    subgraph B["Speech to speech"]
        B1["Sound"] --> B2["One model"] --> B3["Sound"]
    end
    subgraph A["Chain"]
        A1["Sound"] --> A2["Speech to text"] --> A3["LLM and tools"] --> A4["Text to speech"] --> A5["Sound"]
    end
```

| | Chain | Speech to speech |
| --- | --- | --- |
| **First sound after** | [0.6 to 1.2 seconds, typically](https://futureagi.com/blog/cascaded-voice-ai-vs-speech-to-speech-2026/) | 0.3 to 0.5 seconds |
| **Hears the tone** | No, only words | Yes |
| **You can read along** | Yes, at each step | Hardly |
| **Swap one part** | Yes | No, one vendor |
| **Checks on the text** ([guardrails](../11-guardrails-and-security/04-input-and-output-checks.md)) | Easy | Need a second way to listen |
| **Tools** | Proven | Work, and are newer |

**Rule of thumb:** the chain for business, where you must prove what was said. Speech to speech for company, language practice and games. Mixtures are common: one model speaks, and a transcript runs beside it for checks and records.

## Where the time goes, in a chain

| Step | Typical | How to save |
| --- | --- | --- |
| Is the person finished? | Depends on the setting, often several hundred ms | A model that understands sentences, and not only silence |
| Speech to text | 100 to 300 ms | Stream it while the person is speaking |
| First words of the LLM | 200 to 600 ms | A smaller model, [caching](../10-production/01-speed-and-cost.md), a short prompt |
| First sound | 75 to 300 ms | Speak the first sentence while the second is being written |
| Network | 50 to 200 ms | Put everything in one region, near the caller |

The ranges are from [this guide](https://www.braiviq.com/playbook/building-real-time-voice-agents-code-2026-speech-to-speech-vs-cascaded-latency-turn-detection-barge-in). Added up, that's far too long. It works only because the steps **overlap**.

## The three difficult things

### 1. Is the person finished?

*"My number is 4 1 7..."* Silence. Finished? No. Waiting a fixed time is always wrong: short pauses cut people off, and long ones feel slow. Good systems look at the *sentence* and the melody as well.

### 2. Being interrupted (*barge-in*)

If the person starts to speak, the agent must stop **at once**. That means: stop the sound, throw away what's prepared, and **write into the history only what was really heard**. Otherwise the agent believes that it mentioned the price, though it was cut off before.

And it must not take its own voice from the loudspeaker for an interruption, nor a "mhm".

### 3. Tools take time

Looking up an order takes two seconds. On a screen, something would spin. In a call, say something true: "One moment, I'm looking that up." Start the lookup as early as possible.

## Writing for the ear

```text
You're on the phone. Use one or two short sentences, then let the caller speak.
Ask one question at a time. No lists, no links, no symbols.
Read numbers back in small groups: "four one seven, pause, two two".
If you're not sure what you heard, ask. Never guess a name or an amount.
Before you change something, repeat it and wait for a clear yes.
```

Three options are the most that people can remember by ear. For everything else, send a message.

## Tools

[LiveKit Agents](https://docs.livekit.io/agents/) and [Pipecat](https://docs.pipecat.ai/) are the best-known open-source frameworks. They take care of sound, pauses and interruptions. Services such as Vapi, Retell and ElevenLabs offer finished platforms. OpenAI's Realtime API and Google's Gemini Live API speak directly. *Checked January 2027.*

**Don't build the sound part yourself.** Echo, lost packets and telephone lines are a science of their own.

## Test it

- **Time to the first sound:** the slowest 5%, measured at the *caller's* end
- **Interrupted by mistake:** how often does the agent cut people off?
- **Names and numbers:** were they understood?
- **Solved without a person,** and called again within a day?
- **With noise:** street, children, a bad line, accents. Play recordings, and don't only test in a quiet office.

## Rules and safety

- **Say that it's an AI.** In the EU, this [has been required since August 2026](https://www.gend.co/blog/ai-voice-agent-disclosure-rules-uk-us-canada), unless it's obvious.
- **In the US, calling people with an AI voice** generally needs their consent beforehand. Some states have further rules. *This isn't legal advice.*
- **Don't recognize people by their voice.** It can be copied. Use a code.
- **Card numbers** don't belong in transcripts. Let people type them on the keypad.
- **A way out:** "I'd like to speak to a person" must always work.
- **Emergencies:** decide beforehand what happens if somebody says they're in danger.

## Is voice right at all?

| Good | Poor |
| --- | --- |
| Hands or eyes are busy: driving, cooking, a workshop | Comparing ten offers |
| People who can't read or type well | In an open-plan office, or on a train |
| Short matters: appointment, status, opening hours | Long texts, tables, codes |
| Calls at night, when nobody would answer | Bad news, and complaints that need a person |

## Key points

- Everything must overlap, because people wait less than a second.
- Knowing when somebody is finished, and stopping when interrupted, matter more than a beautiful voice.
- A chain can be checked, and speech to speech feels more natural. Choose by what you have to prove.

---

**Next:** [section 9. Evaluating AI systems](../09-evaluation/README.md) · [Section overview](README.md) · [Home](../README.md)
