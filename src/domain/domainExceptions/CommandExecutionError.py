from .DomainException import DomainException


class CommandExecutionError(DomainException):
    """Se lanza cuando un comando falla en su lógica interna de ejecución."""

    pass


__all__ = ["CommandExecutionError"]
