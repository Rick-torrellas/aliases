from typing import Protocol


class ExecuteCommandUseCasePort(Protocol):
    """
    [Driving Port]
    Puerto de entrada para ejecutar comandos adaptativos desde cualquier interfaz de usuario (ej. Terminal).
    """
    def execute(self, trigger_alias: str, raw_input: str) -> None:
        ...


__all__ = ["ExecuteCommandUseCasePort"]
