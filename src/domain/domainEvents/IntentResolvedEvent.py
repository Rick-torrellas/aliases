import uuid
from dataclasses import dataclass
from datetime import UTC, datetime


@dataclass(frozen=True)
class IntentResolvedEvent:
    """
    [Domain Event]
    Se dispara cuando la intención del usuario ha sido exitosamente interpretada y mapeada.
    """
    event_id: uuid.UUID = uuid.uuid4()
    occurred_at: datetime = datetime.now(UTC)
    raw_input: str = ""
    resolved_action: str = ""

__all__ = ["IntentResolvedEvent"]
