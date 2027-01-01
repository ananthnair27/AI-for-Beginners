"""A pretend AI assistant that reports metrics and traces. No API key needed.

It answers made-up questions all the time, sometimes slowly and sometimes badly,
so that there is something to see in Grafana and Jaeger.
"""
import random
import time

from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from prometheus_client import Counter, Gauge, Histogram, start_http_server

RELEASE = "2027-01-15.2"
PRICE_IN, PRICE_OUT = 1.00 / 1e6, 5.00 / 1e6  # dollars per token, invented

# Labels have few possible values. Never use a user ID or a question as a label.
REQUESTS = Counter("assistant_requests_total", "Finished requests", ["feature", "status"])
TOKENS = Counter("assistant_tokens_total", "Tokens used", ["feature", "kind"])
COST = Counter("assistant_cost_usd_total", "Money spent", ["feature"])
CHECKED = Counter("assistant_answers_checked_total", "Answers scored by the quality check", ["result"])
SECONDS = Histogram("assistant_request_seconds", "Time for a whole request", ["feature"],
                    buckets=(0.1, 0.25, 0.5, 1, 2, 4, 8))
WORKING = Gauge("assistant_requests_in_progress", "Requests being handled now")


def setup_tracing():
    provider = TracerProvider(resource=Resource.create({
        "service.name": "assistant", "service.version": RELEASE}))
    provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter()))  # address comes from the environment
    trace.set_tracer_provider(provider)
    return trace.get_tracer("assistant")


def answer(tracer, feature):
    started = time.time()
    status = "ok"
    with WORKING.track_inprogress(), tracer.start_as_current_span("invoke_agent assistant") as root:
        root.set_attribute("gen_ai.operation.name", "invoke_agent")
        root.set_attribute("gen_ai.agent.name", "assistant")
        root.set_attribute("app.feature", feature)

        with tracer.start_as_current_span("retrieval help_pages") as span:
            slow = random.random() < 0.10  # one search in ten is slow
            time.sleep(random.uniform(0.6, 1.2) if slow else random.uniform(0.02, 0.06))
            span.set_attribute("gen_ai.operation.name", "retrieval")
            span.set_attribute("app.passages_found", random.choice([0, 3, 5, 5]))

        with tracer.start_as_current_span("chat small-model") as span:
            tokens_in, tokens_out = random.randint(800, 3000), random.randint(50, 400)
            time.sleep(tokens_out / 1000)
            span.set_attribute("gen_ai.operation.name", "chat")
            span.set_attribute("gen_ai.provider.name", "pretend")
            span.set_attribute("gen_ai.request.model", "small-model")
            span.set_attribute("gen_ai.usage.input_tokens", tokens_in)
            span.set_attribute("gen_ai.usage.output_tokens", tokens_out)
            if random.random() < 0.02:
                status = "error"
                span.set_status(trace.StatusCode.ERROR, "the model did not answer in time")

    REQUESTS.labels(feature, status).inc()
    TOKENS.labels(feature, "input").inc(tokens_in)
    TOKENS.labels(feature, "output").inc(tokens_out)
    COST.labels(feature).inc(tokens_in * PRICE_IN + tokens_out * PRICE_OUT)
    SECONDS.labels(feature).observe(time.time() - started)
    if status == "ok" and random.random() < 0.3:  # score a sample, as a judge would
        CHECKED.labels("pass" if random.random() < 0.94 else "fail").inc()


if __name__ == "__main__":
    start_http_server(8000)  # Prometheus reads http://app:8000/metrics
    tracer = setup_tracing()
    while True:
        answer(tracer, random.choices(["refunds", "orders"], weights=[1, 3])[0])
