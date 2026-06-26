from typing import Protocol


class InteractionPort(Protocol):
    """Puerto de salida: define cómo el dominio interactúa (pregunta) al usuario si falta algo."""

    def ask_user(self, question: str) -> str: ...


__all__ = ["InteractionPort"]
