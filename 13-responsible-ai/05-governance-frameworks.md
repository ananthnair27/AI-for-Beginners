# Governance frameworks: NIST, ISO and the law

> **In one line:** NIST gives you a way of thinking, ISO 42001 a system that can be certified, and the law the part you can't choose, and one good set of records serves all three.

*This page explains general ideas. It isn't legal advice.*

## An analogy: getting fit

NIST is a good book about training: read it, and take what fits. ISO 42001 is a gym with a plan and a trainer who signs that you were there. The law is the doctor who says you may not fly a plane with that eyesight. Having read the book doesn't help you there.

**Where the analogy breaks:** a certificate for your gym plan doesn't say that you're fit. ISO 42001 certifies how you *manage* AI, and not that a system is fair or safe.

## Side by side

| | NIST AI RMF | ISO/IEC 42001 | EU AI Act |
| --- | --- | --- | --- |
| **Kind** | Framework | Standard | Law |
| **Must I?** | No | No, but customers may ask | Yes, if it applies |
| **About** | Risks of AI systems | The organization | Each system, by risk and your role |
| **Certificate** | No | Yes, from an independent auditor | High-risk systems need an assessment of conformity |
| **Price** | Free | You buy the standard, and pay for audits | Fines |
| **Good for** | Starting, and a common language | Proving it to customers | Staying in the market |

```mermaid
graph TD
    R["Your records: inventory, assessments, tests, logs"] --> N["NIST: are we thinking of everything?"]
    R --> I["ISO 42001: does our system work?"]
    R --> L["Laws: do we meet our duties?"]
    R --> C["Customers' questionnaires"]
```

## NIST AI RMF in practice

Four functions. Govern surrounds the other three:

| Function | Asks | For a support bot |
| --- | --- | --- |
| **Govern** | Who decides, by which rules? | Owner: Ravi. Medium risk. Reviewed each year |
| **Map** | Where is it used, and what could go wrong? | Wrong promises about refunds. People in distress. Customers who write in Spanish |
| **Measure** | How do we know? | 200 test questions, 3% wrong promises, in Spanish 9% |
| **Manage** | What do we do about it? | Refunds only by rule. Spanish goes to people until it's under 4% |

Look at the last two lines: *Measure* found a difference between languages, only because *Map* had thought of it.

There's a free [playbook](https://www.nist.gov/itl/ai-risk-management-framework) with suggestions for each step, and a profile for generative AI.

> **Changing quickly.** In December 2026, NIST published a [draft of version 2.0](https://www.nist.gov/itl/ai-risk-management-framework), with a new name: *Super Intelligence Risk Management Framework*. Comments are open until February 8, 2027. [According to one comparison](https://www.rivialsecurity.com/blog/nist-si-rmf-2-draft-vs-ai-rmf-1), the four functions stay, accuracy becomes a characteristic of its own, and there's advice for agents. Until it's final, version 1.0 is the one to use. *Checked January 2027.*

## ISO/IEC 42001 in practice

It describes an **AI management system**. That isn't software, but a routine: plan, do, check, improve. If your company has ISO 27001 for security, you know the structure already.

| Chapter | In plain words | What the auditor wants to see |
| --- | --- | --- |
| **4 Context** | What do we do with AI, and for whom? | The scope: which parts of the company |
| **5 Leadership** | Does the top care? | A policy, and roles with names |
| **6 Planning** | What could happen? | Risk assessment, impact assessment, goals |
| **7 Support** | Can people do it? | Training, documents |
| **8 Operation** | Do we do it? | The assessments, really carried out |
| **9 Evaluation** | Does it work? | Internal audit, management review |
| **10 Improvement** | Do we learn? | Mistakes, and what was changed |

In addition, there's a [list of 38 controls](https://www.dataguard.com/iso-42001/requirements/) (Annex A), from data quality to suppliers. You don't have to use them all. In the **Statement of Applicability**, you write for each one: used or not, and *why*.

**The way to a certificate:** define the scope, compare with what you have, close the gaps, let the routine *run* for a while, audit yourself. Then the auditor comes twice: first for the documents, and then to see whether you live by them. After that, smaller checks follow regularly.

**Is it worth it?** If large customers ask for it, or you sell AI to companies, probably. For a small team with internal tools, use the ideas and save the audit.

## The law: first find your role

Most duties in the EU AI Act depend on two questions: *how risky*, and *who are you?*

| | **Provider**: builds it, or sells it under its name | **Deployer**: uses it at work |
| --- | --- | --- |
| Duties for high risk | Risk management, data quality, documentation, accuracy, conformity | Use it as instructed, oversight by trained people, suitable input, watch it, [keep logs for at least six months](https://secureprivacy.ai/blog/eu-ai-act-article-26-deployer-obligations-and-what-enterprises-must-do-2026), tell those affected |

**The trap:** a deployer can *become* a provider, by putting its own name on a high-risk system, changing it substantially, or using it for a new high-risk purpose. So the harmless chatbot that now ranks applicants makes you a provider.

The levels and dates are in [Rules and oversight](02-rules-and-oversight.md). Since the amendment of July 2026, companies must [*support* the AI knowledge of their staff](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act), instead of guaranteeing a level.

### Elsewhere

| Where | What |
| --- | --- |
| **US, federal** | No general AI law. Laws on credit, employment, consumers and health apply to AI as well |
| **Colorado** | [Since January 1, 2027](https://www.mayerbrown.com/insights/publications/2026/05/colorado-enacts-new-admt-law-replacing-colorado-ai-act), for important automated decisions: tell people beforehand, explain a negative result within 30 days, offer a review by a person where commercially reasonable, and keep records for three years |
| **US banks** | New [guidance on model risk](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm) replaced the well-known SR 11-7 in April 2026. It [leaves out generative and agentic AI](https://www.orrick.com/de-DE/Insights/2026/04/Agencies-Overhaul-Model-Risk-Management-Guidance-for-Banks-Heres-What-Changed), which banks must govern by their general rules |
| **Singapore** | Voluntary framework for [agents](06-governing-agents.md) |

> **Changing quickly.** Whether federal rules in the US will replace those of the states is [still open](https://www.recordinglaw.com/us-laws/ai-laws/state-ai-law-preemption/): several proposals, no law. *Checked January 2027.*

## One set of records for all

Don't build a folder for each framework. Do the thing once, and note which question it answers:

| What you do | NIST | ISO 42001 | EU AI Act, high risk |
| --- | --- | --- | --- |
| Inventory and risk level | Govern, Map | Planning | Classification |
| Impact assessment | Map | Impact assessment | For some deployers: assessment of fundamental rights |
| Tests, [red teaming](../11-guardrails-and-security/07-red-teaming.md) | Measure | Operation, Annex A | Accuracy, robustness, security |
| A person who can say no | Govern, Manage | Annex A | Human oversight |
| Logs | Measure | Operation, Annex A | Record keeping |
| Incidents | Manage | Improvement | Reporting of serious incidents |
| Vendor questions | Govern | Annex A, suppliers | Information along the chain |

The match is rough, but good enough to see that most work counts several times.

## Where to start

1. Find out which **laws** apply. Ask a lawyer, above all about hiring, credit, health and children.
2. Build the [daily routine](04-ai-governance.md), with NIST as a checklist.
3. Think of **ISO 42001** when a customer asks, and by then you'll have most of it.

## Key points

- NIST helps you think, ISO 42001 lets you prove, and the law decides what you must do.
- Your duties depend on your role, and changing a system can change your role.
- Keep one set of records, and map it to every framework.

---

**Next:** [Governing agents](06-governing-agents.md) · [Section overview](README.md) · [Home](../README.md)
