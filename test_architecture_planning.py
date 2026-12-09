
from agents.requirement_agent import requirement_agent
from agents.architecture_agent import architecture_agent
from agents.planning_agent import planning_agent

requirement = (
    "Build a scalable URL shortener service "
    "with APIs, persistence, and analytics."
)

# Stage 1: Requirement analysis
analysis = requirement_agent(requirement)

# Stage 2: Architecture design
architecture = architecture_agent(analysis)

# Stage 3: Task planning
plan = planning_agent(architecture)

print("\n===== ARCHITECTURE =====")
print(architecture)

print("\n===== EXECUTION PLAN =====")
for task in plan["tasks"]:
    print(task)

print("\nTotal tasks:", plan["total_tasks"])
