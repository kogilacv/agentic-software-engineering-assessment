
def requirement_agent(requirement):
    """Analyze a software requirement and return structured results."""

    text = requirement.lower()

    functional = []
    non_functional = []
    ambiguities = []
    assumptions = []

    # Identify functional requirements
    if "url shortener" in text:
        functional.extend([
            "Create short URLs from original URLs",
            "Redirect users from short URLs to original URLs",
            "Provide an API to create and retrieve URLs"
        ])

    if "analytics" in text:
        functional.append("Track URL usage and click counts")

    if "persistence" in text:
        functional.append("Store URL records persistently")

    # Identify non-functional requirements
    if "scalable" in text:
        non_functional.append(
            "Support increasing traffic and concurrent requests"
        )

    non_functional.extend([
        "Provide API input validation and error handling",
        "Protect stored data and API access"
    ])

    # Identify missing details
    ambiguities.extend([
        "Expected requests per second and user volume are not specified",
        "URL expiration and retention policies are not specified",
        "Authentication and authorization requirements are unclear",
        "Analytics reporting requirements are not defined"
    ])

    # Record assumptions
    assumptions.extend([
        "REST APIs will be used",
        "PostgreSQL will provide persistent storage",
        "Redis may be used for caching",
        "FastAPI will be used for implementation"
    ])

    return {
        "problem": requirement,
        "functional_requirements": functional,
        "non_functional_requirements": non_functional,
        "ambiguities": ambiguities,
        "assumptions": assumptions,
        "suggested_components": [
            "FastAPI",
            "PostgreSQL",
            "Redis",
            "Pytest"
        ]
    }
