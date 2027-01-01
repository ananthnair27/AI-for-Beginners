# Containers and Kubernetes

> **In one line:** A container packs software so that it runs the same everywhere, and Kubernetes keeps hundreds of containers running, replaces broken ones, and adds more when it gets busy.

## An analogy: a container port

Before shipping containers, every ship was loaded by hand, and each cargo was different. Then came the standard steel box. Any crane can lift it, and any ship, train or truck can carry it. Nobody needs to know what's inside.

- A **container** is the box: your program plus everything it needs.
- **Kubernetes** is the port manager. You say "I want five of these running at all times". It finds a place for each one, replaces any that break, and brings in more when the queue grows.

**Where the analogy breaks:** a port manager moves the same box from place to place. Kubernetes doesn't move or repair a broken container. It throws it away and starts a fresh copy, so anything stored inside is lost. Keep important data elsewhere.

## First, the container

"It works on my machine" is an old joke about a real problem. Your laptop has Python 3.12 and the server has 3.9, so the program breaks. A container includes the right version of everything.

| Word | Meaning | Like |
| --- | --- | --- |
| **Image** | The packed, unchanging template | A recipe with all its ingredients, sealed |
| **Container** | A running copy of an image | The meal |
| **Dockerfile** | Instructions for building the image | The recipe card |
| **Registry** | Where images are stored | The shop shelf |

**Docker** is the best-known tool for building and running containers.

## Then, Kubernetes

One container on one machine is easy. Fifty containers on ten machines raise new questions. Which machine has room? What if one dies at 3 a.m.? How do you update without downtime?

**Kubernetes** (often written **K8s**, because there are eight letters between the K and the s) answers them. You describe the result you want, and it keeps working to make reality match. It's like a thermostat: you set 20 degrees, and you don't tell it when to switch the heating on.

| Word | Meaning |
| --- | --- |
| **Cluster** | All the machines together |
| **Node** | One machine |
| **Pod** | The smallest unit: one container, or a few that belong together |
| **Deployment** | "Keep 5 copies of this running", and how to update them |
| **Service** | One steady address for pods that come and go |
| **Namespace** | A separate area, such as one for each team |

```mermaid
graph TD
    U["Users"] --> S["Service: one steady address"]
    S --> P1["Pod: agent app"]
    S --> P2["Pod: agent app"]
    P1 --> M["Service: model"]
    P2 --> M
    M --> G1["Pod with a GPU: model server"]
    M --> G2["Pod with a GPU: model server"]
    K["Kubernetes: replaces, scales, updates"] -.-> P1
    K -.-> P2
    K -.-> G1
    K -.-> G2
```

## Why it matters for AI

| Need | How Kubernetes helps |
| --- | --- |
| **GPUs are expensive** | Shares a pool between teams, and places work where the right GPU is free |
| **Demand jumps around** | Adds copies when it's busy and removes them when it's quiet, which saves money |
| **Long training jobs** | Queues them, and restarts what fails |
| **Many small parts** | An agent system may have an app, tools, a vector database and a model server. One system runs them all |
| **No lock-in** | The same setup works on Azure, AWS, Google Cloud or your own machines |
| **Agents run code** | Separates and limits each piece. Running untrusted code needs stronger isolation on top |

In the [CNCF's annual survey](https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/), published in January 2026, 82% of organizations using containers ran Kubernetes in production. Of those hosting generative AI models themselves, 66% used it for some or all of their inference. The CNCF is the home of Kubernetes, so its respondents lean that way. In the same survey, 44% didn't run AI on Kubernetes yet.

### What's different about serving LLMs

Ordinary web requests are all alike, so you can share them out evenly. LLM requests are not: one takes a second and another a minute. It also helps to send a follow-up question to the server that [still remembers the conversation's beginning](../05-generative-ai-and-llms/04-how-llms-write-answers.md). So new pieces have been added:

| Tool | Job |
| --- | --- |
| [KServe](https://github.com/kserve/kserve) | Run models as services |
| [Kueue](https://github.com/kubernetes-sigs/kueue) | Fair queues for jobs that share GPUs |
| [Gateway API Inference Extension](https://github.com/kubernetes-sigs/gateway-api-inference-extension) | Sends each request to the best model server |
| [llm-d](https://github.com/llm-d/llm-d) | Serves one large model across many machines |
| [KEDA](https://github.com/kedacore/keda) | Scales by events such as queue length, down to zero |

> **Changing quickly.** A better way to ask for GPUs, called Dynamic Resource Allocation, became [a stable feature in Kubernetes 1.34](https://cncf.io/blog/2026/03/26/the-platform-under-the-model-how-cloud-native-powers-ai-engineering-in-production), and llm-d [joined the CNCF](https://cloud.google.com/blog/products/containers-kubernetes/llm-d-officially-a-cncf-sandbox-project) in March 2026. *Checked January 2027.*

## Names around Kubernetes

| Name | What it is |
| --- | --- |
| **AKS, EKS, GKE** | Kubernetes run for you by Azure, Amazon and Google |
| **Helm** | Packages for installing software on a cluster, like an app store format |
| **Argo CD** | Keeps the cluster matching what's in Git. This practice is called **GitOps** |
| **Terraform** | Creates the cloud resources themselves, from code |
| **Prometheus and Grafana** | Collect and display measurements |

## Do you need it?

Often not.

| Situation | Simplest good choice |
| --- | --- |
| Learning | Your laptop |
| An app that calls a model through an API | A simple container service: Azure Container Apps, AWS Fargate, Google Cloud Run |
| An agent with little to manage | [A managed agent platform](../06-using-llms/08-cloud-ai-platforms.md) |
| Your own models on GPUs, many services, several teams | Kubernetes, preferably a managed one |
| Strict rules about where things run, or your own data center | Kubernetes |

Kubernetes solves the problems of scale, and brings its own: much to learn, and somebody has to look after it. Use it when you have those problems, and not to prepare for them.

**To try it,** install [kind](https://kind.sigs.k8s.io/), which runs a small cluster inside Docker on your computer. Start a deployment with three copies, delete one pod, and watch Kubernetes replace it.

## Key points

- Containers make software portable. Kubernetes keeps many of them healthy.
- For AI, its main gifts are sharing GPUs and scaling up and down.
- Calling a model through an API? You probably don't need it yet.

---

**Next:** [section 11. Guardrails and security](../11-guardrails-and-security/README.md) · [Section overview](README.md) · [Home](../README.md)
