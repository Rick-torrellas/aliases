import subprocess

from src.application.drivenPorts import SystemExecutionEnginePort
from src.domain.valueObjects import ResolvedExecutionPlan
from src.infrastructure.drivenAdapters import SystemCommandExecutionError


class SubprocessExecutionEngineAdapter(SystemExecutionEnginePort):
    def execute_plan(self, plan: ResolvedExecutionPlan) -> None:
        """
        Ejecuta la plantilla del plan resuelto en el sistema operativo de forma segura.
        Mapea cualquier excepción de bajo nivel al error definido por el puerto.
        """
        try:
            print(f"🚀 [Engine] Ejecutando comando final: '{plan.execution_template}'")

            result = subprocess.run(
                plan.execution_template,
                shell=True,
                text=True,
                check=True
            )

        except subprocess.CalledProcessError as e:
            raise SystemCommandExecutionError(
                f"El comando falló con código de salida {e.returncode} para el alias '{plan.trigger_alias}'.",
                original_error=e
            )
        except (FileNotFoundError, PermissionError) as e:
            raise SystemCommandExecutionError(
                f"Fallo crítico de acceso/sistema para alias '{plan.trigger_alias}': {str(e)}",
                original_error=e
            )
        except Exception as e:
            raise SystemCommandExecutionError(
                f"Error inesperado en el motor de ejecución: {str(e)}",
                original_error=e
            )


__all__ = ["SubprocessExecutionEngineAdapter"]
