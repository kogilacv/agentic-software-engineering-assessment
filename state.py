
from typing import TypedDict


class EngineeringState(TypedDict, total=False):
    requirement: str
    normalized_requirement: dict
    architecture: dict
    tasks: dict
    execution_results: dict
    validation_results: dict
    human_approved: bool
    status: str
    final_summary: dict
