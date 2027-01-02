"""Sorts changes by their prefix. Reads one change per line."""
import sys

GROUPS = {"feat": "new", "fix": "fixed"}
for line in sys.stdin:
    prefix, _, text = line.strip().partition(":")
    print(f"{GROUPS.get(prefix.rstrip('!'), 'internal')}{' (breaks something)' if '!' in prefix else ''}: {text.strip()}")
