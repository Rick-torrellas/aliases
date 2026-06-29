from src.application.drivenPorts import EventDispatcherPort


class ConsoleEventLoggerAdapter(EventDispatcherPort):
    def dispatch(self, events: list[object]) -> None:
        for event in events:
            event_name = event.__class__.__name__
            print(f"📢 [Evento de Dominio Despachado]: {event_name} -> {event}")


__all__ = ["ConsoleEventLoggerAdapter"]
