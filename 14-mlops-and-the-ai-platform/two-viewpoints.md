# MLOps and the AI platform: two viewpoints

> **In one line:** The platform engineer builds the road, and the developer drives on it without asking for permission at each turn.

New to the idea? [The two viewpoints](../TWO-VIEWPOINTS.md) explains who does what, and why.

## Who builds what

| Concept | Software developer or ML engineer | Platform engineer |
| --- | --- | --- |
| **Tracking** | Logs parameters, scores and data versions | Runs the MLflow server, its storage and its login |
| **Pipelines** | Writes the steps | Offers Kubeflow, base images, schedules and GPU queues |
| **Training** | Writes the training code, and makes it able to resume | Offers runtimes, fast storage, quotas, spare machines |
| **Serving** | Chooses batch or online, and sets the time limit | Offers KServe or vLLM, scaling and canary releases |
| **Gateway** | Asks for `assistant`, and handles "blocked" politely | Runs it, with keys, budgets, fallback and company rules |
| **Metrics** | Adds numbers that matter for the product | Runs Prometheus and Grafana, and limits labels |
| **Traces** | Names the steps, adds versions | Runs the collector, masks and samples |
| **Responsible AI** | Rules for this product, tests for fairness | Rules for everybody, and the proof that they ran |

## How it fits together

```mermaid
graph TD
    subgraph Dev["Developer"]
        A["Code, prompt, tests"]
    end
    subgraph Plat["Platform"]
        B["Template: pipeline, dashboard, alerts included"]
        C["CI: tests and evaluation gate"]
        D["Serving and gateway"]
        E["Collector, Prometheus, traces"]
    end
    A --> C
    B --> C
    C --> D
    D --> E
    E -->|"what users really do"| A
```

## The same thing, from both sides

**The developer's half** is one call to one name, with no provider and no key in sight:

```python
client = OpenAI(base_url="https://ai-gateway.internal/v1", api_key=TEAM_KEY)

reply = client.chat.completions.create(
    model="assistant",                       # a role, and not a product
    messages=[{"role": "user", "content": question}])
```

**The platform engineer's half** gives each service a dashboard and an alert without handwork. In Kubernetes, one small file tells Prometheus to read a new service:

```yaml
apiVersion: monitoring.coreos.com/v1
kind: ServiceMonitor
metadata:
  name: assistant
spec:
  selector:
    matchLabels: {app: assistant}
  endpoints:
    - port: metrics
      interval: 15s
      sampleLimit: 5000          # protects everyone from one team's label mistake
```

*These are sketches with invented names, to show the split. They haven't been run.*

## Agree on this first

What a team gets *for free* when it uses the road (tracing, cost reports, safe releases), and what it must do itself (quality). If the road isn't easier than the field beside it, people walk through the field.

---

[Section overview](README.md) · [All viewpoints](../TWO-VIEWPOINTS.md) · [Home](../README.md)
