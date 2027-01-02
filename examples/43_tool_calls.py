"""Several tool calls at once, and errors that tell the model what to do next.

Reading may run side by side. Writing runs one after the other. Each call gets an
answer, also the ones that failed or were skipped. The model is scripted.

Run: python examples/43_tool_calls.py
"""
import time
from concurrent.futures import ThreadPoolExecutor

READ_ONLY = {"get_weather", "get_price"}
PRICES = {"train": 89, "bus": 35}


class ToolError(Exception):
    def __init__(self, kind, message, retry):
        self.info = {"kind": kind, "message": message, "retry": retry}


def get_weather(city):
    time.sleep(0.2)
    if city == "Atlantis":
        raise ToolError("not_found", "No city 'Atlantis'. Ask the user which city they mean.", False)
    return {"city": city, "rain": city == "Bergen"}


flaky = {"failures": 1}


def get_price(by):
    time.sleep(0.2)
    if by == "bus" and flaky["failures"]:
        flaky["failures"] -= 1
        raise ToolError("temporary", "The price service is busy.", True)
    return {"by": by, "euros": PRICES[by]}


def book(by, euros):
    if euros != PRICES[by]:
        raise ToolError("conflict", f"The price is now {PRICES[by]} euros. Show it to the user again.", False)
    return {"booked": by}


def send_mail(text):
    return {"sent": True}


TOOLS = {f.__name__: f for f in (get_weather, get_price, book, send_mail)}


def call(c):
    for attempt in range(3):
        try:
            return {"id": c["id"], "ok": True, "result": TOOLS[c["name"]](**c["args"])}
        except ToolError as e:
            if not (e.info["retry"] and c["name"] in READ_ONLY and attempt < 2):
                return {"id": c["id"], "ok": False, "error": e.info}
            time.sleep(0.05 * 2 ** attempt)                  # the program repeats, and not the model
        except TypeError as e:
            return {"id": c["id"], "ok": False, "error": {"kind": "bad_input", "message": str(e), "retry": False}}


def run(calls):
    """All results go back together, in the order of the calls."""
    if all(c["name"] in READ_ONLY for c in calls):
        with ThreadPoolExecutor() as pool:
            return list(pool.map(call, calls))
    results, broken = [], None
    for c in calls:
        if broken:
            results.append({"id": c["id"], "ok": False, "error": {
                "kind": "skipped", "message": f"Not carried out, because {broken} failed before.", "retry": False}})
            continue
        results.append(call(c))
        if not results[-1]["ok"]:
            broken = c["name"]
    return results


def show(title, calls):
    start = time.perf_counter()
    results = run(calls)
    print(f"{title} ({round(time.perf_counter() - start, 1)} s)")
    for c, r in zip(calls, results):
        print(f"   {c['id']} {c['name']:<12}", r.get("result") or f"{r['error']['kind']}: {r['error']['message']}")


def main():
    def c(i, name, **args):
        return {"id": f"c{i}", "name": name, "args": args}
    start = time.perf_counter()
    for city in ("Oslo", "Bergen", "Paris", "Rome"):
        get_weather(city)
    print(f"Four cities, one after the other ({round(time.perf_counter() - start, 1)} s)")
    show("Four cities at once", [c(i, "get_weather", city=x) for i, x in enumerate(["Oslo", "Bergen", "Paris", "Atlantis"], 1)])
    show("A busy service, repeated by the program", [c(1, "get_price", by="train"), c(2, "get_price", by="bus")])
    show("Booking and then a mail", [c(1, "book", by="train", euros=79), c(2, "send_mail", text="Booked!")])


if __name__ == "__main__":
    main()
