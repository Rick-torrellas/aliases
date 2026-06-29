import json
import os

from src.application.drivenPorts import TerminalCommandRepositoryPort
from src.domain.aggregates import TerminalCommand
from src.domain.entities import SubCommand
from src.domain.valueObjects import CommandArgument
from src.infrastructure.native_commands import NATIVE_DATA


class CompiledTerminalCommandRepository(TerminalCommandRepositoryPort):
    def __init__(self):
        self._commands: dict[str, TerminalCommand] = {}
        self._config_dir = os.path.expanduser("~/.config/aliases")
        # 🟢 CAMBIO: Apuntar al JSON seguro
        self._compiled_path = os.path.join(self._config_dir, "compiled_commands.json")
        self._load_compiled_data()

    def _load_compiled_data(self) -> None:
        compiled_data = {}
        if os.path.exists(self._compiled_path):
            try:
                # 🟢 REFACTOR: Lectura pura de datos, sin ejecución dinámica de código
                with open(self._compiled_path, "r", encoding="utf-8") as f:
                    compiled_data = json.load(f)
            except Exception as e:
                print(f"⚠️ [Cache Error]: Fallo al leer caché JSON ({e}). Usando respaldos nativos.")
                compiled_data = NATIVE_DATA
        else:
            compiled_data = NATIVE_DATA

        for alias, data in compiled_data.items():
            cmd = TerminalCommand(
                trigger_alias=data["trigger_alias"],
                description=data["description"],
                execution_template=data.get("execution_template", "")
            )
            for sub_data in data.get("sub_commands", []):
                sub = SubCommand(
                    name=sub_data["name"],
                    description=sub_data["description"],
                    execution_template=sub_data.get("execution_template", "")
                )
                for arg_data in sub_data.get("arguments", []):
                    sub.add_argument(CommandArgument(
                        name=arg_data["name"],
                        value=arg_data.get("value", ""),
                        is_required=arg_data.get("is_required", False)
                    ))
                cmd.register_sub_command(sub)
            self._commands[cmd.trigger_alias] = cmd

    def find_by_alias(self, alias: str) -> TerminalCommand | None:
        return self._commands.get(alias)

    def list_all(self) -> list[TerminalCommand]:
        return list(self._commands.values())


__all__ = ["CompiledTerminalCommandRepository"]
