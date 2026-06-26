import os
import pprint
import sys

from src.application.drivenPorts import ShellAliasWriterPort
from src.domain.aggregates import TerminalCommand
from src.infrastructure.native_commands import NATIVE_DATA


class FileShellAliasWriterAdapter(ShellAliasWriterPort):
    def __init__(self):
        self._config_dir = os.path.expanduser("~/.config/aliases")
        self._output_path = os.path.join(self._config_dir, "adaptive_aliases.sh")
        self._compiled_path = os.path.join(self._config_dir, "compiled_commands.py")

    def write_aliases(self, commands: list[TerminalCommand]) -> None:
        os.makedirs(self._config_dir, exist_ok=True)
        python_executable = sys.executable
        current_dir = os.path.dirname(os.path.abspath(__file__))
        main_py_path = os.path.abspath(os.path.join(current_dir, "..", "..", "main.py"))

        bash_lines = [
            "#!/usr/bin/env bash",
            "# " + "="*78,
            "# ALIASES GENERADOS AUTOMÁTICAMENTE (NATIVOS + PERSONALIZADOS)",
            "# " + "="*78,
            ""
        ]

        for alias in NATIVE_DATA.keys():
            bash_lines.append(f"{alias}() {{")
            bash_lines.append(f'    "{python_executable}" "{main_py_path}" "{alias}" "$@"')
            bash_lines.append("}")
            bash_lines.append(f"export -f {alias} 2>/dev/null || true\n")

        for cmd in commands:
            if cmd.trigger_alias in NATIVE_DATA:
                continue
            func_name = cmd.trigger_alias
            bash_lines.append(f"{func_name}() {{")
            bash_lines.append(f'    "{python_executable}" "{main_py_path}" "{func_name}" "$@"')
            bash_lines.append("}")
            bash_lines.append(f"export -f {func_name} 2>/dev/null || true\n")

        with open(self._output_path, "w", encoding="utf-8") as f:
            f.write("\n".join(bash_lines))
        print(f"✅ ¡Aliases de bash generados en '{self._output_path}'!")

        self._compile_to_dict_file(commands)

    def _compile_to_dict_file(self, commands: list[TerminalCommand]) -> None:
        compiled_data = NATIVE_DATA.copy()
        for cmd in commands:
            if cmd.trigger_alias in compiled_data:
                continue

            cmd_dict = {
                "trigger_alias": cmd.trigger_alias,
                "description": cmd.description,
                "execution_template": cmd.execution_template,
                "sub_commands": []
            }
            for sub in cmd._sub_commands.values():
                sub_dict = {
                    "name": sub.name,
                    "description": sub.description,
                    "execution_template": sub.execution_template,
                    "arguments": [
                        {"name": arg.name, "value": arg.value, "is_required": arg.is_required}
                        for arg in sub.arguments
                    ]
                }
                cmd_dict["sub_commands"].append(sub_dict)

            compiled_data[cmd.trigger_alias] = cmd_dict

        formatted_dict = pprint.pformat(compiled_data, indent=4)
        py_lines = [
            "# -*- coding: utf-8 -*-",
            "# " + "="*78,
            "# CACHÉ DE COMANDOS COMPILADA (SISTEMA + USUARIO) - NO EDITAR",
            "# " + "="*78,
            "",
            f"COMPILED_DATA = {formatted_dict}",
            ""
        ]

        with open(self._compiled_path, "w", encoding="utf-8") as f:
            f.write("\n".join(py_lines))
        print(f"⚡ ¡Caché estática unificada compilada con éxito en '{self._compiled_path}'!")


__all__ = ["FileShellAliasWriterAdapter"]
