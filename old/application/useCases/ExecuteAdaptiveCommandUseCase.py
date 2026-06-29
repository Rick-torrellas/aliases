from dataclasses import replace

from src.application.drivenPorts import InteractionPort, IntentInterpreterPort, SystemExecutionEnginePort, EventDispatcherPort
from src.application.drivenPorts.SystemExecutionEnginePort import EngineExecutionPortError
from src.application.drivingPorts import ExecuteCommandUseCasePort
from src.domain.domainExceptions import CommandExecutionError
from src.domain.valueObjects import ResolvedExecutionPlan


class ExecuteAdaptiveCommandUseCase(ExecuteCommandUseCasePort):
    def __init__(
        self,
        repository,
        adaptive_service,
        execution_engine: SystemExecutionEnginePort,
        interaction_service: InteractionPort,
        interpreter: IntentInterpreterPort,
        event_dispatcher: EventDispatcherPort
    ):
        self.repository = repository
        self.adaptive_service = adaptive_service
        self.execution_engine = execution_engine
        self.interaction_service = interaction_service
        self.interpreter = interpreter
        self.event_dispatcher = event_dispatcher

    def execute(self, trigger_alias: str, raw_input: str) -> None:
        command_aggregate = self.repository.find_by_alias(trigger_alias)
        if not command_aggregate:
            raise CommandExecutionError(f"El alias maestro '{trigger_alias}' no está registrado.")

        try:
            intent = self.interpreter.interpret(raw_input)
            execution_plan = self.adaptive_service.resolve_and_prepare(intent=intent, command_aggregate=command_aggregate)

            filled_args = []
            for arg in execution_plan.arguments:
                if arg.is_required and not arg.value:
                    new_value = self.interaction_service.ask_user(f"Introduce el valor para {arg.name}")
                    filled_args.append(replace(arg, value=new_value))
                else:
                    filled_args.append(arg)
            if filled_args != execution_plan.arguments:
                execution_plan = replace(execution_plan, arguments=filled_args)

            try:
                self.execution_engine.execute_plan(execution_plan)
            except EngineExecutionPortError as e:
                if execution_plan.is_sub_command:
                    print(f"[Fallback Aplicación] Subcomando falló. Redirigiendo a base debido a: {e}")
                    root_plan = ResolvedExecutionPlan(
                        trigger_alias=command_aggregate.trigger_alias,
                        execution_template=command_aggregate.execution_template,
                        arguments=[],
                        is_sub_command=False,
                    )
                    self.execution_engine.execute_plan(root_plan)
                else:
                    raise CommandExecutionError(f"Operación abortada. El comando base falló: {str(e)}")

        finally:
            events = command_aggregate.pull_events()
            if events:
                self.event_dispatcher.dispatch(events)


__all__ = ["ExecuteAdaptiveCommandUseCase"]
