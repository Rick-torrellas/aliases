import sys

from src.application.drivingPorts import ExecuteCommandUseCasePort, GenerateAliasesUseCasePort
from src.domain.domainExceptions import DomainException


class TerminalCliAdapter:
    def __init__(
        self,
        execute_command_use_case: ExecuteCommandUseCasePort,
        generate_aliases_use_case: GenerateAliasesUseCasePort = None
    ):
        self._use_case = execute_command_use_case
        self._generate_aliases_use_case = generate_aliases_use_case

    def run_from_sys_args(self) -> None:
        if len(sys.argv) == 2 and sys.argv[1] == "--generate-aliases":
            if not self._generate_aliases_use_case:
                print("Error: El caso de uso para generar aliases no está configurado.")
                sys.exit(1)
            try:
                self._generate_aliases_use_case.generate_aliases()
                sys.exit(0)
            except Exception as e:
                print(f"\n[Error Crítico al generar aliases]: {str(e)}")
                sys.exit(1)

        if len(sys.argv) < 3:
            print("Error de Uso: Se requiere el [trigger_alias] y el [raw_input].")
            print('Ejemplo: python main.py down "descargar musica"')
            sys.exit(1)

        trigger_alias = sys.argv[1]
        raw_input = sys.argv[2]

        try:
            self._use_case.execute(trigger_alias, raw_input)
        except DomainException as de:
            print(f"\n[Fallo de Dominio]: {str(de)}")
            sys.exit(1)
        except Exception as e:
            print(f"\n[Error Crítico Inesperado]: {str(e)}")
            sys.exit(1)


__all__ = ["TerminalCliAdapter"]
