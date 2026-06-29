from src.application.drivenPorts import InteractionPort


class ConsoleInteractionAdapter(InteractionPort):
    def ask_user(self, question: str) -> str:
        try:
            return input(f"🤔 [Sistema Adaptativo] {question}: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nInterrupción detectada por el usuario.")
            return ""


__all__ = ["ConsoleInteractionAdapter"]
