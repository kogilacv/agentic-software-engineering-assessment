
import json
from pathlib import Path


def execution_agent(analysis, architecture, plan):

    output_dir = Path("artifacts")
    output_dir.mkdir(exist_ok=True)

    # 1. Generate API contract
    api_contract = {
        "service": "URL Shortener",
        "version": "v1",
        "endpoints": [
            {
                "method": "POST",
                "path": "/api/v1/urls",
                "purpose": "Create a short URL",
                "request": {
                    "original_url": "https://example.com",
                    "expiration_days": 30
                },
                "response": {
                    "short_code": "abc12345",
                    "status": "created"
                }
            },
            {
                "method": "GET",
                "path": "/{short_code}",
                "purpose": "Redirect to original URL"
            },
            {
                "method": "GET",
                "path": "/api/v1/urls/{short_code}/analytics",
                "purpose": "Retrieve click analytics"
            },
            {
                "method": "GET",
                "path": "/health",
                "purpose": "Check service health"
            }
        ]
    }

    # 2. Generate implementation plan
    implementation = {
        "requirement_analysis": analysis,
        "architecture": architecture,
        "execution_plan": plan
    }

    # 3. Generate technical documentation
    documentation = f"""
# URL Shortener - Technical Design

## Objective
{analysis['problem']}

## Functional Requirements
{chr(10).join('- ' + item for item in analysis['functional_requirements'])}

## Non-Functional Requirements
{chr(10).join('- ' + item for item in analysis['non_functional_requirements'])}

## Architecture
{json.dumps(architecture, indent=2)}

## Implementation Tasks
{json.dumps(plan['tasks'], indent=2)}

## Assumptions
{chr(10).join('- ' + item for item in analysis['assumptions'])}

## Open Questions
{chr(10).join('- ' + item for item in analysis['ambiguities'])}
"""

    # 4. Generate test plan
    test_plan = {
        "test_cases": [
            "Verify health API returns healthy status",
            "Verify URL creation with valid input",
            "Verify redirect returns HTTP 302",
            "Verify analytics counts URL clicks",
            "Verify invalid URL input is rejected",
            "Verify unknown short code returns HTTP 404",
            "Verify expired URL returns HTTP 410"
        ]
    }

    # Save all generated deliverables
    files = {
        "api_contract.json": api_contract,
        "implementation_plan.json": implementation,
        "test_plan.json": test_plan
    }

    for filename, content in files.items():
        (output_dir / filename).write_text(
            json.dumps(content, indent=4),
            encoding="utf-8"
        )

    (output_dir / "technical_design.md").write_text(
        documentation,
        encoding="utf-8"
    )

    return {
        "status": "generated",
        "output_directory": str(output_dir),
        "generated_files": list(files.keys()) + [
            "technical_design.md"
        ]
    }
