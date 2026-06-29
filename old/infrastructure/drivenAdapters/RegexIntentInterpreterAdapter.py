from src.application.drivenPorts import IntentInterpreterPort
from src.domain.valueObjects import UserIntent


class RegexIntentInterpreterAdapter(IntentInterpreterPort):
    def interpret(self, user_input: str) -> UserIntent:
        cleaned_input = user_input.lower().strip()
        action = "unknown"
        if "descargar" in cleaned_input or "down" in cleaned_input:
            action = "descargar"
        elif "buscar" in cleaned_input:
            action = "buscar"

        sub_actions = []
        if "musica" in cleaned_input or "music" in cleaned_input:
            sub_actions.append("musica")
        if "video" in cleaned_input:
            sub_actions.append("video")

        return UserIntent(raw_input=user_input, action=action, sub_actions=sub_actions)


__all__ = ["RegexIntentInterpreterAdapter"]
