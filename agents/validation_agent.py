
import subprocess
import sys
import json
from pathlib import Path


def validation_agent():

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "tests",
            "-v"
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=120
    )

    output = result.stdout + "\n" + result.stderr

    validation = {
        "passed": result.returncode == 0,
        "exit_code": result.returncode,
        "test_output": output,
        "issues": [] if result.returncode == 0 else [
            "Automated tests failed. Review test output."
        ]
    }

    Path("artifacts").mkdir(exist_ok=True)

    Path("artifacts/validation_results.json").write_text(
        json.dumps(validation, indent=4),
        encoding="utf-8"
    )

    return validation
