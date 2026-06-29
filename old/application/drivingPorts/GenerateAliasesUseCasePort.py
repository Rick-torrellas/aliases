from typing import Protocol


class GenerateAliasesUseCasePort(Protocol):
    """
    [Driving Port]
    Puerto de entrada para generar aliases de comandos.
    """
    def generate_aliases(self) -> None:
        ...


__all__ = ["GenerateAliasesUseCasePort"]
