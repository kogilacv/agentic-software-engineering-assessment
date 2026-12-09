
import json
from pathlib import Path


def brownfield_agent(requirement):
    root = Path.cwd()

    files_to_inspect = {
        "application": root / "generated/url_shortener/app/main.py",
        "tests": root / "tests/test_url_shortener.py",
        "api_contract": root / "artifacts/api_contract.json",
        "technical_design": root / "artifacts/technical_design.md"
    }

    inspection = {}

    for name, path in files_to_inspect.items():
        inspection[name] = {
            "path": str(path),
            "exists": path.exists()
        }

    app_path = files_to_inspect["application"]

    if not app_path.exists():
        raise FileNotFoundError("URL Shortener application not found")

    source = app_path.read_text(encoding="utf-8")

    detected_features = {
        "fastapi": "FastAPI" in source,
        "url_creation_api": '@app.post("/api/v1/urls")' in source,
        "redirect_api": '@app.get("/{code}")' in source,
        "analytics_api": '@app.get("/api/v1/urls/{code}/analytics")' in source,
        "in_memory_storage": "urls = {}" in source and "analytics = {}" in source,
        "authentication_present": "APIKeyHeader" in source or "api_key" in source.lower()
    }

    impacted_modules = [
        {
            "module": "generated/url_shortener/app/main.py",
            "impact": "Add API-key validation to URL creation and analytics APIs."
        },
        {
            "module": "tests/test_url_shortener.py",
            "impact": "Add authentication tests for valid, missing and invalid keys."
        },
        {
            "module": "artifacts/api_contract.json",
            "impact": "Document API-key authentication requirements."
        },
        {
            "module": "artifacts/technical_design.md",
            "impact": "Document authentication architecture and security risks."
        }
    ]

    report = {
        "scenario": "brownfield",
        "requirement": requirement,
        "existing_application_inspection": inspection,
        "detected_features": detected_features,
        "impacted_modules": impacted_modules,
        "unchanged_behavior": [
            "Public short URL redirects remain accessible without authentication."
        ],
        "risks": [
            "Do not hard-code API keys.",
            "Do not expose API keys in application logs.",
            "Communicate authentication changes to existing API clients.",
            "Verify public redirects remain accessible."
        ],
        "implementation_status": "analysis_only",
        "note": "Analysis only. Existing application code has not been modified."
    }

    output_dir = root / "artifacts"
    output_dir.mkdir(exist_ok=True)

    output_path = output_dir / "brownfield_impact_report.json"
    output_path.write_text(json.dumps(report, indent=4), encoding="utf-8")

    return report
