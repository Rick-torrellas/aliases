from src.application.drivenPorts.SystemExecutionEnginePort import EngineExecutionPortError


class SystemCommandExecutionError(EngineExecutionPortError):
    """
    Excepción de infraestructura lanzada cuando el motor de ejecución
    del sistema operativo falla.

    🟢 CORREGIDO: Ahora hereda de EngineExecutionPortError cumpliendo con el
    principio de inversión de dependencias.
    """
    def __init__(self, message: str, original_error: Exception = None):
        super().__init__(message)
        self.original_error = original_error


__all__ = ["SystemCommandExecutionError"]
