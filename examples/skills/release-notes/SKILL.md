---
name: release-notes
description: Writes release notes for customers from a list of changes. Use when someone asks for release notes, a changelog, or "what's new" for a version.
---

# Release notes

1. Run `python scripts/group.py` with the list of changes. It sorts them into new, fixed and internal.
2. Leave out everything internal.
3. Write one sentence for each change: what the customer can do now. No ticket numbers.
4. Put changes that need action from the customer first, under "Please note".
5. If a change breaks something, read [references/breaking.md](references/breaking.md) before you write.

## Example

Change: `fix: null check in export job (#812)`
Text: "Exports no longer stop when a field is empty."

## Done when

- a customer without technical knowledge understands every sentence
- nothing internal is left
