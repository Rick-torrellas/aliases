from dataclasses import dataclass

from .CommandArgument import CommandArgument


@dataclass(frozen=True)
class ResolvedExecutionPlan:
    """
    [Value Object]
    Representa el resultado final del análisis adaptativo del dominio.
    Contiene plantillas e información inmutable lista para ser consumida por la aplicación.
    """

    trigger_alias: str
    execution_template: str
    arguments: list[CommandArgument]
    is_sub_command: bool
    sub_command_name: str | None = None
