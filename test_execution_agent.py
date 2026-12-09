
from agents.requirement_agent import requirement_agent
from agents.architecture_agent import architecture_agent
from agents.planning_agent import planning_agent
from agents.execution_agent import execution_agent

requirement = (
    "Build a scalable URL shortener service "
    "with APIs, persistence, and analytics."
)

analysis = requirement_agent(requirement)
architecture = architecture_agent(analysis)
plan = planning_agent(architecture)

result = execution_agent(
    analysis,
    architecture,
    plan
)

print("\n===== EXECUTION RESULT =====")
print(result)
