import uuid
from dataclasses import dataclass, field
from datetime import UTC, datetime


@dataclass(frozen=True)
class CommandExecutionPostponedEvent:
    """
    [Domain Event]
    Se dispara cuando un comando no puede ejecutarse de inmediato porque requiere
    interacción interactiva con el usuario (ej. preguntas para averiguar datos faltantes).
    """
    event_id: uuid.UUID = uuid.uuid4()
    occurred_at: datetime = datetime.now(UTC)
    missing_arguments: list[str] = field(default_factory=list)

__all__ = ["CommandExecutionPostponedEvent"]
