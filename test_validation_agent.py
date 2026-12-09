
from agents.validation_agent import validation_agent

result = validation_agent()

print("\n===== VALIDATION RESULTS =====")
print("Passed:", result["passed"])
print("Exit code:", result["exit_code"])
print("\nTest output:")
print(result["test_output"])
print("\nIssues:", result["issues"])
