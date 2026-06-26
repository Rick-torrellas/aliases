from unittest.mock import Mock

import pytest

from src.application.drivenPorts import (
    IntentInterpreterPort,
    InteractionPort,
    SystemExecutionEnginePort,
    TerminalCommandRepositoryPort,
)
from src.domain.aggregates import TerminalCommand
from src.domain.domainServices import AdaptiveExecutionService
from src.domain.entities import SubCommand
from src.domain.valueObjects import CommandArgument

# ==========================================
# FIXTURES DE ENTIEDADES Y AGREGADOS (DOMINIO)
# ==========================================

@pytest.fixture
def sample_sub_command() -> SubCommand:
    """Provee una entidad SubCommand configurada con argumentos para pruebas."""
    sub = SubCommand(
        name="musica",
        description="Subcomando de prueba para música.",
        execution_template="echo '🎵 Descargando de: {artista}'"
    )
    sub.add_argument(CommandArgument(name="artista", value="Linkin Park", is_required=True))
    return sub


@pytest.fixture
def base_command(sample_sub_command: SubCommand) -> TerminalCommand:
    """Provee la Raíz del Agregado (Aggregate Root) con el subcomando ya registrado."""
    command = TerminalCommand(
        trigger_alias="down",
        description="Comando raíz adaptativo para pruebas.",
        execution_template="echo '⚠️ Comando raíz ejecutado'"
    )
    command.register_sub_command(sample_sub_command)
    return command


# ==========================================
# FIXTURES DE PUERTOS SECUNDARIOS (MOCKS)
# ==========================================

@pytest.fixture
def mock_repository_port() -> Mock:
    """Mock para el puerto de persistencia (TerminalCommandRepositoryPort)."""
    return Mock(spec=TerminalCommandRepositoryPort)


@pytest.fixture
def mock_execution_engine_port() -> Mock:
    """Mock para el motor de ejecución del sistema operativo (SystemExecutionEnginePort)."""
    return Mock(spec=SystemExecutionEnginePort)


@pytest.fixture
def mock_interpreter_port() -> Mock:
    """Mock para el puerto del intérprete semántico de intenciones (IntentInterpreterPort)."""
    return Mock(spec=IntentInterpreterPort)


@pytest.fixture
def mock_interaction_port() -> Mock:
    """Mock para el puerto de interacción I/O con el usuario (InteractionPort)."""
    return Mock(spec=InteractionPort)


# ==========================================
# FIXTURES DE SERVICIOS DE DOMINIO
# ==========================================

@pytest.fixture
def adaptive_execution_service() -> AdaptiveExecutionService:
    return AdaptiveExecutionService()
