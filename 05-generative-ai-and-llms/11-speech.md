# Speech: how machines listen and talk

> **In one line:** Sound becomes a picture of pitches, the picture becomes tokens, and from there on it's the same kind of model that you already know.

## An analogy: sheet music

A sound wave is a wild, wobbling line that nobody can read. A musician writes it down as notes: which pitch, when, how long. Speech models do something similar first. They turn sound into a picture with time from left to right and pitch from bottom to top. It's called a **spectrogram**.

**Where the analogy breaks:** sheet music keeps only the tune. A spectrogram keeps nearly everything: the accent, the cold, the bus in the background.

## Listening: speech to text

The task is called **ASR**, *automatic speech recognition*.

```mermaid
graph TD
    A["Sound: 16,000 numbers per second"] --> B["Spectrogram"]
    B --> C["Encoder: what sounds are these?"]
    C --> D["Decoder: which words?"]
    D --> E["Text"]
```

Two ways to do it:

| | Reads | Good for |
| --- | --- | --- |
| **The whole recording** (Whisper and others) | 30 seconds at a time, with what comes later | Meetings, videos. More exact |
| **Streaming** | Piece by piece, and corrects itself | Live captions, [voice agents](../08-agentic-ai/21-voice-agents.md) |

### How good is it?

**Word error rate (WER)** = wrong, missing and added words, divided by the words really spoken.

> Said: "turn the light off" · Heard: "turn the lights off now"
> One wrong, one added, four words: 2 ÷ 4 = **50%**

Open models that you can run yourself, averaged over [a public leaderboard](https://www.gladia.io/blog/best-open-source-speech-to-text-models):

| Model | Size | Languages | WER |
| --- | --- | --- | --- |
| Cohere Transcribe 2 | 2 billion | 14 | 5.0% |
| Qwen3-ASR | 1.7 billion | 30 | 6.2% |
| Parakeet TDT v3 | 0.6 billion | 25 | 7.0% |
| Whisper Large v3 | 1.6 billion | 99 | 8.2% |

*Checked January 2027.* Be careful with such numbers. Your callers have accents, bad connections and product names. And WER treats all words alike: "the" counts as much as "not" or "fifteen". So record 100 of *your* calls, and count errors in names and numbers separately.

**It can make things up.** In silence or noise, such a model may write sentences that nobody said, because it also is a text generator. Cut out silence first.

**Who said what?** That's a separate task, called **diarization**.

## Talking: text to speech

**TTS** goes the other way: text, then a plan for the sound, then the wave. Modern systems treat sound as tokens, from a **codec** that compresses sound into codes. Then a transformer "writes" the sound. That's why a few seconds of a voice are enough to imitate it: the sample works like a prompt.

What's difficult isn't the sound, but the *reading*:

- "Dr. Smith lives on Smith Dr."
- "1/2" is a half, or January 2nd, or February 1st
- "I never said *she* stole it" means something else with each stress

So let the LLM write text that's meant to be spoken: no lists, no links, numbers as words.

People judge the quality with grades from 1 to 5 (**mean opinion score**). A cheap trick for testing: feed the voice back into speech recognition, and see whether the words survive.

## Straight from sound to sound

Newer models take in sound and put out sound, without text in between. They hear that you're annoyed, and they can laugh. In return, you can't see in the middle what was understood. [Voice agents](../08-agentic-ai/21-voice-agents.md) compares both.

## Your voice belongs to you

- **Cloning** a voice needs the person's clear consent. In many places that's the law.
- **Fraud:** "Mom, I've had an accident" can come from a machine. Agree on a family password.
- **A voice is no longer a password.** Banks should stop using it alone.
- **Recordings are personal data.** Say that you record, and delete them on time.
- **Fairness:** test with accents, old and young voices, and people who stutter. Error rates can differ a lot between groups.

## Key points

- Sound becomes a picture, then tokens, and then familiar models take over.
- Measure the word error rate on your own recordings, and look at names and numbers separately.
- A voice can be copied from seconds of sound, so ask for consent, and don't trust a voice alone.

---

**Next:** [section 6. Using LLMs](../06-using-llms/README.md) · [Section overview](README.md) · [Home](../README.md)
