"""Streaming: counting clicks per minute when some arrive late.

Each event has the time it happened and arrives in the order shown. A
watermark says "I believe I have seen everything up to this time". When it
passes the end of a window, the window closes and its result is published.

Run: python examples/10_streaming_windows.py
"""
WINDOW = 60             # seconds per window
ALLOWED_LATENESS = 20   # how long to wait for stragglers

# The second each click happened, in the order the clicks arrive.
ARRIVALS = [5, 30, 62, 55, 70, 85, 125, 40, 145]


def run(arrivals):
    open_windows, closed, latest = {}, {}, 0
    for happened in arrivals:
        start = happened // WINDOW * WINDOW
        latest = max(latest, happened)
        watermark = latest - ALLOWED_LATENESS

        if start in closed:
            print(f"click at {happened:>3}s  too late, window {start}-{start + WINDOW}s already closed")
            continue
        open_windows[start] = open_windows.get(start, 0) + 1
        out_of_order = "  (out of order, still counted)" if happened < latest else ""
        print(f"click at {happened:>3}s  watermark {watermark:>3}s{out_of_order}")

        for window in sorted(open_windows):
            if watermark >= window + WINDOW:
                closed[window] = open_windows.pop(window)
                print(f"    window {window}-{window + WINDOW}s closes with {closed[window]} clicks")
    return closed


if __name__ == "__main__":
    run(ARRIVALS)
