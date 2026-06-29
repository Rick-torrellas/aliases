from dataclasses import dataclass, field
from typing import Dict, Optional, List
from domain.valueObjects.command_name import CommandName
from domain.valueObjects.command_type import CommandType
from domain.aggregates.command import Command
from domain.domainExceptions.system_command_immutable_exception import SystemCommandImmutableException
from domain.domainExceptions.duplicate_command_node_exception import DuplicateCommandNodeException
from domain.domainExceptions.mixed_locale_exception import MixedLocaleException
from domain.domainEvents.command_registered import CommandRegistered
from domain.domainEvents.command_overridden import CommandOverridden
from domain.domainEvents.typo_detected import TypoDetected

@dataclass
class CommandNode:
    name: CommandName
    locale: str
    command: Optional[Command] = None
    is_system_node: bool = False
    is_override_allowed: bool = False
    children: Dict[str, 'CommandNode'] = field(default_factory=dict, init=False)
    _events: List[object] = field(default_factory=list, init=False, repr=False)

    def add_child(self, child_node: 'CommandNode') -> None:
        if child_node.locale != self.locale:
            raise MixedLocaleException(
                f"No se puede mezclar el nodo en idioma '{child_node.locale}' "
                f"en un árbol configurado para '{self.locale}'."
            )
        canonical_key = child_node.name.value
        if canonical_key in self.children:
            existing_node = self.children[canonical_key]
            if existing_node.is_system_node:
                if not child_node.is_override_allowed:
                    raise SystemCommandImmutableException(
                        f"Bloqueo Absoluto: El subcomando custom '{canonical_key}' intenta "
                        f"sobrescribir un comando crítico del sistema sin 'override: true'."
                    )
                existing_node._mark_as_overridden()
        self.children[canonical_key] = child_node
        if child_node.command:
            self._record_event(
                CommandRegistered(
                    command_name=canonical_key,
                    command_type=CommandType.SYSTEM.value if child_node.is_system_node else CommandType.CUSTOM.value
                )
            )

    def _mark_as_overridden(self) -> None:
        self.is_override_allowed = True
        if self.command:
            self._record_event(
                CommandOverridden(
                    command_name=self.name.value,
                    override_allowed=True
                )
            )

    def get_child(self, token: str) -> Optional['CommandNode']:
        clean_token = token.strip().lower()
        return self.children.get(clean_token)

    def get_valid_child_names(self) -> List[str]:
        return list(self.children.keys())

    def record_typo(self, input_token: str, suggestions: List[str]) -> None:
        """Registra un evento de typo detectado en este nivel del árbol."""
        if suggestions:
            self._record_event(
                TypoDetected(
                    input_token=input_token,
                    suggestions=suggestions
                )
            )

    def _record_event(self, event: object) -> None:
        self._events.append(event)

    def pull_events(self) -> List[object]:
        events = list(self._events)
        self._events.clear()
        for child in self.children.values():
            events.extend(child.pull_events())
        return events
