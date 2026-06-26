from ..aggregates import TerminalCommand
from ..domainEvents import CommandExecutionPostponedEvent, IntentResolvedEvent
from ..valueObjects import ResolvedExecutionPlan, UserIntent


class AdaptiveExecutionService:
    def __init__(self):
        pass

    def resolve_and_prepare(self, intent: UserIntent, command_aggregate: TerminalCommand) -> ResolvedExecutionPlan:
        command_aggregate.record_event(IntentResolvedEvent(raw_input=intent.raw_input, resolved_action=intent.action))

        target_subcommand = None
        for sub_action in intent.sub_actions:
            target_subcommand = command_aggregate.find_sub_command(sub_action)
            if target_subcommand:
                break

        # Si hay subcomando, validamos sus argumentos y extraemos sus datos
        if target_subcommand:
            for arg in target_subcommand.arguments:
                if arg.is_required and not arg.value:
                    command_aggregate.record_event(CommandExecutionPostponedEvent(missing_arguments=[arg.name]))

            return ResolvedExecutionPlan(
                trigger_alias=command_aggregate.trigger_alias,
                execution_template=target_subcommand.execution_template,
                arguments=target_subcommand.arguments,
                is_sub_command=True,
                sub_command_name=target_subcommand.name,
            )

        # Fallback al comando raíz si no se detectó subcomando
        return ResolvedExecutionPlan(
            trigger_alias=command_aggregate.trigger_alias,
            execution_template=command_aggregate.execution_template,
            arguments=[],
            is_sub_command=False,
        )


__all__ = ["AdaptiveExecutionService"]
