from dataclasses import dataclass
from domain.domainExceptions.empty_command_name_exception import EmptyCommandNameException

@dataclass(frozen=True)
class CommandName:
    value: str

    def __post_init__(self):
        if not self.value or self.value.strip() == "":
            raise EmptyCommandNameException("El nombre del comando no puede estar vacío.")
        object.__setattr__(self, 'value', self.value.lower().strip())
