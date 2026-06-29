import uuid
from dataclasses import dataclass, field
from typing import List

from domain.domainEvents.command_integrity_violated import CommandIntegrityViolated
from domain.domainEvents.command_script_updated import CommandScriptUpdated
from domain.domainExceptions.duplicate_argument_exception import DuplicateArgumentException
from domain.domainExceptions.system_command_immutable_exception import SystemCommandImmutableException
from domain.valueObjects.argument_definition import ArgumentDefinition
from domain.valueObjects.script_hash import ScriptHash
from domain.valueObjects.script_path import ScriptPath


@dataclass
class Command:
    script_path: ScriptPath
    hash_signature: ScriptHash
    id: uuid.UUID = field(default_factory=uuid.uuid4, init=False)
    argument_contract: List[ArgumentDefinition] = field(default_factory=list)
    is_system_command: bool = False
    _events: List[object] = field(default_factory=list, init=False, repr=False)

    def update_script(self, new_path: ScriptPath, new_hash: ScriptHash) -> None:
        if self.is_system_command:
            raise SystemCommandImmutableException(f"No se puede modificar el script de un comando protegido del sistema.")
        self.script_path = new_path
        self.hash_signature = new_hash
        self._record_event(
            CommandScriptUpdated(command_name=self.script_path.value, new_path=new_path.value, new_hash=new_hash.value)
        )

    def verify_integrity(self, current_hash: str) -> bool:
        clean_hash = current_hash.strip()
        is_valid = self.hash_signature.value == clean_hash
        if not is_valid:
            self._record_event(
                CommandIntegrityViolated(
                    command_name=self.script_path.value, expected_hash=self.hash_signature.value, detected_hash=clean_hash
                )
            )
        return is_valid

    def add_argument_to_contract(self, argument: ArgumentDefinition) -> None:
        if self.is_system_command:
            raise SystemCommandImmutableException(f"No se pueden añadir argumentos al contrato de un comando del sistema.")
        if any(arg.name == argument.name for arg in self.argument_contract):
            raise DuplicateArgumentException(f"El argumento '{argument.name}' ya está definido en el contrato.")
        self.argument_contract.append(argument)

    def _record_event(self, event: object) -> None:
        self._events.append(event)

    def pull_events(self) -> List[object]:
        events = list(self._events)
        self._events.clear()
        return events
