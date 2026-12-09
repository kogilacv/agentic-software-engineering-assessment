
import os

from langgraph.types import Command
from orchestrator.workflow import build_workflow


def main():

    app = build_workflow()

    initial_state = {
        "requirement": (
            "Build a scalable URL shortener service "
            "with APIs, persistence, and analytics."
        )
    }

    config = {
        "configurable": {
            "thread_id": "url-shortener-assessment-001"
        }
    }

    print("\n===== AGENTIC ENGINEERING WORKFLOW =====")

    result = app.invoke(initial_state, config=config)

    if "__interrupt__" in result:

        print("\n===== HUMAN REVIEW REQUIRED =====")
        print("Validation passed.")
        print("Generated files are ready for review.")

        if os.getenv("CI", "").lower() == "true":

            approval = os.getenv(
                "ASSESSMENT_CI_APPROVAL", "no"
            ).strip().lower()

            print("\nCI mode: Using configured approval:", approval)

        else:

            approval = input(
                "\nApprove generated outputs? (yes/no): "
            ).strip().lower()

        result = app.invoke(
            Command(resume=(approval == "yes")),
            config=config
        )

    print("\n===== FINAL ENGINEERING SUMMARY =====")
    print(result.get("final_summary", result))


if __name__ == "__main__":
    main()
