from dataclasses import dataclass

@dataclass(frozen=True)
class ScriptHash:
    value: str

    def __post_init__(self):
        if not self.value or len(self.value.strip()) != 64:
            raise ValueError("El comando requiere una firma hash SHA-256 válida (64 caracteres).")
        object.__setattr__(self, 'value', self.value.strip())
