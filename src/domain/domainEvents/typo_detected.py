from dataclasses import dataclass
from domain.domainEvents.domain_event import DomainEvent

@dataclass(frozen=True)
class TypoDetected(DomainEvent):
    """Fase 2: El usuario escribió mal un subcomando y el sistema infirió alternativas."""
    input_token: str
    suggestions: list[str]
