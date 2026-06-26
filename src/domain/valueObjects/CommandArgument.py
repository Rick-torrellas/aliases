from dataclasses import dataclass


@dataclass(frozen=True)
class CommandArgument:
    """
    [Value Object]
    Representa un argumento o parámetro necesario para un comando.
    Es inmutable (frozen=True). Su identidad depende enteramente de su contenido.
    """

    name: str
    value: str
    is_required: bool
