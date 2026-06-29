from dataclasses import dataclass
from domain.domainExceptions.invalid_script_path_exception import InvalidScriptPathException

@dataclass(frozen=True)
class ScriptPath:
    """Value Object que asegura que la ruta del script tenga un formato semántico válido."""
    value: str

    def __post_init__(self):
        if not self.value or self.value.strip() == "":
            raise InvalidScriptPathException("La ruta del script no puede estar vacía.")

        clean_path = self.value.strip()

        # Las extensiones legítimas de ejecución en entornos Unix.
        # Cualquier formato de configuración externa no pertenece a la ruta de un script ejecutable.
        allowed_extensions = (".sh", ".py", ".bin")
        if not any(clean_path.endswith(ext) for ext in allowed_extensions):
            raise InvalidScriptPathException(
                f"La ruta del script '{clean_path}' debe terminar en una extensión ejecutable válida: {allowed_extensions}"
            )

        object.__setattr__(self, 'value', clean_path)
