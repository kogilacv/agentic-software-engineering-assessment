
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt

from state import EngineeringState

from agents.requirement_agent import requirement_agent
from agents.architecture_agent import architecture_agent
from agents.planning_agent import planning_agent
from agents.execution_agent import execution_agent
from agents.validation_agent import validation_agent


def requirement_node(state):
    result = requirement_agent(state["requirement"])
    return {"normalized_requirement": result}


def architecture_node(state):
    result = architecture_agent(
        state["normalized_requirement"]
    )
    return {"architecture": result}


def planning_node(state):
    result = planning_agent(state["architecture"])
    return {"tasks": result}


def execution_node(state):
    result = execution_agent(
        state["normalized_requirement"],
        state["architecture"],
        state["tasks"]
    )
    return {"execution_results": result}


def validation_node(state):
    result = validation_agent()
    return {"validation_results": result}


def validation_router(state):
    if state["validation_results"]["passed"]:
        return "human_review"

    return "blocked"


def blocked_node(state):
    return {
        "status": "blocked",
        "human_approved": False
    }


def human_review_node(state):

    approval = interrupt({
        "message": "Review the generated engineering outputs.",
        "validation": state["validation_results"],
        "generated_files": state["execution_results"]
    })

    return {
        "human_approved": bool(approval),
        "status": "approved" if approval else "rejected"
    }



def summary_node(state):

    validation = state["validation_results"]

    summary = {
        "requirement": state["requirement"],
        "generated_files": state["execution_results"],
        "validation_passed": validation["passed"],
        "validation_exit_code": validation["exit_code"],
        "validation_output": validation["test_output"],
        "validation_issues": validation["issues"],
        "human_approved": state.get("human_approved", False),
        "final_status": state["status"]
    }

    return {"final_summary": summary}



def build_workflow():

    graph = StateGraph(EngineeringState)

    graph.add_node("requirements", requirement_node)
    graph.add_node("architecture", architecture_node)
    graph.add_node("planning", planning_node)
    graph.add_node("execution", execution_node)
    graph.add_node("validation", validation_node)
    graph.add_node("blocked", blocked_node)
    graph.add_node("human_review", human_review_node)
    graph.add_node("summary", summary_node)

    graph.add_edge(START, "requirements")
    graph.add_edge("requirements", "architecture")
    graph.add_edge("architecture", "planning")
    graph.add_edge("planning", "execution")
    graph.add_edge("execution", "validation")

    graph.add_conditional_edges(
        "validation",
        validation_router,
        {
            "human_review": "human_review",
            "blocked": "blocked"
        }
    )

    graph.add_edge("blocked", "summary")
    graph.add_edge("human_review", "summary")
    graph.add_edge("summary", END)

    return graph.compile(checkpointer=MemorySaver())
