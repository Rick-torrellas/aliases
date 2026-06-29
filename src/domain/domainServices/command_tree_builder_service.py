from typing import List, Dict, Any
from domain.aggregates.command_node import CommandNode
from domain.valueObjects.command_name import CommandName
from domain.valueObjects.environment_config import EnvironmentConfig

class CommandTreeBuilderService:
    """
    Domain Service encargado de orquestar la construcción y expansión del árbol de comandos.
    Aplica el aislamiento de idioma (Fase 1) y evalúa las reglas de No-Colisión (Fase 5)
    de forma puramente agnóstica.
    """

    @staticmethod
    def create_root_tree(config: EnvironmentConfig) -> CommandNode:
        """Crea el nodo raíz del sistema anclado estrictamente al idioma configurado."""
        return CommandNode(
            name=CommandName("root"),
            locale=config.active_locale,
            is_system_node=True
        )

    @staticmethod
    def append_configured_node(
        parent_node: CommandNode,
        name: str,
        override_allowed: bool,
        is_system_default: bool
    ) -> CommandNode:
        """
        Servicio que acopla un nuevo nodo al árbol ejecutando las políticas de invariantes.
        Si hay colisión sin autorización de sobreescritura, el agregado lanzará la excepción.
        """
        new_child = CommandNode(
            name=CommandName(name),
            locale=parent_node.locale,
            is_system_node=is_system_default,
            is_override_allowed=override_allowed
        )

        # El agregado valida internamente sus reglas de negocio (SystemCommandImmutableException)
        parent_node.add_child(new_child)
        return new_child
