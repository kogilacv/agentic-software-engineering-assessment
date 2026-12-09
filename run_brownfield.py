
import json
from agents.brownfield_agent import brownfield_agent


def main():
    requirement = (
        "Add API-key authentication to the URL creation and analytics APIs. "
        "Keep the public URL redirect API accessible without authentication."
    )

    print("\n===== BROWNFIELD ANALYSIS =====")

    report = brownfield_agent(requirement)

    print("\nExisting application inspection:")
    print(json.dumps(report["existing_application_inspection"], indent=4))

    print("\nDetected features:")
    print(json.dumps(report["detected_features"], indent=4))

    print("\nImpacted modules:")
    for item in report["impacted_modules"]:
        print(f"- {item['module']}: {item['impact']}")

    print("\nRisks:")
    for risk in report["risks"]:
        print(f"- {risk}")

    print("\nReport saved:")
    print("artifacts/brownfield_impact_report.json")

    print("\nImplementation status:", report["implementation_status"])


if __name__ == "__main__":
    main()
