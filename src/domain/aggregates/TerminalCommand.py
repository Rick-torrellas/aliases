import uuid

from ..domainExceptions import DomainException
from ..entities import SubCommand


class TerminalCommand:
    """
    [Aggregate Root]
    La raíz del agregado. Ahora también posee un 'execution_template' por si se
    invoca de manera directa/root en la terminal sin subcomandos adicionales.
    """

    def __init__(self, trigger_alias: str, description: str, execution_template: str = ""):
        self.id: uuid.UUID = uuid.uuid4()
        self.trigger_alias: str = trigger_alias
        self.description: str = description
        self.execution_template: str = execution_template  # Ej: "echo 'Comando raíz ejecutado'"
        self._sub_commands: dict[str, SubCommand] = {}
        self._domain_events: list[object] = []

    def register_sub_command(self, sub_command: SubCommand) -> None:
        """Registra un subcomando asegurando que no se duplique."""
        if sub_command.name in self._sub_commands:
            raise DomainException(f"El subcomando '{sub_command.name}' ya existe para '{self.trigger_alias}'.")
        self._sub_commands[sub_command.name] = sub_command

    def find_sub_command(self, name: str) -> SubCommand | None:
        return self._sub_commands.get(name)

    def record_event(self, event: object) -> None:
        self._domain_events.append(event)

    def pull_events(self) -> list[object]:
        events = self._domain_events[:]
        self._domain_events.clear()
        return events


__all__ = ["TerminalCommand"]
