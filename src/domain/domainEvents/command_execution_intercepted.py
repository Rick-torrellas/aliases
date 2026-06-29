from dataclasses import dataclass
from domain.domainEvents.domain_event import DomainEvent

@dataclass(frozen=True)
class CommandExecutionIntercepted(DomainEvent):
    """Fase 4: ¡Alerta de Seguridad! Se detectó un intento de Shell Injection en los argumentos."""
    detected_payload: str
    context_node: str
