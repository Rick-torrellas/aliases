from dataclasses import dataclass


@dataclass(frozen=True)
class UserIntent:
    """
    [Value Object]
    Representa la intención pura descifrada a partir de la entrada del usuario.
    Contiene la acción principal (ej. 'descargar') y posibles modificadores o sub-intenciones.
    """

    raw_input: str
    action: str
    sub_actions: list[str]
