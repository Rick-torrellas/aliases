from typing import Protocol

from src.domain.aggregates import TerminalCommand


class TerminalCommandRepositoryPort(Protocol):
    """
    [Driven Port]
    Puerto de salida para persistir o recuperar las definiciones de los comandos de la terminal.
    """

    def find_by_alias(self, alias: str) -> TerminalCommand | None:
        """Busca un agregado TerminalCommand por su alias raíz (ej. 'down')."""
        ...

    def list_all(self) -> list[TerminalCommand]:
        """Retorna todos los comandos de la terminal registrados."""
        ...
