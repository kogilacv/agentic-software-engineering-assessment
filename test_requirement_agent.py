from agents.requirement_agent import requirement_agent

requirement = (
    "Build a scalable URL shortener service "
    "with APIs, persistence, and analytics."
)

result = requirement_agent(requirement)

print("\n===== REQUIREMENT ANALYSIS =====")
print(result)
