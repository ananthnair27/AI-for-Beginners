"""Hooks: code that runs at fixed moments of an agent's work, whatever the model thinks.

Before a tool runs, a hook may refuse it. After it ran, a hook may check the result.
At the end, a hook may say "not finished yet". The steps of the agent are scripted.

Run: python examples/42_hooks.py
"""
import re
import shlex

PROTECTED = (".env", "secrets/", ".github/workflows/")


def no_secrets(tool, args):
    path = args.get("path", "")
    if tool in ("write_file", "read_file") and any(part in path for part in PROTECTED):
        return f"{path} is protected. Ask a person to change it."


def no_danger(tool, args):
    if tool != "shell":
        return None
    parts = shlex.split(args["command"])
    if parts[:1] == ["rm"] and any(re.fullmatch(r"-\w*[rR]\w*", p) for p in parts):
        return "Deleting folders isn't allowed. Name the single files."
    if parts[:2] == ["git", "push"] and ("--force" in parts or "main" in parts):
        return "Push to a branch of your own, and open a pull request."


def formatted(tool, args, result):
    if tool == "write_file" and args["path"].endswith(".py") and "\t" in args["text"]:
        return result + " | note from the formatter: use spaces, and not tabs"
    return result


BEFORE, AFTER = [no_secrets, no_danger], [formatted]


def run(tool, args, world):
    for hook in BEFORE:
        reason = hook(tool, args)
        if reason:
            return "REFUSED: " + reason          # goes back to the model, which can try another way
    if tool == "shell" and args["command"] == "pytest":
        result = "2 passed" if world["fixed"] else "1 failed, 1 passed"
        world["tests"] = result
    else:
        result = "ok"
    if tool == "write_file":
        world["tests"] = None                    # something changed, so old results don't count
        world["fixed"] = world["fixed"] or "fix" in args["text"]
    for hook in AFTER:
        result = hook(tool, args, result)
    return result


def may_stop(world):
    if world["tests"] is None:
        return "You changed something after the last test run. Run the tests."
    if "failed" in world["tests"]:
        return "Tests fail. Fix them, or explain why you can't."


def main():
    world = {"tests": None, "fixed": False}
    steps = [("read_file", {"path": ".env"}), ("shell", {"command": "rm -rf build"}),
             ("write_file", {"path": "cart.py", "text": "\treturn total"}), "done",
             ("shell", {"command": "pytest"}), "done",
             ("write_file", {"path": "cart.py", "text": "fix: empty cart"}),
             ("shell", {"command": "pytest"}), ("shell", {"command": "git push origin main"}),
             ("shell", {"command": "git push origin fix-cart"}), "done"]
    for step in steps:
        if step == "done":
            reason = may_stop(world)
            print("agent: I'm finished.\n   hook:", reason or "fine, you may stop")
        else:
            tool, args = step
            print(f"agent: {tool} {args.get('path') or args.get('command')}\n   {run(tool, args, world)}")


if __name__ == "__main__":
    main()
