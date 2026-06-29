from dataclasses import dataclass
from domain.domainEvents.domain_event import DomainEvent

@dataclass(frozen=True)
class CommandOverridden(DomainEvent):
    command_name: str
    override_allowed: bool
