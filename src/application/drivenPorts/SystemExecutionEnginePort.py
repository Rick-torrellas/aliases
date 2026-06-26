from typing import Protocol

from src.domain.valueObjects import ResolvedExecutionPlan


class EngineExecutionPortError(Exception):
    pass


class SystemExecutionEnginePort(Protocol):
    """[Driven Port] Única responsabilidad: Ejecutar un plan de bajo nivel ya resuelto."""

    def execute_plan(self, plan: ResolvedExecutionPlan) -> None:
        """
        @raises EngineExecutionPortError
        """
        ...
