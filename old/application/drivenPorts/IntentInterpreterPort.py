from typing import Protocol

from src.domain.valueObjects import UserIntent


class IntentInterpreterPort(Protocol):
    """Puerto de salida: define cómo el dominio solicita la interpretación semántica (ej. a una IA o Regex)."""

    def interpret(self, user_input: str) -> UserIntent: ...


__all__ = ["IntentInterpreterPort"]
