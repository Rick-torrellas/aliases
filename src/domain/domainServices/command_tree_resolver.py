from typing import List, Tuple, Optional
from domain.aggregates.command_node import CommandNode
from domain.aggregates.command import Command
from domain.domainServices.string_distance_service import StringDistanceService

class CommandTreeResolver:
    """
    Domain Service encargado de ejecutar el recorrido guiado por el estado (Fase 2).
    Determina de manera pura el punto de quiebre entre Comandos y Argumentos Crudos,
    e infiere alternativas mediante distancias métricas si ocurre un desvío.
    """

    @staticmethod
    def resolve(root_node: CommandNode, tokens: List[str]) -> Tuple[Optional[Command], List[str], Optional[List[str]]]:
        current_node = root_node
        arguments_start_index = 0

        for i, token in enumerate(tokens):
            next_node = current_node.get_child(token)

            if next_node:
                current_node = next_node
                arguments_start_index = i + 1
            else:
                # --- FASE 2: PUNTO DE QUIEBRE & INFERENCIA DE TYPOS ---
                valid_child_names = current_node.get_valid_child_names()

                # Filtrar subcomandos legítimos con distancia Damerau-Levenshtein <= 2
                suggestions = [
                    name for name in valid_child_names
                    if StringDistanceService.calculate_distance(token, name) <= 2
                ]

                if suggestions:
                    # El agregado registra en su histórico interno que hubo un typo
                    current_node.record_typo(input_token=token, suggestions=suggestions)

                # Todo lo que está a la derecha del error se convierte en argumentos crudos
                raw_arguments = tokens[arguments_start_index:]

                # Retornamos el último comando válido resuelto hasta el momento,
                # los argumentos crudos restantes y las sugerencias filtradas (si existen).
                return current_node.command, raw_arguments, (suggestions if suggestions else None)

        return current_node.command, [], None
