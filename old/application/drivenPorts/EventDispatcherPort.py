from typing import Protocol


class EventDispatcherPort(Protocol):
    """
    [Driven Port]
    Define cómo la capa de aplicación despacha los eventos generados por el dominio
    hacia el mundo exterior (infraestructura de logs, auditoría o buses).
    """
    def dispatch(self, events: list[object]) -> None: ...


__all__ = ["EventDispatcherPort"]
