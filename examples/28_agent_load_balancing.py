"""Four model servers, many agents. Which server gets the next step?

An agent calls the model again and again, with a history that keeps growing.
A server that saw the last step still has that history in its cache, and
answers faster. So the best server isn't simply the next one, or the emptiest.

Run: python examples/28_agent_load_balancing.py
"""
import heapq
import random

SERVERS = 4
AGENTS = 300


def make_agents(seed=7):
    """Each agent starts at some moment and takes a number of steps. A few take very many."""
    rng = random.Random(seed)
    return [(rng.uniform(0, 1500), min(60, int(rng.paretovariate(1.1) * 3))) for _ in range(AGENTS)]


def round_robin(turn, home, free_at, now):
    return turn % SERVERS


def least_busy(turn, home, free_at, now):
    return min(range(SERVERS), key=lambda s: free_at[s])


def sticky(turn, home, free_at, now):
    return least_busy(turn, None, free_at, now) if home is None else home


def cache_aware(turn, home, free_at, now, patience=6):
    """Go home for the cache, unless the line there is much longer than elsewhere."""
    best = least_busy(turn, None, free_at, now)
    if home is None or max(free_at[home], now) - max(free_at[best], now) > patience:
        return best
    return home


def simulate(policy, trouble=False):
    free_at = [0.0] * SERVERS
    cached = {}                                            # agent -> server with its history
    events = [(start, agent, 0) for agent, (start, _) in enumerate(make_agents())]
    steps = [count for _, count in make_agents()]
    heapq.heapify(events)
    times, hits, turn = [], 0, 0
    while events:
        now, agent, step = heapq.heappop(events)
        server = policy(turn, cached.get(agent), free_at, now)
        turn += 1
        hit = cached.get(agent) == server
        hits += hit
        work = 1.0 if hit else 1.0 + 0.15 * step           # read the whole history again
        if trouble and server == 0 and now > 400:
            work *= 5                                      # server 0 has become slow
        done = max(now, free_at[server]) + work
        free_at[server], cached[agent] = done, server
        times.append(done - now)
        if step + 1 < steps[agent]:
            heapq.heappush(events, (done + 2, agent, step + 1))   # the agent uses a tool
    times.sort()
    return hits / len(times), sum(times) / len(times), times[int(len(times) * 0.95)]


def main():
    for title, trouble in (("All servers are healthy", False), ("One server becomes slow", True)):
        print(f"{title}\n{'policy':<14}{'cache used':>10}{'mean wait':>11}{'slowest 5%':>12}")
        for policy in (round_robin, least_busy, sticky, cache_aware):
            hit, mean, p95 = simulate(policy, trouble)
            print(f"{policy.__name__:<14}{hit:>10.0%}{mean:>10.1f}s{p95:>10.1f}s+")
        print()


if __name__ == "__main__":
    main()
