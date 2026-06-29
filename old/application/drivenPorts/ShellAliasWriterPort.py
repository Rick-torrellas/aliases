from typing import Protocol

from src.domain.aggregates import TerminalCommand


class ShellAliasWriterPort(Protocol):
    """
    [Driven Port]
    Puerto de salida encargado de persistir los aliases en el archivo del sistema de archivos.
    """

    def write_aliases(self, commands: list[TerminalCommand]) -> None:
        """Escribe todos los alias/funciones de comandos dados en el shell config correspondiente."""
        ...
