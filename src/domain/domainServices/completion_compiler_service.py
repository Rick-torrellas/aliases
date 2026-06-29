from typing import Dict, List
from domain.aggregates.command_node import CommandNode

class CompletionCompilerService:
    """
    Domain Service encargado de compilar la topología del árbol de comandos (Fase 6).
    Genera un mapa optimizado de claves y subcomandos de forma puramente agnóstica.
    """

    @classmethod
    def compile_suggestions_map(cls, root_node: CommandNode) -> Dict[str, List[str]]:
        """
        Recorre el árbol de comandos de forma recursiva y genera un mapa indexado.
        Llave: Ruta del comando (ej: "descargar" o "descargar.video")
        Valor: Lista de subcomandos legítimos disponibles en ese nivel.
        """
        suggestions_map: Dict[str, List[str]] = {}

        # Iniciamos el recorrido desde los hijos directos de la raíz
        for child_key, child_node in root_node.children.items():
            cls._recurse_node(path_prefix=child_key, node=child_node, result_map=suggestions_map)

        return suggestions_map

    @classmethod
    def _recurse_node(cls, path_prefix: str, node: CommandNode, result_map: Dict[str, List[str]]) -> None:
        # Obtenemos los nombres de los nodos hijos en este nivel
        valid_children = node.get_valid_child_names()

        if valid_children:
            # Guardamos en el mapa usando el prefijo como identificador del contexto
            result_map[path_prefix] = valid_children

            # Continuamos explorando la profundidad del árbol de manera infinita
            for child_key, child_node in node.children.items():
                next_prefix = f"{path_prefix}.{child_key}"
                cls._recurse_node(next_prefix, child_node, result_map)
