from dataclasses import dataclass
from domain.domainEvents.domain_event import DomainEvent

@dataclass(frozen=True)
class CommandIntegrityViolated(DomainEvent):
    command_name: str
    expected_hash: str
    detected_hash: str
