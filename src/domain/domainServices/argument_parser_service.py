from typing import List, Dict, Tuple
from domain.valueObjects.argument_definition import ArgumentDefinition
from domain.domainExceptions.ambiguous_argument_exception import AmbiguousArgumentException

class ArgumentParserService:
    """
    Domain Service que implementa el Parser Híbrido de Tres Prioridades (Fase 3).
    Deduce y rellena el contrato de argumentos a partir de tokens crudos.
    """

    @classmethod
    def parse(cls, raw_tokens: List[str], contract: List[ArgumentDefinition]) -> Dict[str, str]:
        parsed_arguments: Dict[str, str] = {}
        tokens_remaining = list(raw_tokens)

        # ---------------------------------------------------------------------
        # PRIORIDAD 1: Filtro Nombrado (clave:valor o --clave valor)
        # ---------------------------------------------------------------------
        tokens_remaining = cls._parse_named_arguments(tokens_remaining, contract, parsed_arguments)

        # ---------------------------------------------------------------------
        # PRIORIDAD 2: Filtro Deducido (Regex / Tipado Semántico)
        # ---------------------------------------------------------------------
        tokens_remaining = cls._parse_deduced_arguments(tokens_remaining, contract, parsed_arguments)

        # ---------------------------------------------------------------------
        # PRIORIDAD 3: Filtro Posicional (Por Descarte)
        # ---------------------------------------------------------------------
        cls._parse_positional_arguments(tokens_remaining, contract, parsed_arguments)

        return parsed_arguments

    @classmethod
    def _parse_named_arguments(
        cls, tokens: List[str], contract: List[ArgumentDefinition], result: Dict[str, str]
    ) -> List[str]:
        remaining: List[str] = []
        i = 0
        while i < len(tokens):
            token = tokens[i]

            # Caso A: Sintaxis clave:valor
            if ":" in token and not token.startswith(("http://", "https://")):
                key, value = token.split(":", 1)
                clean_key = key.lstrip("-").strip().lower()

                target_arg = next((arg for arg in contract if arg.name.lower() == clean_key), None)
                if target_arg:
                    if target_arg.name in result:
                        raise AmbiguousArgumentException(f"El argumento nombrado '{target_arg.name}' se definió más de una vez.")
                    result[target_arg.name] = value.strip()
                    i += 1
                    continue

            # Caso B: Sintaxis --clave valor
            if token.startswith("--") and (i + 1) < len(tokens):
                clean_key = token.lstrip("-").strip().lower()
                target_arg = next((arg for arg in contract if arg.name.lower() == clean_key), None)

                if target_arg:
                    next_token = tokens[i + 1]
                    if target_arg.name in result:
                        raise AmbiguousArgumentException(f"El argumento nombrado '{target_arg.name}' se definió más de una vez.")
                    result[target_arg.name] = next_token.strip()
                    i += 2  # Consumimos ambos tokens
                    continue

            remaining.append(token)
            i += 1
        return remaining

    @classmethod
    def _parse_deduced_arguments(
        cls, tokens: List[str], contract: List[ArgumentDefinition], result: Dict[str, str]
    ) -> List[str]:
        remaining: List[str] = []

        for token in tokens:
            deduced_target: List[ArgumentDefinition] = []

            # Buscamos qué argumentos del contrato aún vacíos podrían aceptar este formato de token
            for arg in contract:
                if arg.name not in result and arg.matches_type_format(token):
                    deduced_target.append(arg)

            # Regla de Negocio: Si colisiona con más de un contrato del mismo tipo, es ambiguo
            if len(deduced_target) > 1:
                raise AmbiguousArgumentException(
                    f"Colisión en Filtro Deducido: El valor '{token}' coincide con múltiples argumentos del contrato: "
                    f"{[a.name for a in deduced_target]}."
                )

            if len(deduced_target) == 1:
                result[deduced_target[0].name] = token.strip()
            else:
                # No se pudo deducir por formato, se queda para la última prioridad
                remaining.append(token)

        return remaining

    @classmethod
    def _parse_positional_arguments(
        cls, tokens: List[str], contract: List[ArgumentDefinition], result: Dict[str, str]
    ) -> None:
        token_index = 0

        # Asignar secuencialmente a los parámetros del contrato que sigan vacíos
        for arg in contract:
            if arg.name not in result:
                if token_index < len(tokens):
                    result[arg.name] = tokens[token_index].strip()
                    token_index += 1
                else:
                    break
