import re
from dataclasses import dataclass
from typing import List, Optional
from domain.valueObjects.argument_type import ArgumentType
from domain.domainExceptions.invalid_argument_definition_exception import InvalidArgumentDefinitionException

@dataclass(frozen=True)
class ArgumentDefinition:
    name: str
    type: ArgumentType
    is_required: bool = True
    choices: Optional[List[str]] = None

    # Expresiones regulares para deducción semántica (Fase 3)
    _URL_REGEX = re.compile(r'^https?://[^\s/$.?#].[^\s]*$', re.IGNORECASE)
    # Soporta rutas absolutas Linux (/...), relativas (./, ../) o de entorno (~/)
    _ROUTE_REGEX = re.compile(r'^(\/|\.\/|\.\.\/|~\/)', re.IGNORECASE)

    def __post_init__(self):
        if not self.name or self.name.strip() == "":
            raise InvalidArgumentDefinitionException("El nombre del argumento no puede estar vacío.")
        if self.type == ArgumentType.ENUM and not self.choices:
            raise InvalidArgumentDefinitionException(
                f"El argumento '{self.name}' de tipo ENUM requiere una lista de opciones ('choices')."
            )

    def matches_type_format(self, value: str) -> bool:
        """Determina de forma deductiva si un string crudo encaja con el formato del tipo."""
        clean_value = value.strip()

        if self.type == ArgumentType.URL:
            return bool(self._URL_REGEX.match(clean_value))
        if self.type == ArgumentType.ROUTE:
            return bool(self._ROUTE_REGEX.match(clean_value))
        if self.type == ArgumentType.BOOL:
            return clean_value.lower() in ("true", "false", "1", "0", "yes", "no")
        if self.type == ArgumentType.ENUM:
            # En minusculas para asegurar flexibilidad semántica
            return clean_value.lower() in [c.lower() for c in (self.choices or [])]

        # El tipo TEXT es genérico y no se deduce en prioridad media (pasa a prioridad baja)
        return False

    def validate_value(self, value: str) -> bool:
        """Validación estricta final del valor asignado."""
        clean_value = value.strip().lower()
        if not clean_value:
            return not self.is_required

        if self.type == ArgumentType.BOOL:
            return clean_value in ("true", "false", "1", "0", "yes", "no")
        if self.type == ArgumentType.URL:
            return clean_value.startswith(("http://", "https://"))
        if self.type == ArgumentType.ROUTE:
            return clean_value.startswith(("/", "./", "../", "~/")) # Añadido ~/
        if self.type == ArgumentType.ENUM:
            return clean_value in [c.lower() for c in (self.choices or [])]
        return True
