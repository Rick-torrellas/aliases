import os

# 🟢 CORREGIDO: Ruta absoluta unificada y tipado basado en Puertos (Interfaces)
from src.application.drivenPorts import (
    IntentInterpreterPort,
    InteractionPort,
    ShellAliasWriterPort,
    SystemExecutionEnginePort,
    TerminalCommandRepositoryPort,
)
from src.infrastructure.drivenAdapters import (
    CompiledTerminalCommandRepository,
    ConsoleInteractionAdapter,
    FileShellAliasWriterAdapter,
    FileSystemTerminalCommandRepository,
    RegexIntentInterpreterAdapter,
    SubprocessExecutionEngineAdapter,
)

# PATRÓN: Port-to-Adapter Bindings (Fábricas de Adaptadores)
# Explicación: Este componente centraliza la creación y configuración inicial de los
# Adaptadores Secundarios (Driven Adapters). Se encarga de instanciarlos.

def create_repository_with_mock_data() -> TerminalCommandRepositoryPort:
    """Instancia el repositorio basado en archivos JSON para datos locales de testing."""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    workspace_root = os.path.abspath(os.path.join(current_dir, "..", ".."))
    config_path = os.path.join(workspace_root, "bin", "commands")
    return FileSystemTerminalCommandRepository(config_dir=config_path)


def create_execution_engine() -> SystemExecutionEnginePort:
    """Instancia el adaptador encargado de la ejecución en el Sistema Operativo."""
    return SubprocessExecutionEngineAdapter()


def create_intent_interpreter() -> IntentInterpreterPort:
    """Instancia el adaptador de interpretación semántica (actualmente por Regex)."""
    return RegexIntentInterpreterAdapter()


def create_interaction_service() -> InteractionPort:
    """Instancia el adaptador que realiza preguntas I/O por la terminal."""
    return ConsoleInteractionAdapter()


def create_alias_writer() -> ShellAliasWriterPort:
    """Instancia el adaptador encargado de escribir los aliases en el filesystem."""
    return FileShellAliasWriterAdapter()


def create_source_json_repository() -> TerminalCommandRepositoryPort:
    """Lee los archivos JSON del disco. El Binding ya no realiza mutaciones en el FileSystem."""
    config_path = os.path.expanduser("~/.config/aliases/commands")
    # 🟢 LIMPIO: Solo instanciamos, el adaptador se encarga de sus dependencias/entorno.
    return FileSystemTerminalCommandRepository(config_dir=config_path)


def create_fast_compiled_repository() -> TerminalCommandRepositoryPort:
    """Carga los comandos desde el diccionario Python compilado en memoria. (Producción/CLI)"""
    return CompiledTerminalCommandRepository()
