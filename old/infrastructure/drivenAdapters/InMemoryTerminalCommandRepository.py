from src.application.drivenPorts import TerminalCommandRepositoryPort
from src.domain.aggregates import TerminalCommand


class InMemoryTerminalCommandRepository(TerminalCommandRepositoryPort):
    def __init__(self):
        self._commands: dict[str, TerminalCommand] = {}

    def save(self, command: TerminalCommand) -> None:
        self._commands[command.trigger_alias] = command

    def find_by_alias(self, alias: str) -> TerminalCommand | None:
        return self._commands.get(alias)

    def list_all(self) -> list[TerminalCommand]:
        return list(self._commands.values())


__all__ = ["InMemoryTerminalCommandRepository"]
