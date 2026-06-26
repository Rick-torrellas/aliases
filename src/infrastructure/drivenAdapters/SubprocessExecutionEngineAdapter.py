import subprocess

from src.application.drivenPorts import SystemExecutionEnginePort
from src.domain.valueObjects import ResolvedExecutionPlan
from src.infrastructure.drivenAdapters import SystemCommandExecutionError


class SubprocessExecutionEngineAdapter(SystemExecutionEnginePort):
    def execute_plan(self, plan: ResolvedExecutionPlan) -> None:
        try:
            print(f"🚀 [Engine] Ejecutando plantilla final: '{plan.execution_template}'")
        except (subprocess.CalledProcessError, FileNotFoundError, PermissionError) as e:
            raise SystemCommandExecutionError(
                f"Fallo crítico de bajo nivel para alias '{plan.trigger_alias}': {str(e)}",
                original_error=e
            )


__all__ = ["SubprocessExecutionEngineAdapter"]
