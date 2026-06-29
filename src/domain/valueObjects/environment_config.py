from dataclasses import dataclass
from domain.domainExceptions.domain_exception import DomainException

class InvalidEnvironmentConfigurationException(DomainException):
    pass

@dataclass(frozen=True)
class EnvironmentConfig:
    """
    Value Object PURO que representa las políticas del entorno del sistema en memoria.
    Completamente desacoplado de formatos de archivos específicos (Fase 5).
    """
    active_locale: str
    strict_security_mode: bool = True

    def __post_init__(self):
        if not self.active_locale or self.active_locale.strip() == "":
            raise InvalidEnvironmentConfigurationException(
                "El entorno requiere la definición de un idioma ('active_locale') de trabajo."
            )
        object.__setattr__(self, 'active_locale', self.active_locale.strip().lower())
