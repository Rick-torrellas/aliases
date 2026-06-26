from src.domain.aggregates import TerminalCommand
from src.domain.domainServices import AdaptiveExecutionService
from src.domain.valueObjects import CommandArgument, UserIntent


def test_service_should_record_intent_resolved_and_postponed_events(
    base_command: TerminalCommand,
):
    # 1. Arrange
    sub_cmd = base_command.find_sub_command("musica")
    if sub_cmd:
        sub_cmd.add_argument(CommandArgument(name="url", value="", is_required=True))

    fake_intent = UserIntent(raw_input="down musica", action="descargar", sub_actions=["musica"])

    service = AdaptiveExecutionService()

    # 2. Act
    service.resolve_and_prepare(intent=fake_intent, command_aggregate=base_command)

    # 3. Assert
    events = base_command.pull_events()

    # Se esperan 2 eventos debido al diseño del pipeline adaptativo
    assert len(events) == 2
    assert events[0].resolved_action == "descargar"
    assert events[1].missing_arguments == ["url"]
