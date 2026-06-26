import glob
import json
import os

from src.application.drivenPorts import TerminalCommandRepositoryPort
from src.domain.aggregates import TerminalCommand
from src.domain.entities import SubCommand
from src.domain.valueObjects import CommandArgument


class FileSystemTerminalCommandRepository(TerminalCommandRepositoryPort):
    def __init__(self, config_dir: str):
        self._config_dir = config_dir
        self._commands: dict[str, TerminalCommand] = {}
        os.makedirs(self._config_dir, exist_ok=True)
        self._load_all_commands()

    def _load_all_commands(self) -> None:
        search_path = os.path.join(self._config_dir, "*.json")
        for file_path in glob.glob(search_path):
            try:
                with open(file_path, encoding="utf-8") as f:
                    data = json.load(f)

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
            except (json.JSONDecodeError, KeyError) as e:
                print(f"⚠️ [Error de Infraestructura]: Archivo corrupto `{file_path}`: {e}")

    def find_by_alias(self, alias: str) -> TerminalCommand | None:
        return self._commands.get(alias)

    def list_all(self) -> list[TerminalCommand]:
        return list(self._commands.values())


__all__ = ["FileSystemTerminalCommandRepository"]
