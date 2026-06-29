import re
from typing import Dict
from domain.aggregates.command_node import CommandNode
from domain.domainExceptions.command_execution_intercepted_exception import CommandExecutionInterceptedException
from domain.domainEvents.command_execution_intercepted import CommandExecutionIntercepted

class SecurityGuardianService:
    """
    Domain Service encargado de auditar la seguridad de los argumentos organizados (Fase 4).
    Previene de forma estricta ataques de Shell Injection.
    """

    # Expresión regular que busca caracteres especiales de encadenamiento de procesos del shell:
    # semicolons (;), operadores lógicos (&&, ||), pipes (|), backticks (`) o expansiones ($())
    _SHELL_INJECTION_PATTERN = re.compile(r"[;&|`]|\$\(")

    @classmethod
    def audit_arguments(cls, context_node: CommandNode, arguments: Dict[str, str]) -> None:
        """
        Audita cada uno de los valores asignados en busca de cargas maliciosas.
        Si se detecta peligro, alerta al sistema mediante eventos y bloquea la ejecución.
        """
        for arg_name, arg_value in arguments.items():
            if cls._SHELL_INJECTION_PATTERN.search(arg_value):
                payload_detected = f"{arg_name}={arg_value}"

                # 🛑 El agregado registra el evento crítico de ciberseguridad en el dominio
                context_node._record_event(
                    CommandExecutionIntercepted(
                        detected_payload=payload_detected,
                        context_node=context_node.name.value
                    )
                )

                raise CommandExecutionInterceptedException(
                    f"¡Alerta de Seguridad! Intento de Shell Injection detectado en el argumento "
                    f"'{arg_name}'. Caracteres prohibidos identificados."
                )
