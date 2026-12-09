
def planning_agent(architecture):

    tasks = [
        {
            "id": "TASK-01",
            "name": "Create FastAPI application",
            "depends_on": []
        },
        {
            "id": "TASK-02",
            "name": "Define URL database model",
            "depends_on": ["TASK-01"]
        },
        {
            "id": "TASK-03",
            "name": "Implement URL creation and redirect APIs",
            "depends_on": ["TASK-02"]
        },
        {
            "id": "TASK-04",
            "name": "Implement analytics API",
            "depends_on": ["TASK-03"]
        },
        {
            "id": "TASK-05",
            "name": "Define API contract",
            "depends_on": ["TASK-01"]
        },
        {
            "id": "TASK-06",
            "name": "Generate unit and integration tests",
            "depends_on": ["TASK-03", "TASK-04", "TASK-05"]
        },
        {
            "id": "TASK-07",
            "name": "Prepare technical documentation",
            "depends_on": ["TASK-01"]
        },
        {
            "id": "TASK-08",
            "name": "Execute validation",
            "depends_on": ["TASK-06", "TASK-07"]
        }
    ]

    return {
        "total_tasks": len(tasks),
        "tasks": tasks,
        "execution_strategy": (
            "Execute independent tasks in parallel "
            "and dependent tasks sequentially."
        )
    }
