from src.application.drivenPorts import ShellAliasWriterPort, TerminalCommandRepositoryPort
from src.application.drivingPorts import GenerateAliasesUseCasePort


class GenerateShellAliasesUseCase(GenerateAliasesUseCasePort):
    def __init__(self, repository: TerminalCommandRepositoryPort, alias_writer: ShellAliasWriterPort):
        self._repository = repository
        self._alias_writer = alias_writer

    def generate_aliases(self) -> None:
        commands = self._repository.list_all()
        self._alias_writer.write_aliases(commands)


__all__ = ["GenerateShellAliasesUseCase"]
