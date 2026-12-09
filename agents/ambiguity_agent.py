
import json
from pathlib import Path


def ambiguity_agent(requirement):
    ambiguities = [
        {
            "area": "Notification channel",
            "question": "Should notifications be sent through email, SMS, push notifications, or multiple channels?"
        },
        {
            "area": "Payment events",
            "question": "Should notifications be triggered for successful, failed, pending, or refunded payments?"
        },
        {
            "area": "Retry policy",
            "question": "How many times should failed notifications be retried, and at what intervals?"
        },
        {
            "area": "Delivery guarantee",
            "question": "Is at-least-once delivery sufficient, or is duplicate prevention required?"
        },
        {
            "area": "Scale",
            "question": "What is the expected notification volume and peak requests per second?"
        },
        {
            "area": "Security",
            "question": "What customer data can be included in notifications, and what authentication is required?"
        }
    ]

    assumptions = [
        "The service will expose REST APIs.",
        "Payment events will be received from an existing payment system.",
        "Customer contact details will be obtained from an authorized source.",
        "Failed notification attempts will be logged for investigation."
    ]

    report = {
        "scenario": "ambiguous",
        "requirement": requirement,
        "ambiguities": ambiguities,
        "assumptions": assumptions,
        "recommended_next_action": "Obtain clarification and human approval before implementation.",
        "implementation_status": "blocked_pending_clarification"
    }

    output_dir = Path("artifacts")
    output_dir.mkdir(exist_ok=True)

    output_path = output_dir / "ambiguity_analysis.json"
    output_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    return report
