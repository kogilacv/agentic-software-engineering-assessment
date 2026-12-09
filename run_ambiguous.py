
import json
from agents.ambiguity_agent import ambiguity_agent


def main():
    requirement = (
        "Build a payment notification service "
        "that sends notifications to customers."
    )

    print("\n===== AMBIGUOUS REQUIREMENT ANALYSIS =====")

    report = ambiguity_agent(requirement)

    print("\nIdentified ambiguities:")
    for item in report["ambiguities"]:
        print(f"\n{item['area']}:")
        print(f"  Clarification: {item['question']}")

    print("\nAssumptions:")
    for assumption in report["assumptions"]:
        print(f"- {assumption}")

    print("\nHuman review required.")
    approval = input(
        "\nApprove these assumptions for further design? (yes/no): "
    ).strip().lower()

    if approval == "yes":
        report["implementation_status"] = "approved_for_design"
        report["human_approved"] = True
        print("\nAssumptions approved for further design.")
    else:
        report["implementation_status"] = "blocked_pending_clarification"
        report["human_approved"] = False
        print("\nImplementation blocked. Clarification is required.")

    with open("artifacts/ambiguity_analysis.json", "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\nFinal status:", report["implementation_status"])
    print("Report saved: artifacts/ambiguity_analysis.json")


if __name__ == "__main__":
    main()
