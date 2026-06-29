from datetime import datetime, timezone
import uuid
from dataclasses import dataclass, field

@dataclass(frozen=True, kw_only=True)
class DomainEvent:
    """Clase base inmutable para todos los eventos del dominio."""
    event_id: uuid.UUID = field(default_factory=uuid.uuid4)
    occurred_on: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
