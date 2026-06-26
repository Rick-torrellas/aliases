import uuid

from ..valueObjects import CommandArgument


class SubCommand:
    """
    [Entity]
    Representa una ramificación específica de un comando principal.
    Ahora incluye 'execution_template' para mapear la acción real que ejecutará el sistema.
    """

    def __init__(self, name: str, description: str, execution_template: str = ""):
        self.id: uuid.UUID = uuid.uuid4()
        self.name: str = name
        self.description: str = description
        self.execution_template: str = execution_template  # Ej: "yt-dlp --format mp3 {artista}"
        self._arguments: list[CommandArgument] = []

    def add_argument(self, argument: CommandArgument) -> None:
        """Modifica el estado de la entidad agregando un objeto de valor."""
        self._arguments.append(argument)

    @property
    def arguments(self) -> list[CommandArgument]:
        return self._arguments


__all__ = ["SubCommand"]
