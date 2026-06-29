from src.application.useCases import ExecuteAdaptiveCommandUseCase, GenerateShellAliasesUseCase
from src.configuration.portToAdapterBindings import (
    create_alias_writer,
    create_execution_engine,
    create_fast_compiled_repository,
    create_intent_interpreter,
    create_interaction_service,
    create_source_json_repository,
)
from src.domain.domainServices import AdaptiveExecutionService
from src.infrastructure.drivenAdapters import ConsoleEventLoggerAdapter
from src.infrastructure.drivingAdapters import TerminalCliAdapter


class DependencyContainer:
    def __init__(self):
        # 1. Inicializar Orígenes de Datos e Infraestructura
        self.json_repository = create_source_json_repository()
        self.fast_repository = create_fast_compiled_repository()

        self.execution_engine = create_execution_engine()
        self.interpreter = create_intent_interpreter()
        self.interaction_service = create_interaction_service()
        self.alias_writer = create_alias_writer()
        self.event_dispatcher = ConsoleEventLoggerAdapter()

        # 2. Resolver Dominio
        self.adaptive_service = AdaptiveExecutionService()

        # 3. Resolver Casos de Uso con sus dependencias explícitas
        self.execute_command_use_case = ExecuteAdaptiveCommandUseCase(
            repository=self.fast_repository,
            adaptive_service=self.adaptive_service,
            execution_engine=self.execution_engine,
            interaction_service=self.interaction_service,
            interpreter=self.interpreter,
            event_dispatcher=self.event_dispatcher
        )

        # ¡El generador de aliases lee los JSONs en disco para refrescar los cambios!
        self.generate_aliases_use_case = GenerateShellAliasesUseCase(
            repository=self.json_repository,
            alias_writer=self.alias_writer
        )

        # 4. Resolver Adaptador Primario
        self.terminal_cli_adapter = TerminalCliAdapter(
            execute_command_use_case=self.execute_command_use_case,
            generate_aliases_use_case=self.generate_aliases_use_case
        )

    def get_cli_adapter(self) -> TerminalCliAdapter:
        return self.terminal_cli_adapter
