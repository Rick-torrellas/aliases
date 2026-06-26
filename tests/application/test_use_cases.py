from unittest.mock import Mock

from src.application.useCases import ExecuteAdaptiveCommandUseCase
from src.domain.aggregates import TerminalCommand
from src.domain.domainServices import AdaptiveExecutionService
from src.domain.entities import SubCommand
from src.domain.valueObjects import ResolvedExecutionPlan, UserIntent


def test_use_case_should_execute_sub_command_when_resolved_successfully(
    base_command: TerminalCommand,
    sample_sub_command: SubCommand,
    mock_repository_port: Mock,
    mock_execution_engine_port: Mock
):
    # 1. Arrange
    mock_repository_port.find_by_alias.return_value = base_command

    # Simulamos el objeto de valor correcto que el Dominio realmente entrega
    expected_plan = ResolvedExecutionPlan(
        trigger_alias=base_command.trigger_alias,
        execution_template=sample_sub_command.execution_template,
        arguments=sample_sub_command.arguments,
        is_sub_command=True,
        sub_command_name=sample_sub_command.name
    )

    mock_adaptive_service = Mock()
    mock_adaptive_service.resolve_and_prepare.return_value = expected_plan

    mock_interaction = Mock()

    use_case = ExecuteAdaptiveCommandUseCase(
        repository=mock_repository_port,
        adaptive_service=mock_adaptive_service,
        execution_engine=mock_execution_engine_port,
        interaction_service=mock_interaction,
        interpreter=Mock()
    )

    # 2. Act
    use_case.execute(trigger_alias="down", raw_input="down musica")

    # 3. Assert
    mock_repository_port.find_by_alias.assert_called_once_with("down")
    mock_execution_engine_port.execute_plan.assert_called_once_with(expected_plan)


def test_use_case_should_execute_root_command_when_no_sub_actions_match(
    base_command: TerminalCommand,
    mock_repository_port: Mock,
    mock_execution_engine_port: Mock
):
    # 1. Arrange
    mock_repository_port.find_by_alias.return_value = base_command

    # Si no se resuelve subcomando, se genera un plan para la raíz
    expected_root_plan = ResolvedExecutionPlan(
        trigger_alias=base_command.trigger_alias,
        execution_template=base_command.execution_template,
        arguments=[],
        is_sub_command=False
    )

    mock_adaptive_service = Mock()
    mock_adaptive_service.resolve_and_prepare.return_value = expected_root_plan

    mock_interaction = Mock()

    use_case = ExecuteAdaptiveCommandUseCase(
        repository=mock_repository_port,
        adaptive_service=mock_adaptive_service,
        execution_engine=mock_execution_engine_port,
        interaction_service=mock_interaction,
        interpreter=Mock()
    )

    # 2. Act
    use_case.execute(trigger_alias="down", raw_input="down")

    # 3. Assert
    mock_repository_port.find_by_alias.assert_called_once_with("down")
    mock_execution_engine_port.execute_plan.assert_called_once_with(expected_root_plan)


def test_use_case_should_fallback_to_root_command_when_sub_command_execution_fails(
    base_command: TerminalCommand,
    sample_sub_command: SubCommand,
    mock_repository_port: Mock,
    mock_execution_engine_port: Mock,
    mock_interpreter_port: Mock,
    adaptive_execution_service: AdaptiveExecutionService
):
    # Arrange
    mock_repository_port.find_by_alias.return_value = base_command

    fake_intent = UserIntent(raw_input="down musica", action="descargar", sub_actions=["musica"])
    mock_interpreter_port.interpret.return_value = fake_intent

    # 🟢 SOLUCIÓN: La 1ra llamada falla, la 2da llamada (fallback) pasa limpia
    from src.infrastructure.drivenAdapters import SystemCommandExecutionError
    mock_execution_engine_port.execute_plan.side_effect = [
        SystemCommandExecutionError("Fallo de subproceso"),
        None
    ]

    use_case = ExecuteAdaptiveCommandUseCase(
        repository=mock_repository_port,
        adaptive_service=adaptive_execution_service,
        execution_engine=mock_execution_engine_port,
        interaction_service=Mock(),
        interpreter=mock_interpreter_port
    )

    # Act
    use_case.execute(trigger_alias="down", raw_input="down musica")

    # Assert
    assert mock_execution_engine_port.execute_plan.call_count == 2


def test_generate_aliases_use_case_should_invoke_writer(
    base_command: TerminalCommand,
    mock_repository_port: Mock
):
    # 1. Arrange
    mock_writer = Mock()
    mock_repository_port.list_all.return_value = [base_command]

    from src.application.useCases import GenerateShellAliasesUseCase
    use_case = GenerateShellAliasesUseCase(
        repository=mock_repository_port,
        alias_writer=mock_writer
    )

    # 2. Act
    use_case.generate_aliases()

    # 3. Assert
    mock_repository_port.list_all.assert_called_once()
    mock_writer.write_aliases.assert_called_once_with([base_command])
