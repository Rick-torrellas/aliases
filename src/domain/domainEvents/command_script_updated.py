from dataclasses import dataclass
from domain.domainEvents.domain_event import DomainEvent

@dataclass(frozen=True)
class CommandScriptUpdated(DomainEvent):
    command_name: str
    new_path: str
    new_hash: str
