from .DomainException import DomainException


class IntentResolutionError(DomainException):
    """Se lanza cuando el sistema es incapaz de descifrar la intención del usuario."""

    pass


__all__ = ["IntentResolutionError"]
