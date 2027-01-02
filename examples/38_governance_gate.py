"""Governance as code: an inventory, risk levels, and a gate that says what's missing.

Rules on paper are forgotten. Here, a system can't go live until its record is complete.
The levels, questions and numbers are examples. Your organization chooses its own.

Run: python examples/38_governance_gate.py
"""
from datetime import date

TODAY = date(2027, 1, 15)
REVIEW_EVERY = {"low": 730, "medium": 365, "high": 180}          # days
NEEDED = {
    "low": ["owner", "purpose"],
    "medium": ["owner", "purpose", "test_report", "off_switch"],
    "high": ["owner", "purpose", "test_report", "off_switch",
             "impact_assessment", "red_team_report", "human_review", "approved_by"],
}

INVENTORY = [
    {"name": "Meeting summaries", "owner": "Kim", "purpose": "Summaries for the team",
     "reviewed": date(2026, 6, 1)},
    {"name": "Support bot", "owner": "Ravi", "purpose": "Answers questions about orders",
     "talks_to_public": True, "test_report": "t-41", "reviewed": date(2025, 11, 3)},
    {"name": "CV ranking", "owner": "Lena", "purpose": "Sorts applications",
     "decides_about_people": True, "test_report": "t-52", "off_switch": "flag cv_rank",
     "human_review": "recruiter reads every rejection", "reviewed": date(2026, 12, 10)},
    {"name": "Refund agent", "owner": "", "purpose": "Pays refunds up to $50",
     "acts_alone": True, "moves_money": True, "test_report": "t-60", "off_switch": "gateway key",
     "impact_assessment": "ia-7", "red_team_report": "r-9", "human_review": "above $50",
     "approved_by": "Ravi", "reviewed": date(2026, 12, 20)},
]


def risk(system):
    """Questions anyone can answer in a minute. The worst answer wins."""
    if system.get("decides_about_people") or (system.get("acts_alone") and system.get("moves_money")):
        return "high"
    if system.get("talks_to_public") or system.get("acts_alone") or system.get("personal_data"):
        return "medium"
    return "low"


def problems(system):
    level = risk(system)
    found = [f"missing: {item}" for item in NEEDED[level] if not system.get(item)]
    if system.get("approved_by") and system["approved_by"] == system.get("owner"):
        found.append("the owner approved their own system")
    age = (TODAY - system["reviewed"]).days
    if age > REVIEW_EVERY[level]:
        found.append(f"review is {age - REVIEW_EVERY[level]} days late")
    return level, found


def main():
    for system in INVENTORY:
        level, found = problems(system)
        print(f"{system['name']:<18} {level:<7} {'STOP' if found else 'may run'}")
        for item in found:
            print(f"{'':<18} - {item}")

    print("\nSomebody fills the gaps of the refund agent, a little too quickly:")
    agent = dict(INVENTORY[3], owner="Ravi")
    print("  ", problems(agent)[1])
    agent["approved_by"] = "Mei"
    print("  ", problems(agent)[1] or "may run")

    print("\nA new feature: the meeting summaries now rate how well each person did.")
    changed = dict(INVENTORY[0], decides_about_people=True)
    print("   low ->", *problems(changed)[:1], "| open points:", len(problems(changed)[1]))


if __name__ == "__main__":
    main()
