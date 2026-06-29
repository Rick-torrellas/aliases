from dataclasses import dataclass
from domain.domainEvents.domain_event import DomainEvent

@dataclass(frozen=True)
class CommandRegistered(DomainEvent):
    command_name: str
    command_type: str
